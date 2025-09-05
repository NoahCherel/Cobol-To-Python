# test_data.py
import unittest
from data import DataStorage


class TestDataStorage(unittest.TestCase):
    def setUp(self):
        self.data_storage = DataStorage()
    
    def test_init_default_balance(self):
        self.assertEqual(self.data_storage.storage_balance, 1000.00)
    
    def test_read_balance_initial(self):
        balance = self.data_storage.read_balance()
        self.assertEqual(balance, 1000.00)
    
    def test_write_balance_positive(self):
        new_balance = 1500.50
        self.data_storage.write_balance(new_balance)
        self.assertEqual(self.data_storage.storage_balance, new_balance)
    
    def test_write_balance_zero(self):
        self.data_storage.write_balance(0.0)
        self.assertEqual(self.data_storage.storage_balance, 0.0)
    
    def test_write_balance_negative(self):
        negative_balance = -100.00
        self.data_storage.write_balance(negative_balance)
        self.assertEqual(self.data_storage.storage_balance, negative_balance)
    
    def test_write_balance_large_number(self):
        large_balance = 999999.99
        self.data_storage.write_balance(large_balance)
        self.assertEqual(self.data_storage.storage_balance, large_balance)
    
    def test_read_after_write(self):
        new_balance = 2500.75
        self.data_storage.write_balance(new_balance)
        read_balance = self.data_storage.read_balance()
        self.assertEqual(read_balance, new_balance)
    
    def test_multiple_write_operations(self):
        balances = [100.00, 200.50, 0.0, 999.99]
        
        for balance in balances:
            self.data_storage.write_balance(balance)
            self.assertEqual(self.data_storage.read_balance(), balance)
    
    def test_write_balance_decimal_precision(self):
        precise_balance = 123.456789
        self.data_storage.write_balance(precise_balance)
        self.assertEqual(self.data_storage.storage_balance, precise_balance)


if __name__ == '__main__':
    unittest.main()