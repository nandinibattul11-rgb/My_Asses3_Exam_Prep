class Node:
    def __init__(self,Emp_ID,salary):
        self.left = None
        self.Emp_ID = Emp_ID
        self.right = None
        self.salary = salary

class BST: 
    def __init__(self):
        self.root = None
        
    def insert(self,new_node):
        if self.root is None:
            self.root = new_node
            return
        temp = self.root
        while True:
            if new_node.salary < temp.salary:
                if temp.left is None:
                    temp.left = new_node
                    return
                temp = temp.left
            else:
                if temp.right is None:
                    temp.right= new_node
                    return
                temp = temp.right
                
    def inorder(self,temp):
        if temp:
            self.inorder(temp.left)
            print(temp.salary,end=" ")
            self.inorder(temp.right)
        
    def search(self,key):
        temp = self.root
        while temp:
            if temp.Emp_ID == key:
                print("Emp ID",temp.Emp_ID,"Found")
                return
            elif key < temp.Emp_ID:
                temp = temp.left
            else:
                temp = temp.right
        print(temp.Emp_ID,"Not FOUND")
        
    def find_minmax(self):
        temp = self.root
        while temp.left:
           temp = temp.left
        print("\nMin Value: ",temp.salary)
        temp = self.root
        while temp.right:
           temp = temp.right
        print("Max Value: ",temp.salary)
        
bt = BST()
bt.insert(Node(101,23000))
bt.insert(Node(103,13000))
bt.insert(Node(102,29000))
bt.insert(Node(111,43000))
bt.insert(Node(106,56000))
bt.inorder(bt.root)
bt.find_minmax()
bt.search(103)
                
                
        