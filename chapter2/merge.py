
class ListNode:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next


def MergeTwoLists(List1, List2):
    dummy = ListNode(0)
    current = dummy

    while List1 and List2:
        if List1.data <= List2.data:
            current.next = List1
            List1 = List1.next
        else:
            current.next = List2
            List2 = List2.next

        current = current.next

    if List1:
        current.next = List1
    else:
        current.next = List2

    return dummy.next


List1 = ListNode(10, ListNode(20, ListNode(30)))
List2 = ListNode(20, ListNode(40, ListNode(50)))

result = MergeTwoLists(List1, List2)

while result:
    print(result.data, end=" -> ")
    result = result.next

print("None")
