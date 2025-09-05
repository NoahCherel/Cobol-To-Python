# test_operations.py
import unittest
from unittest.mock import patch
from operations import operations, format_balance, parse_amount, data_storage


class TestOperations(unittest.TestCase):
    def setUp(self):
        data_storage.write_balance(1000.00)
    
    def test_format_balance_normal(self):
        self.assertEqual(format_balance(1000.00), "001000.00")
        self.assertEqual(format_balance(123.45), "000123.45")
        self.assertEqual(format_balance(0.0), "000000.00")
    
    def test_format_balance_large_values(self):
        self.assertEqual(format_balance(999999.99), "999999.99")
        self.assertEqual(format_balance(100000.00), "100000.00")
    
    def test_format_balance_small_values(self):
        self.assertEqual(format_balance(0.01), "000000.01")
        self.assertEqual(format_balance(0.99), "000000.99")
    
    def test_parse_amount_valid_numbers(self):
        self.assertEqual(parse_amount("100.50"), 100.50)
        self.assertEqual(parse_amount("0"), 0.0)
        self.assertEqual(parse_amount("999999.99"), 999999.99)
        self.assertEqual(parse_amount("123"), 123.0)
    
    def test_parse_amount_invalid_strings(self):
        self.assertEqual(parse_amount("abc"), 0.0)
        self.assertEqual(parse_amount("12.34.56"), 0.0)
        self.assertEqual(parse_amount(""), 0.0)
        self.assertEqual(parse_amount("   "), 0.0)
        self.assertEqual(parse_amount("$100"), 0.0)
    
    def test_parse_amount_negative_values(self):
        self.assertEqual(parse_amount("-100.50"), 100.50)
        self.assertEqual(parse_amount("-0.01"), 0.01)
    
    def test_parse_amount_too_large(self):
        self.assertEqual(parse_amount("1000000.00"), 0.0)
        self.assertEqual(parse_amount("9999999.99"), 0.0)
    
    def test_parse_amount_whitespace(self):
        self.assertEqual(parse_amount("  100.50  "), 100.50)
        self.assertEqual(parse_amount("\t123\n"), 123.0)
    
    def test_parse_amount_precision_rounding(self):
        self.assertEqual(parse_amount("100.555"), 100.56)  # Rounds to 2 decimals
        self.assertEqual(parse_amount("100.554"), 100.55)  # Rounds down
    
    def test_parse_amount_edge_cases(self):
        self.assertEqual(parse_amount(None), 0.0)  # Will raise exception, caught
        self.assertEqual(parse_amount("0.00"), 0.0)
        self.assertEqual(parse_amount("999999.99"), 999999.99)  # Max valid value
    
    @patch('builtins.print')
    def test_operations_total(self, mock_print):
        result = operations('TOTAL', 500.0)
        
        self.assertEqual(result, 1000.00)
        mock_print.assert_called_with("Current balance: 001000.00")
    
    @patch('builtins.input', return_value='250.50')
    @patch('builtins.print')
    def test_operations_credit_valid(self, mock_print, mock_input):
        """Test operations function with CREDIT operation and valid amount."""
        result = operations('CREDIT', 1000.0)
        
        expected_balance = 1000.00 + 250.50
        self.assertEqual(result, expected_balance)
        mock_print.assert_called_with(f"Amount credited. New balance: {format_balance(expected_balance)}")
    
    @patch('builtins.input', return_value='abc')
    @patch('builtins.print')
    def test_operations_credit_invalid_amount(self, mock_print, mock_input):
        result = operations('CREDIT', 1000.0)
        
        # Invalid amount should be treated as 0
        expected_balance = 1000.00 + 0.0
        self.assertEqual(result, expected_balance)
        mock_print.assert_called_with(f"Amount credited. New balance: {format_balance(expected_balance)}")
    
    @patch('builtins.input', return_value='100.00')
    @patch('builtins.print')
    def test_operations_debit_sufficient_funds(self, mock_print, mock_input):
        result = operations('DEBIT', 1000.0)
        
        expected_balance = 1000.00 - 100.00
        self.assertEqual(result, expected_balance)
        mock_print.assert_called_with(f"Amount debited. New balance: {format_balance(expected_balance)}")
    
    @patch('builtins.input', return_value='1500.00')
    @patch('builtins.print')
    def test_operations_debit_insufficient_funds(self, mock_print, mock_input):
        result = operations('DEBIT', 1000.0)
        
        # Balance should remain unchanged
        self.assertEqual(result, 1000.00)
        mock_print.assert_called_with("Insufficient funds for this debit.")
    
    @patch('builtins.input', return_value='abc')
    @patch('builtins.print')
    def test_operations_debit_invalid_amount(self, mock_print, mock_input):
        result = operations('DEBIT', 1000.0)
        
        # Invalid amount treated as 0, so no debit
        expected_balance = 1000.00 - 0.0
        self.assertEqual(result, expected_balance)
        mock_print.assert_called_with(f"Amount debited. New balance: {format_balance(expected_balance)}")
    
    @patch('builtins.print')
    def test_operations_unknown_operation(self, mock_print):
        result = operations('UNKNOWN', 1000.0)
        
        # Should return the passed balance unchanged
        self.assertEqual(result, 1000.0)
        mock_print.assert_called_with("Unknown operation.")
    
    @patch('builtins.input', return_value='0.00')
    @patch('builtins.print')
    def test_operations_debit_zero_amount(self, mock_print, mock_input):
        """Test operations function with DEBIT operation and zero amount."""
        result = operations('DEBIT', 1000.0)
        
        expected_balance = 1000.00 - 0.0
        self.assertEqual(result, expected_balance)
        mock_print.assert_called_with(f"Amount debited. New balance: {format_balance(expected_balance)}")
    
    @patch('builtins.input', return_value='1000.00')
    @patch('builtins.print')
    def test_operations_debit_exact_balance(self, mock_print, mock_input):
        result = operations('DEBIT', 1000.0)
        
        expected_balance = 1000.00 - 1000.00
        self.assertEqual(result, expected_balance)
        mock_print.assert_called_with(f"Amount debited. New balance: {format_balance(expected_balance)}")
    
    def test_operations_preserves_data_storage_state(self):
        data_storage.write_balance(500.00)
        
        with patch('builtins.input', return_value='100.00'):
            operations('CREDIT', 0)  # Balance parameter ignored for CREDIT/DEBIT
        
        # Verify data storage was updated
        self.assertEqual(data_storage.read_balance(), 600.00)


if __name__ == '__main__':
    unittest.main()