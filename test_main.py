import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_numbers(self):
        result = self.calculator.add(5.0, 3.0)
        self.assertEqual(result, 8.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_add_negative_numbers(self):
        result = self.calculator.add(-5.0, -3.0)
        self.assertEqual(result, -8.0)
        self.assertEqual(self.calculator.getResult(), -8.0)

    def test_add_mixed_numbers(self):
        result = self.calculator.add(5.0, -3.0)
        self.assertEqual(result, 2.0)
        self.assertEqual(self.calculator.getResult(), 2.0)

    def test_add_zero(self):
        result = self.calculator.add(5.0, 0.0)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_subtract_positive_numbers(self):
        result = self.calculator.subtract(5.0, 3.0)
        self.assertEqual(result, 2.0)
        self.assertEqual(self.calculator.getResult(), 2.0)

    def test_subtract_negative_numbers(self):
        result = self.calculator.subtract(-5.0, -3.0)
        self.assertEqual(result, -2.0)
        self.assertEqual(self.calculator.getResult(), -2.0)

    def test_subtract_mixed_numbers(self):
        result = self.calculator.subtract(5.0, -3.0)
        self.assertEqual(result, 8.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_subtract_zero(self):
        result = self.calculator.subtract(5.0, 0.0)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_multiply_positive_numbers(self):
        result = self.calculator.multiply(5.0, 3.0)
        self.assertEqual(result, 15.0)
        self.assertEqual(self.calculator.getResult(), 15.0)

    def test_multiply_negative_numbers(self):
        result = self.calculator.multiply(-5.0, -3.0)
        self.assertEqual(result, 15.0)
        self.assertEqual(self.calculator.getResult(), 15.0)

    def test_multiply_mixed_numbers(self):
        result = self.calculator.multiply(5.0, -3.0)
        self.assertEqual(result, -15.0)
        self.assertEqual(self.calculator.getResult(), -15.0)

    def test_multiply_zero(self):
        result = self.calculator.multiply(5.0, 0.0)
        self.assertEqual(result, 0.0)
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_divide_positive_numbers(self):
        result = self.calculator.divide(10.0, 2.0)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_divide_negative_numbers(self):
        result = self.calculator.divide(-10.0, -2.0)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_divide_mixed_numbers(self):
        result = self.calculator.divide(10.0, -2.0)
        self.assertEqual(result, -5.0)
        self.assertEqual(self.calculator.getResult(), -5.0)

    def test_divide_by_zero(self):
        result = self.calculator.divide(10.0, 0.0)
        self.assertTrue(result != result)  # Check for NaN
        self.assertTrue(self.calculator.getResult() != self.calculator.getResult()) #Ensure result is NaN

    def test_get_result(self):
        self.calculator.add(5.0, 3.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_clear(self):
        self.calculator.add(5.0, 3.0)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

class TestCalculatorUI(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI()
        self.ui.calculator = self.calculator # Setting it because of a TypeError
    @patch('builtins.input', side_effect=['6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_exit(self, stdout, mock_input):
        self.ui.start()
        self.assertIn("Exiting calculator. Goodbye!", stdout.getvalue())

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_clear(self, stdout, mock_input):
        self.ui.start()
        self.assertIn("Calculator cleared. Result reset to 0.0", stdout.getvalue())

    @patch('builtins.input', side_effect=['1', '5', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_invalid_choice(self, stdout, mock_input):
        self.ui.start()
        self.assertIn("Invalid choice. Please enter a number between 1 and 6.", stdout.getvalue())

    @patch('builtins.input', side_effect=['1', '2', '3', '4', '10', '2', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_add(self, stdout, mock_input):
        self.ui.start()
        self.assertIn("Operation: 2.0 + 6.0 = 8.0", stdout.getvalue())

    @patch('builtins.input', side_effect=['2', '10', '2', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_subtract(self, stdout, mock_input):
        self.ui.start()
        self.assertIn("Operation: 10.0 - 2.0 = 8.0", stdout.getvalue())

    @patch('builtins.input', side_effect=['3', '5', '3', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_multiply(self, stdout, mock_input):
        self.ui.start()
        self.assertIn("Operation: 5.0 * 3.0 = 15.0", stdout.getvalue())

    @patch('builtins.input', side_effect=['4', '10', '2', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_divide(self, stdout, mock_input):
        self.ui.start()
        self.assertIn("Operation: 10.0 / 2.0 = 5.0", stdout.getvalue())

    @patch('builtins.input', side_effect=['4', '10', '0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_divide_by_zero(self, stdout, mock_input):
        self.ui.start()
        self.assertIn("Error: Division by zero is not allowed.", stdout.getvalue())

    @patch('builtins.input', side_effect=['1', 'a', '5', '3', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_get_number_input_invalid(self, stdout, mock_input):
        self.ui.start()
        self.assertIn("Invalid input. Please enter a valid floating-point number.", stdout.getvalue())

if __name__ == '__main__':
    unittest.main()