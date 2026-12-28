def partition(arr,low,high):
    pivot=arr[low]
    i=low+1
    j=high
    
    while i<=j:
        while i<=j and arr[i]<pivot:
            i+=1
        
        while i<=j and arr[j]>pivot:
            j-=1
        
        if i<=j:
            arr[i],arr[j]=arr[j],arr[i]
            i+=1
            j-=1
    arr[low],arr[j]=arr[j],arr[low]
    
    return j

def quick_sort(arr,low,high):
    if low<high:
        p=partition(arr,low,high)
        
        quick_sort(arr,low,p-1)
        
        quick_sort(arr,p+1,high)  
    return arr      
# arr=[6,3,70,30,2,24,56,2,45]
# quick_sort(arr,0,len(arr)-1)
# print("Sorted array:",arr)
    
arr=[]
while True:
    
    print("1.insert element in array")
    print("2.display")
    print("3.sort")
    print("4.exit")
    
    choice=int(input("Enter choice:"))
    
    if choice==1:
        arr = list(map(int,input("Enter Array Elements:").split()))
            
    elif choice==2:
        if len(arr)==0:
            print("array is empty")
        else:
            print("Array:",arr)
    
    elif choice==3:
        if len(arr)==0:
            print("Array is empty")
        else:
            quick_sort(arr,0,len(arr)-1)
            print("Sorted array:",arr)
    
    elif choice==4:
        print("exit")
        break
    else:
        print("Invalid choice")