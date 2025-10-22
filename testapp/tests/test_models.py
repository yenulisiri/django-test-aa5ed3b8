from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_model_creation(self):
        """Test creating model instances."""
        calculation = Calculation.objects.create(
            num1=10.5,
            num2=5.2,
            operation='+',
            result=15.7
        )
        self.assertEqual(calculation.num1, 10.5)
        self.assertEqual(calculation.num2, 5.2)
        self.assertEqual(calculation.operation, '+')
        self.assertEqual(calculation.result, 15.7)
        self.assertIsNotNone(calculation.timestamp)

    def test_model_string_representation(self):
        """Test the __str__ method of the Calculation model."""
        calculation = Calculation(num1=10.5, num2=5.2, operation='+', result=15.7)
        self.assertEqual(str(calculation), "10.5 + 5.2 = 15.7")