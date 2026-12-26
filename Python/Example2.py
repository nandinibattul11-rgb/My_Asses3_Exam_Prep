class BankAccount:
    def __init__(self,holder_name,balance):
        self.holder_name = holder_name
        self.balance = balance
    
    def withdrawl(self,amount):    
        try:
            if amount > self.balance:
                raise ValueError("Insufficient Balance!")
            else:
                self.balance = self.balance - amount
                print("Withdrawl Successful")
                
        except ValueError as e:
            print("Error:",e)
            
    def print(self):
        print("Account Holder:",self.holder_name)
        print("Available Balance:",self.balance)

        
b1 = BankAccount("Nandini",20000)
b1.withdrawl(21000)
b1.print()
        
    
    
        
    
