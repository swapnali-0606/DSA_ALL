
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def MergeTwoLists(List1, List2):
    dummy = ListNode(-1)
    current = dummy

    while List1 and List2:
        if List1.val <= List2.val:
            current.next = List1
            List1 = List1.next
        else:
            current.next = List2
            List2 = List2.next

        current = current.next

   
    current.next = List1 or List2

    return dummy.next


def display(head):
    while head:
        print(head.val, end=" -> ")
        head = head.next
    print("None")



List1 = ListNode(1)
List1.next = ListNode(3)
List1.next.next = ListNode(5)


List2 = ListNode(2)
List2.next = ListNode(4)
List2.next.next = ListNode(6)

print("First linked list:")
display(List1)

print("Second linked list:")
display(List2)

List3 = MergeTwoLists(List1, List2)

print("Merged sorted linked list:")
display(List3)
