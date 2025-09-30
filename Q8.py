class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class linkedlist:
    def __init__(self):
        self.head=None
    def append(self,data):
        new_node=Node(data)
        if not self.head:
            self.head=new_node
            return
        current=self.head
        while current.next:
            current=current.next
        current.next=new_node
    def print(self):
        current=self.head
        while current:
            print(current.data,end=" ")
            current=current.next
            print()
    def pair_wise_swap(self):
        if self.head is None or self.head.next is None:
            return
        prev=None
        current=self.head
        self.head=current.next
        while current and current.next:
            nxt=current.next
            nxt_pair=nxt.next
            nxt.next=current
            current.next=nxt_pair
            if prev:
                prev.next=nxt
            prev=current
            current=nxt_pair
ll=linkedlist()
for i in range(1,7):
    ll.append(i)
print("Original list")
ll.print()
ll.pair_wise_swap()
print("After swap")
ll.print()




