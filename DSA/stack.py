class Railway:
    def __init__(self,parcel_id,cust_name,parcel_weight):
        self.parcel_id = parcel_id
        self.cust_name = cust_name
        self.parcel_weight = parcel_weight
        self.next = None
        
class stack:
    def __init__(self):
        self.top = None
        self.cnt = 0
        
    def isempty(self):
        return self.top is None
    
    def push(self,new_node):
        new_node.next = self.top
        self.top = new_node
        self.cnt += 1
        
    def pop(self):
        if self.top is None:
            print("Stack IS Empty!")
        else:
            temp = self.top
            print("Popped Element is: ",temp.parcel_id)
            self.top = self.top.next
            temp = None
            self.cnt -= 1
            
    def search(self,key):
        temp = self.top
        while temp:
            if temp.parcel_id == key:
                print("railway parcel id",
                      temp.parcel_id,"found")
                return 
            temp = temp.next
        print("Not Found")
        
    def print(self):
        if self.top is None:
            print("Parcels Are Not There")
        else:
            print("Parcel's Are")
            temp = self.top
            while temp:
                print(temp.parcel_id,temp.cust_name,temp.parcel_weight)
                temp = temp.next

st = stack()
st.push(Railway(101,"Priya",30))
st.push(Railway(105,"Soumya",40))
st.push(Railway(108,"Anuradha",35))
st.push(Railway(104,"Aarya",32))
st.push(Railway(106,"Kamla",34))
st.push(Railway(103,"Vimla",38))
st.print()
st.pop()
st.search(105)
print("Total Parcel's are:",st.cnt)