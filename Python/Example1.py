class Student:
    def __init__(self,Roll_No,Name,Marks):
        self.Roll_No = Roll_No
        self.Name = Name
        self.Marks = Marks
    
    def get_marks(self):
        return self.Marks

    def set_marks(self, Marks):
        self.Marks = Marks

    def print(self):
        print("---Student Details---")
        print("Roll_No:",self.Roll_No)
        print("Name:",self.Name)
        print("Marks:",self.Marks)
        
s1 = Student(101,"Nandini",89)
s1.print()
print("Old Marks:", s1.get_marks())
s1.set_marks(95)
print("Updated Marks:", s1.get_marks())