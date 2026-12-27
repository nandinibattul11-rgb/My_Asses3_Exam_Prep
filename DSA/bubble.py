def bubble_sort(marks):
    n = len(marks)
    for i in range(n):
        for j in range(0,n-i-1):
            if marks[j] > marks[j+1]:
                marks[j], marks[j+1] = marks[j+1], marks[j]
            print("Sorted Marks:",marks)
        
marks = []
while True:
    print("--Student Marks--")
    print("1.Accept Students Marks")
    print("2.Sort their Marks")
    print("3.Displaying Sorted Marks")
    print("4.Exit")
    
    choice = int(input("Enter Your Choice: "))
    
    if choice == 1:
        marks = list(map(int,input("Enter Your Marks: ").split()))
        
    elif choice == 2:
        if len(marks) == 0:
            print("Marks Are Not Entered")
        else:
            bubble_sort(marks)
            
    elif choice == 3:
        print("Marks: ",marks)
        
    elif choice == 4:
        print("Program Ended")
        break
    else:
        print("Invalid Choice!")