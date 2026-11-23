class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
top= None

def push(data):
    global top
    new=Node(data)
    new.next=top
    top=new


def pop():
    global top 
    if top is None:
        print("stack is empty")
    else:
        print("deleted:",top.data)
        top=top.next
        
def display():
    temp=top
    while temp:
            print(temp.data)
            temp=temp.next
            
push(10)
push(20)
push(30)
push(40)

print("stack :")
display()

pop()

print("after pop:")
display()
        
