class Product:
    def __init__(self,p_name,price,quantity):
        self.p_name = p_name
        self.price = price
        self.quantity = quantity
        
    def prod_info(self):
        try:
            if self.price <= 0 or self.quantity <= 0:
                raise ValueError("Price and Quantity should be Greater than Zero")
            print("Product Name:",self.p_name)
            print("Price:",self.price)
            print("Quantity:",self.quantity)
        except ValueError as e:
            print("Error:",e)
            
    def calculate_bill(self):
        Total_bill = self.quantity * self.price
        return Total_bill
import discount as d

p1 = Product('Lipstick',500,5)
p2 = Product('TV',18000,3)

p1.prod_info()
p2.prod_info()
Total_bill = p1.calculate_bill() + p2.calculate_bill()

di = d.discount_per(Total_bill)

print("Discount: ",di)
print("Final Bill: ",Total_bill-di)


