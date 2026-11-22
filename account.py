from transaction import Transaction


class BankAccount:
    def __init__(self, account_number, balance, owner):
        self.account_number = account_number
        self.balance = balance
        self.owner = owner
        self.transactions = []

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.balance += amount
        receipt = Transaction("deposit", amount)
        self.transactions.append(receipt)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        if self.balance < amount:
            raise ValueError("Insufficient balance")
        self.balance -= amount
        receipt = Transaction("withdraw", amount)
        self.transactions.append(receipt)