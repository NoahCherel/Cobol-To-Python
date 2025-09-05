# operations.py
# Operations for account management
from data import DataStorage

data_storage = DataStorage()

def format_balance(balance):
    """Format balance to match COBOL output format (6 digits + 2 decimals with leading zeros)"""
    return f"{balance:09.2f}"

def parse_amount(amount_str):
    """Parse amount string, handling COBOL-like behavior for invalid inputs"""
    if not amount_str or amount_str.strip() == "":
        return 0.0
    
    try:
        # Remove any whitespace
        amount_str = amount_str.strip()
        
        # Handle non-numeric strings by treating them as 0 (COBOL behavior)
        try:
            amount = float(amount_str)
        except ValueError:
            return 0.0
            
        # For negative amounts, COBOL treats them as their absolute value
        amount = abs(amount)
        
        # Round to 2 decimal places to match COBOL precision
        amount = round(amount, 2)

        # COBOL limits: max 999999.99
        if amount > 999999.99:
            return 0.0
        
        return amount
        
    except:
        return 0.0

def operations(operation_type, balance):
    if operation_type == 'TOTAL':
        current_balance = data_storage.read_balance()
        print(f"Current balance: {format_balance(current_balance)}")
        return current_balance
        
    elif operation_type == 'CREDIT':
        amount_str = input("Enter credit amount: ")
        amount = parse_amount(amount_str)
        
        current_balance = data_storage.read_balance()
        new_balance = current_balance + amount
        data_storage.write_balance(new_balance)
        print(f"Amount credited. New balance: {format_balance(new_balance)}")
        return new_balance
        
    elif operation_type == 'DEBIT':
        print("Enter debit amount: ")
        amount_str = input()
        amount = parse_amount(amount_str)
        
        current_balance = data_storage.read_balance()
        if amount > current_balance:
            print("Insufficient funds for this debit.")
        else:
            new_balance = current_balance - amount
            data_storage.write_balance(new_balance)
            print(f"Amount debited. New balance: {format_balance(new_balance)}")
        
        return data_storage.read_balance()
        
    else:
        print("Unknown operation.")
        return balance