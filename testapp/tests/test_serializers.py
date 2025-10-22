from django.test import TestCase
from rest_framework.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_serializer_valid_data(self):
        """Test serializer with valid data."""
        data = {
            'num1': 10.5,
            'num2': 5.2,
            'operation': '+',
            'result': 15.7,
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        validated_data = serializer.validated_data
        self.assertEqual(validated_data['num1'], 10.5)
        self.assertEqual(validated_data['num2'], 5.2)
        self.assertEqual(validated_data['operation'], '+')
        self.assertEqual(validated_data['result'], 15.7)

    def test_serializer_invalid_data(self):
        """Test serializer with invalid data."""
        data = {
            'num1': 'abc',  # Invalid data type
            'num2': 5.2,
            'operation': '+',
            'result': 15.7,
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('num1', serializer.errors)

    def test_serializer_create(self):
      """Test serializer create method."""
      data = {
          'num1': 10.5,
          'num2': 5.2,
          'operation': '+',
          'result': 15.7,
      }
      serializer = CalculationSerializer(data=data)
      self.assertTrue(serializer.is_valid())
      calculation = serializer.save()
      self.assertEqual(calculation.num1, 10.5)
      self.assertEqual(calculation.num2, 5.2)
      self.assertEqual(calculation.operation, '+')
      self.assertEqual(calculation.result, 15.7)
      self.assertIsNotNone(calculation.timestamp)