from datetime import datetime
import csv

# ---------------- ACCOUNT CLASS ----------------
class Account:
    def __init__(self, acc_no, name, acc_type, balance=0):
        self.acc_no = acc_no
        self.name = name
        self.acc_type = acc_type
        self.balance = balance
        self.created_on = datetime.now().strftime("%Y-%m-%d")
        self.status = "Active"

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient Balance")
            return False
        self.balance -= amount
        return True

    def to_list(self):
        return [self.acc_no, self.name, self.acc_type,
                self.balance, self.status, self.created_on]


# ---------------- BANK SYSTEM ----------------
class Bank:
    def __init__(self):
        self.accounts = {}
        self.transactions = []

    def create_account(self):
        acc_no = int(input("Enter Account Number: "))
        name = input("Enter Name: ")
        acc_type = input("Enter Type (Savings/Current): ")
        balance = float(input("Enter Initial Balance: "))

        if acc_no in self.accounts:
            print("Account already exists")
            return

        self.accounts[acc_no] = Account(acc_no, name, acc_type, balance)
        print("Account Created Successfully")

    def deposit(self):
        acc_no = int(input("Enter Account Number: "))
        amount = float(input("Enter Amount: "))

        if acc_no in self.accounts:
            self.accounts[acc_no].deposit(amount)
            self.transactions.append((acc_no, "Deposit", amount, datetime.now()))
            print("Deposit Successful")
        else:
            print("Account Not Found")

    def withdraw(self):
        acc_no = int(input("Enter Account Number: "))
        amount = float(input("Enter Amount: "))

        if acc_no in self.accounts:
            if self.accounts[acc_no].withdraw(amount):
                self.transactions.append((acc_no, "Withdraw", amount, datetime.now()))
                print("Withdrawal Successful")
        else:
            print("Account Not Found")

    def transfer(self):
        from_acc = int(input("From Account: "))
        to_acc = int(input("To Account: "))
        amount = float(input("Enter Amount: "))

        if from_acc in self.accounts and to_acc in self.accounts:
            if self.accounts[from_acc].withdraw(amount):
                self.accounts[to_acc].deposit(amount)
                self.transactions.append((from_acc, "Transfer", amount, datetime.now()))
                print("Transfer Successful")
        else:
            print("Invalid Account")

    def view_account(self):
        acc_no = int(input("Enter Account Number: "))
        if acc_no in self.accounts:
            acc = self.accounts[acc_no]
            print(vars(acc))
        else:
            print("Account Not Found")

    def view_all(self):
        for acc in self.accounts.values():
            print(vars(acc))

    def save_to_csv(self):
        with open("accounts.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["AccNo", "Name", "Type", "Balance", "Status", "Created"])
            for acc in self.accounts.values():
                writer.writerow(acc.to_list())
        print("Data Saved to CSV")


# ---------------- MAIN MENU ----------------
bank = Bank()

while True:
    print("\nSMART BANKING SYSTEM")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. View Account")
    print("6. View All Accounts")
    print("7. Save Data")
    print("0. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        bank.create_account()
    elif choice == "2":
        bank.deposit()
    elif choice == "3":
        bank.withdraw()
    elif choice == "4":
        bank.transfer()
    elif choice == "5":
        bank.view_account()
    elif choice == "6":
        bank.view_all()
    elif choice == "7":
        bank.save_to_csv()
    elif choice == "0":
        print("Exiting...")
        break
    else:
        print("Invalid Choice")
