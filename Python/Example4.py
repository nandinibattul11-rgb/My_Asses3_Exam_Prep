class Student:
    def __init__(self,name,roll_no,marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks
        
        if marks < 0 or marks > 100:
            raise ValueError("Marks Must be Between 0 and 100")
        
        self.marks = marks
            
    def calculate_grade(self):
        if self.marks >= 90:
            return f"Grade:A"
        if self.marks >= 75:
            return f"Grade:B"
        if self.marks >= 60:
            return f"Grade:C"   
        if self.marks < 60:
            return f"Grade:D"   
        
    def display_details(self):
        print("Student Details")
        print("Name: ",self.name)
        print("Roll No: ",self.roll_no)
        print("Marks: ",self.marks)
        print(self.calculate_grade())

try:
    s1 = Student("Priya",101,-1)
    s1.display_details()
except ValueError as e:
    print("Error:",e)      