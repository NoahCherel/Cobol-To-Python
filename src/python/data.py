# data.py
# Simulates persistent storage for balance

class DataStorage:
    def __init__(self):
        self.storage_balance = 1000.00

    def read_balance(self):
        return self.storage_balance

    def write_balance(self, balance):
        self.storage_balance = balance