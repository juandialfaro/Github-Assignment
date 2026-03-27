import csv

# bank account classes
class BankAccount:
    def __init__(self, account_number, owner_name, quantity):
        self.account_number = account_number
        self.owner_name = owner_name
        self.quantity = float(quantity)

# deposit and withdraw methods for BankAccount
    def deposit(self, amount):
        if amount > 0:
            self.quantity += amount
            print(f"Deposited ${amount}. New quantity: ${self.quantity}")
        else:
            print("Please enter a valid deposit amount.")

    def withdraw(self, amount):
        if amount > 0:
            if self.quantity >= amount:
                self.quantity -= amount
                print(f"Withdrew ${amount}. New quantity: ${self.quantity}")
            else:
                print("Cannot withdraw. Overdraft limit reached.")
                print(f"Available amount: ${self.quantity}")
                print(f"Maximum overdraft limit: ${self.overdraft_limit}")

# checking account class
class CheckingAccount(BankAccount):
    def __init__(self, account_number, owner_name, quantity, overdraft_limit):
        super().__init__(account_number, owner_name, quantity)
        self.overdraft_limit = float(overdraft_limit)

    def withdraw(self, amount):
        if amount <= 0:
            print("Enter a correct withdrawal amount: ")
            return

        if self.quantity + self.overdraft_limit >= amount:
            self.quantity -= amount
            print(f"Withdrew ${amount}. New quantity: ${self.quantity}")
        else:
            print("Not allowed: Overdraft limit exceeded.")

# savings account class
class SavingsAccount(BankAccount):
    def __init__(self, account_number, owner_name, quantity, withdrawal_limit):
        super().__init__(account_number, owner_name, quantity)
        self.withdrawal_limit = int(withdrawal_limit)
        self.withdrawals_this_month = 0

    def withdraw(self, amount):
        if amount <= 0:
            print("Enter a correct withdrawal amount: ")
            return
        
# check withdrawal limits and quantity 
        if self.withdrawals_this_month >= self.withdrawal_limit:
            print("You reached the withdrawal limit this month.")
            return

        if self.quantity >= amount:
            self.quantity -= amount
            self.withdrawals_this_month += 1
            print(f"Withdrew ${amount}. New quantity: ${self.quantity}")
        else:
            print("Not enough funds.")

# load and save account data
def load_accounts(filename):
    accounts = {}
    with open(filename, newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            account_number = row["account_number"]
            owner_name = row["owner_name"]
            quantity = float(row["quantity"])
            account_type = row["account_type"]

# account objects and store them in the accounts dictionary
            if account_type == "checking":
                overdraft_limit = float(row["overdraft_limit"])
                accounts[account_number] = CheckingAccount(
                    account_number, owner_name, quantity, overdraft_limit
                )
            elif account_type == "savings":
                withdrawal_limit = int(row["withdrawal_limit"])
                accounts[account_number] = SavingsAccount(
                    account_number, owner_name, quantity, withdrawal_limit
                )
    return accounts

# save account data to CSV
def save_accounts(filename, accounts):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "account_number", "account_type", "quantity", "owner_name", "overdraft_limit", "withdrawal_limit"
        ])

# write account data to CSV
        for account in accounts.values():
            if isinstance(account, CheckingAccount):
                writer.writerow([
                    account.account_number,
                    "checking",
                    account.quantity,
                    account.owner_name,
                    account.overdraft_limit,
                    ""
                ])
            elif isinstance(account, SavingsAccount):
                writer.writerow([
                    account.account_number,
                    "savings",
                    account.quantity,
                    account.owner_name,
                    "",
                    account.withdrawal_limit
                ])

# transfer funds between accounts
def transfer(accounts, from_account_number, to_account_number, amount):
    if from_account_number not in accounts or to_account_number not in accounts:
        print("Invalid account numbers. Please check that both accounts exist.")
        return

    if amount <= 0:
        print("Please enter a valid transfer amount.")
        return

    from_account = accounts[from_account_number]
    to_account = accounts[to_account_number]

# handle transfer for checking accounts and savings accounts
    if isinstance(from_account, CheckingAccount):
        if from_account.quantity + from_account.overdraft_limit >= amount:
            from_account.quantity -= amount
            to_account.quantity += amount
            print(f"Transferred ${amount} from {from_account.owner_name} to {to_account.owner_name}.")
        else:
            print("Transfer denied: Overdraft limit exceeded.")

    elif isinstance(from_account, SavingsAccount):
        if from_account.withdrawals_this_month < from_account.withdrawal_limit and from_account.quantity >= amount:
            from_account.quantity -= amount
            from_account.withdrawals_this_month += 1
            to_account.quantity += amount
            print(f"Transferred ${amount} from {from_account.owner_name} to {to_account.owner_name}.")
        else:
            print("Transfer denied: Withdrawal limits or insufficient funds.")

# this is the main function of the banking application
accounts = load_accounts(r"C:\Users\juand\OneDrive\Desktop\MIDTERM\accounts.csv")
while True:
    print("\nWelcome to the Banking Application. Your money will be safe and growing with us")
    print("\n1. View All Accounts")
    print("2. Deposit")
    print("3. Transfer")
    print("4. Withdraw")
    print("5. Exit")

    choice = input("Select an option: ")
# view all accounts
    if choice == "1":
        for account in accounts.values():
            print(f"Account Number: {account.account_number}, "
                    f"Account Holder: {account.owner_name}, "
                    f"quantity: ${account.quantity}")
# deposit
    elif choice == "2":
        account_number = input("Which account would you like to deposit to? ")
        if account_number in accounts:
            amount = float(input("Enter the deposit amount you want to make: "))
            accounts[account_number].deposit(amount)
        else:
            print("Invalid account number. Check the account number and try again.")

# transfer
    elif choice == "3":
        from_account_number = input("Enter the account number to send from: ")
        to_account_number = input("Enter the account number to send to: ")
        amount = float(input("Enter the transfer amount: "))
        transfer(accounts, from_account_number, to_account_number, amount)

# withdraw
    elif choice == "4":
        account_number = input("Enter the account number: ")
        if account_number in accounts:
            amount = float(input("Enter the withdrawal amount: "))
            accounts[account_number].withdraw(amount)
        else:
            print("Invalid account number. Check the account number and try again.")

# exit and save changes
    elif choice == "5":
        save_accounts("accounts.csv", accounts)
        print("Changes saved successfully. Exiting.")
        break
    else:
        print("Invalid choice. Please try again.")