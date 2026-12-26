class ATM:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        try:
            if amount <= 0:
                raise ValueError("Deposit amount must be positive!")

            self.balance += amount
            print("Deposit Successful!")

        except ValueError as e:
            print("Error:", e)

    def display(self):
        print("Account Holder:", self.name)
        print("Balance:", self.balance)


a1 = ATM("Nandini", 5000)

a1.deposit(2000)

a1.display()