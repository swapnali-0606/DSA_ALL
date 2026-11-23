stack=[]
MAX=5

def push(item):
    if len(stack)== MAX:
        print("overflow")
    else:
        stack.append(item)
        print(item,"inserted")
        
def pop():
    if len(stack)==0:
        print("underflow")
    else:
        item=stack.pop()
        print("deleted elements:",item)
        
def peek():
    if len(stack)==0:
        print("stack is empty")
    else:
        print("top element :",stack[-1])
        
def display():
    if len(stack)==0:
        print("stack is empty")
    else:
        print("stack elemets:",stack[::-1])
        
push(10)
push(20)
push(30)
push(40)
display()
peek()
pop()
display()