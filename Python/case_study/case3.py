import re
class Appointment:
    def __init__(self,pname,age,app_time):
        self.pname = pname
        self.age = age
        self.app_time = app_time
        
    def check_age(self):
        try:
            if self.age <= 0:
                raise ValueError("Age Must be Greater than Zero")
            print("Patient Details")
            print("Patient Name: ",self.pname)
            print("Age: ",self.age)
            print("Appointment Time: ",self.app_time)
        except ValueError as e:
            print("Error: ",e)
        
    def validate_name(self,pname):
        pattern = r"[a-zA-Z]+ "
        if re.fullmatch(pattern,self.pname):
            print("Valid Name")
        else:
            print("Invalid Name")
                           
import doctor as d
d1 = d.doc_details('Ravi','Neurologist')
print(d1)

a1 = Appointment("1rpita",11,'12-12-26')
a1.check_age()
a1.validate_name(a1.pname)

if re.fullmatch(r"[a-zA-Z]+ ",a1.pname):
    a1.check_age()