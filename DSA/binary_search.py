arr = []

while True:
    print("\n--- Binary Search ---")
    print("1. Accept Array")
    print("2. Search Element")
    print("3. Display Array")
    print("4. Exit")

    ch = int(input("Enter Choice: "))

    if ch == 1:
        arr = list(map(int, input("Enter Elements: ").split()))
        arr.sort()

    elif ch == 2:
        key = int(input("Enter Element To Search: "))

        low = 0
        high = len(arr) - 1

        while low <= high:
            mid = (low + high) // 2

            if arr[mid] == key:
                print("Element Found At Position:", mid + 1)
                break

            elif key > arr[mid]:
                low = mid + 1

            else:
                high = mid - 1

        else:
            print("Element Not Found")

    elif ch == 3:
        print("Array:", arr)

    elif ch == 4:
        print("Program Ended")
        break

    else:
        print("Invalid Choice!")