#--- Python start---
def run_bank_system():
    bank = Bank()
    while True:
        print("\n------------------------------")
        print("Welcome to the HS Bank System")
        print("1. Create Account")
        print("2. Login")
        print("3. Exit Program")
        print("\n------------------------------")

        main_choice = input("Enter your choice (1-3): ")

        if main_choice == '1':
            bank.create_account()
        elif main_choice == '2':
            bank.login()
        elif main_choice == '3':
            print("Goodbye! System shutting donw")
            break
        else:
            print("Invalid choice. Please try again ")

if __name__ =="__main__":
    run_bank_system()
#--- APPLICATION LOGIC (bank manager) ---
class Bank:
    """Manages all accounts and the application flow."""
    def __init__(self):
        self.accounts = {} #strong account objects: {account_number: AccountObjects}
        self.next_account_number = 1001

    def create_account(self):
        print("\nNote: Minimum Rs. 1000 must be deposited to create a new account.")
        name = input("Enter your full name: ")
        mobile_number = input("Enter your mobile number: ")

        acc_num = str(self.next_account_number)

        #Create a new Savings Account instance with initial balence of 1000
        new_account = SavingsAccount(acc_num, name, mobile_number, initial_balence = 1000)



         
    def login(self):
        acc_num = input("Enter your account number: ")

        if acc_num = not in the self.accounts:
            print("Login Failed! Account number not found.")
            return

        current_account= self.accounts[acc_num]

        pin = input("Enter you 6 digit pin: ")

        if not current_account.verify_pin(pin):
            print("Login failed! Invalid PIN.")
            return
        print("\n")
        if current_account.get_first_login_status():
            print("FIRST TIME LOGIN DETECTED.")
            self.pin_change_menu(current_account)
        self.main_transaction_menu(current_account)

    def pin_change_menu(self, account):
        print("\n PIN CHANGE REQUIRED!")
        new_pin = input("Enter the 6 digit PIN: ")
        if len(new_pin) == 6 and new_pin.indigit():
            account.set_pin(new_pin)
        else:
            print("Invalid PIN format. PIN must be 6 Digit.")

    def main_transaction_menu(self, account):
        while True:
            #Display current account balence at the top of the menu
            print("\n---")
            print(f"welcome, {account.name},")
            # menu options
            print("1. Deposit")
            print("2. Withdrawl")
            print("3. Check Account Balence")
            print("4. PIN change")
            print("5. Account Details")
            print("6. Exit")
            print("---")

            choice = input("Enter your choice(1-6): ")
            if choice == '1':
                try:
                    amount = float(inout("Enter deposit Amount: "))
                    if
                