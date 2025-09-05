# main.py
# Account Management System (COBOL to Python)

def main():
    balance = 1000.00
    continue_flag = True
    
    while continue_flag:
        print("--------------------------------")
        print("Account Management System")
        print("1. View Balance")
        print("2. Credit Account")
        print("3. Debit Account")
        print("4. Exit")
        print("--------------------------------")
        print("Enter your choice (1-4): ")
        choice = input()
        
        try:
            user_choice = int(choice)
        except ValueError:
            user_choice = 0
            
        if user_choice == 1:
            balance = operations('TOTAL', balance)
        elif user_choice == 2:
            balance = operations('CREDIT', balance)
        elif user_choice == 3:
            balance = operations('DEBIT', balance)
        elif user_choice == 4:
            continue_flag = False
        else:
            print("Invalid choice, please select 1-4.")
            
    print("Exiting the program. Goodbye!")

if __name__ == "__main__":
    from operations import operations
    main()