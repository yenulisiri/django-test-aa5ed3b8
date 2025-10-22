from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator_url = reverse('calculator')
        self.history_url = reverse('calculation_history')

    def test_get_endpoint(self):
        """Test GET requests to API endpoints."""
        response = self.client.get(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, {'result': 0.0}) # Initial state

    def test_post_add_success(self):
        """Test POST requests to API endpoints (addition)."""
        data = {'operation': 'add', 'num1': 10.5, 'num2': 5.2}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 15.7)
        self.assertIn('message', response.data)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.num1, 10.5)
        self.assertEqual(calculation.num2, 5.2)
        self.assertEqual(calculation.operation, '+')
        self.assertEqual(calculation.result, 15.7)

    def test_post_add_negative_number(self):
        data = {'operation': 'add', 'num1': 10.5, 'num2': -5.2}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 5.3)
        self.assertIn('message', response.data)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.num1, 10.5)
        self.assertEqual(calculation.num2, -5.2)
        self.assertEqual(calculation.operation, '+')
        self.assertEqual(calculation.result, 5.3)

    def test_post_add_invalid_input(self):
        data = {'operation': 'add', 'num1': 10.5, 'num2': 'abc'}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_add_exceeding_precision(self):
      data = {'operation': 'add', 'num1': 1.1234567890123456, 'num2': 2.1234567890123456}
      response = self.client.post(self.calculator_url, data)
      self.assertEqual(response.status_code, status.HTTP_200_OK)  # It is ok to test for 200, since the floatField in the model truncates.
      self.assertIn('message', response.data)
      self.assertEqual(Calculation.objects.count(), 1)

    def test_post_subtract_success(self):
      data = {'operation': 'subtract', 'num1': 10.5, 'num2': 5.2}
      response = self.client.post(self.calculator_url, data)
      self.assertEqual(response.status_code, status.HTTP_200_OK)
      self.assertEqual(response.data['result'], 5.3)
      self.assertIn('message', response.data)
      self.assertEqual(Calculation.objects.count(), 1)
      calculation = Calculation.objects.first()
      self.assertEqual(calculation.num1, 10.5)
      self.assertEqual(calculation.num2, 5.2)
      self.assertEqual(calculation.operation, '-')
      self.assertEqual(calculation.result, 5.3)

    def test_post_subtract_negative_number(self):
      data = {'operation': 'subtract', 'num1': 7.8, 'num2': -2.2}
      response = self.client.post(self.calculator_url, data)
      self.assertEqual(response.status_code, status.HTTP_200_OK)
      self.assertEqual(response.data['result'], 10.0)
      self.assertIn('message', response.data)
      self.assertEqual(Calculation.objects.count(), 1)
      calculation = Calculation.objects.first()
      self.assertEqual(calculation.num1, 7.8)
      self.assertEqual(calculation.num2, -2.2)
      self.assertEqual(calculation.operation, '-')
      self.assertEqual(calculation.result, 10.0)

    def test_post_subtract_invalid_input(self):
      data = {'operation': 'subtract', 'num1': 'abc', 'num2': 5.0}
      response = self.client.post(self.calculator_url, data)
      self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
      self.assertIn('error', response.data)
      self.assertEqual(Calculation.objects.count(), 0)


    def test_post_multiply_positive_floats(self):
      data = {'operation': 'multiply', 'num1': 2.5, 'num2': 3.0}
      response = self.client.post(self.calculator_url, data)
      self.assertEqual(response.status_code, status.HTTP_200_OK)
      self.assertEqual(response.data['result'], 7.5)
      self.assertIn('message', response.data)
      self.assertEqual(Calculation.objects.count(), 1)
      calculation = Calculation.objects.first()
      self.assertEqual(calculation.num1, 2.5)
      self.assertEqual(calculation.num2, 3.0)
      self.assertEqual(calculation.operation, '*')
      self.assertEqual(calculation.result, 7.5)

    def test_post_multiply_positive_and_negative_floats(self):
      data = {'operation': 'multiply', 'num1': 2.5, 'num2': -3.0}
      response = self.client.post(self.calculator_url, data)
      self.assertEqual(response.status_code, status.HTTP_200_OK)
      self.assertEqual(response.data['result'], -7.5)
      self.assertIn('message', response.data)
      self.assertEqual(Calculation.objects.count(), 1)
      calculation = Calculation.objects.first()
      self.assertEqual(calculation.num1, 2.5)
      self.assertEqual(calculation.num2, -3.0)
      self.assertEqual(calculation.operation, '*')
      self.assertEqual(calculation.result, -7.5)

    def test_post_multiply_invalid_input(self):
      data = {'operation': 'multiply', 'num1': 'abc', 'num2': 3.0}
      response = self.client.post(self.calculator_url, data)
      self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
      self.assertIn('error', response.data)
      self.assertEqual(Calculation.objects.count(), 0)

    def test_post_multiply_zero_result(self):
      data = {'operation': 'multiply', 'num1': 0.0, 'num2': 5.0}
      response = self.client.post(self.calculator_url, data)
      self.assertEqual(response.status_code, status.HTTP_200_OK)
      self.assertEqual(response.data['result'], 0.0)
      self.assertIn('message', response.data)
      self.assertEqual(Calculation.objects.count(), 1)
      calculation = Calculation.objects.first()
      self.assertEqual(calculation.num1, 0.0)
      self.assertEqual(calculation.num2, 5.0)
      self.assertEqual(calculation.operation, '*')
      self.assertEqual(calculation.result, 0.0)

    def test_post_division_success(self):
        data = {'operation': 'divide', 'num1': 10.0, 'num2': 2.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 5.0)
        self.assertIn('message', response.data)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.num1, 10.0)
        self.assertEqual(calculation.num2, 2.0)
        self.assertEqual(calculation.operation, '/')
        self.assertEqual(calculation.result, 5.0)

    def test_post_division_negative_numbers(self):
        data = {'operation': 'divide', 'num1': -10.0, 'num2': 2.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], -5.0)
        self.assertIn('message', response.data)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.num1, -10.0)
        self.assertEqual(calculation.num2, 2.0)
        self.assertEqual(calculation.operation, '/')
        self.assertEqual(calculation.result, -5.0)

    def test_post_division_by_zero(self):
        data = {'operation': 'divide', 'num1': 10.0, 'num2': 0.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_division_invalid_input(self):
        data = {'operation': 'divide', 'num1': 'abc', 'num2': 2.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_delete_endpoint(self):
        """Test DELETE requests to API endpoints (clear)."""
        data = {'operation': 'add', 'num1': 5.0, 'num2': 3.0}
        self.client.post(self.calculator_url, data)

        response = self.client.delete(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)
        self.assertIn('message', response.data)

        response = self.client.get(self.calculator_url)
        self.assertEqual(response.data['result'], 0.0)

    def test_calculation_history_endpoint(self):
        """Test GET requests to calculation history endpoint."""
        Calculation.objects.create(num1=10.0, num2=2.0, operation='+', result=12.0)
        Calculation.objects.create(num1=5.0, num2=3.0, operation='-', result=2.0)

        response = self.client.get(self.history_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)

        self.assertEqual(response.data[0]['num1'], 5.0)
        self.assertEqual(response.data[1]['num1'], 10.0)