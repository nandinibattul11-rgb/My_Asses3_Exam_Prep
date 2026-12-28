
import re
class Student:
    def __init__(self,name,age,email):
        self.name = name
        self.age = age
        self.email = email
    
    def Stud_info(self):    
        try:
            if self.age <= 0:
                raise ValueError("Age Must be greater than 0")
            print("Valid Age")
        except ValueError as e:
            print("Error: ",e)
            
    def validate_email(self,email):
        pattern = r"[a-z]+@[a-z]+\.[a-z]+"
        
        if re.fullmatch(pattern,self.email):
            print("Valid Email")
        else:
            print("Invalid Email")
            
            
    def display_details(self):
        print("---Student Details---")
        print("Name:- ",self.name)
        print("Age:- ",self.age)
        print("Email:- ",self.email)
        
st = Student("Nandini",23,"nandinibattul@gmail.com")
st.Stud_info()
st.validate_email(st.email)              
if st.age > 0  and re.fullmatch(r"[a-z]+@[a-z]+\.[a-z]+", st.email):
    st.display_details()  
    