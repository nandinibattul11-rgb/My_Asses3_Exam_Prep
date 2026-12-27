arr = []

while True:
    print("\n--- Student Marks Management ---")
    print("1. Accept Marks")
    print("2. Display Marks")
    print("3. Search Marks")
    print("4. Exit")

    choice = int(input("Enter Your Choice: "))

    if choice == 1:
        arr = list(map(int, input("Enter Student Marks: ").split()))

    elif choice == 2:
        print("Student Marks:", arr)
        
    elif choice == 3:
        if len(arr) == 0:
            print("Elements Are Not Allowed")
        else:
            key = int(input("Enter Marks To Search: "))
            found = False
            
            for i in range(len(arr)):
                if arr[i] == key:
                    print("Marks Found at position: ",i+1)
                    found = True
                    break

            if found == False:
                print("Marks Not Found")

    elif choice == 4:
        print("Program Ended")
        break

    else:
        print("Invalid Choice!")
