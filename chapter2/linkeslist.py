
class Node :
    def __init__(self,data,next=None,prev=None):
        
        self.next=next
        self.prev=prev
        self.data=data

        
node1=Node(10)
node2=Node(20)
node3=Node(30)
node4=Node(40)
        
node1.next=node2
node2.prev=node1
node2.next=node3
node3.prev=node2
node3.next=node4
node4.prev=node3
        
current=node1
while current is not None :
    print(current.data,end="->")
    current=current.next
    
print("None")
        