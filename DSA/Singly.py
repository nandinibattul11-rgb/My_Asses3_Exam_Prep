class Node:
    def __init__(self,Book_ID,Book_Name,Author_Name,no_of_copies):
        self.Book_ID = Book_ID
        self.Book_Name = Book_Name
        self.Author_Name = Author_Name
        self.no_of_copies = no_of_copies
        self.next = None
        
    def __init__(self):
        self.head = None
        self.cnt = 0
        
class LinkedList:
    def add(self,new_node):
        if self.new_node is None:
            self.head = new_node
        else:
            temp = self.head 
            while temp.next:
                temp = temp.next
            temp.next = new_node
        self.cnt += 1
        
    def search(self,key):
        temp = self.head 
        while temp:
            if temp.Book_ID == key:
                print(temp.Book_ID,"found")
                return
            temp = temp.next
        print(temp.Book_ID,"Not Found")
            
    def update(self,key,no_of_copies):
        temp = self.head
        while temp:
            if temp.Book_ID == key:
                temp.no_of_copies = no_of_copies
                print("No of Copies Updated")
            temp = temp.next
        print("ID not Found to Update")  
        
    def print(self):
        temp = self.head
        while temp:
            print(temp.data,end= " ")
            temp = temp.next
        print("None") 
        
l1 = LinkedList()
l1.add(101,"Maths","Aryabhatta",10)
l1.print()
    
    