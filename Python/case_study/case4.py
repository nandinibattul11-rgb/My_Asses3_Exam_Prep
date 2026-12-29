import os
print(os.getcwd())

sname = str(input("Enter Student Name: "))
roll_no = int(input("Enter Roll_No: "))
marks = int(input("Enter Marks: "))

with open ("case_study/students.txt","w") as file:   
    file.write("Student Name: "+sname+"\n")
    file.write("Roll No: "+str(roll_no)+"\n")
    file.write("Marks: "+str(marks)+"\n")
    
with open ("case_study/students.txt","a") as file:   
    file.write("Student Name: "+sname+"\n")
    file.write("Roll No: "+str(roll_no)+"\n")
    file.write("Marks: "+str(marks)+"\n")
try:    
    file = open("students.txt","r")
    print(file.read())
except FileNotFoundError:
    print("File Not Found")
    
file.close()

