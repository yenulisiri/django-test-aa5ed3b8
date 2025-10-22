from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculation
from .serializers import CalculationSerializer

class CalculatorAPIView(APIView):
    """
    API endpoints for basic calculator operations.
    """
    result = 0.0  # Store the current calculation result

    def get(self, request):
        """
        Retrieves the current result.
        """
        return Response({'result': self.result}, status=status.HTTP_200_OK)

    def post(self, request):
        """
        Performs a calculation based on the provided data.
        """
        operation = request.data.get('operation')
        num1 = request.data.get('num1')
        num2 = request.data.get('num2')

        if not all([operation, num1, num2]):
            return Response({'error': 'Missing required parameters.'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            num1 = float(num1)
            num2 = float(num2)
        except ValueError:
            return Response({'error': 'Invalid number format.'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            if operation == 'add':
                self.result = num1 + num2
                op_str = '+'
            elif operation == 'subtract':
                self.result = num1 - num2
                op_str = '-'
            elif operation == 'multiply':
                self.result = num1 * num2
                op_str = '*'
            elif operation == 'divide':
                if num2 == 0:
                    return Response({'error': 'Division by zero is not allowed.'}, status=status.HTTP_400_BAD_REQUEST)
                self.result = num1 / num2
                op_str = '/'
            else:
                return Response({'error': 'Invalid operation.'}, status=status.HTTP_400_BAD_REQUEST)

            calculation = Calculation(num1=num1, num2=num2, operation=op_str, result=self.result)
            serializer = CalculationSerializer(calculation)
            serializer.is_valid()

            calculation.save() # Save to database.

            return Response({'result': self.result, 'message': f'{num1} {op_str} {num2} = {self.result}'}, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def delete(self, request):
        """
        Resets the calculator state (sets result to 0.0).
        """
        self.result = 0.0
        return Response({'message': 'Calculator cleared.', 'result': self.result}, status=status.HTTP_200_OK)

class CalculationHistoryAPIView(APIView):
    """
    API endpoint to retrieve calculation history.
    """

    def get(self, request):
        """
        Retrieves all calculations.
        """
        calculations = Calculation.objects.all().order_by('-timestamp')
        serializer = CalculationSerializer(calculations, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)