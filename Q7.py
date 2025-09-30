# check if linked list is circular
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
    def  circular(head):
        if head is None:
            return True
        current=head.next
        while current is not None and current!=head:
            current=current.next
        return current==head
# in case of circular linked list:
head1=Node(1)
head1.next=Node(4)
head1.next.next=Node(5)
head1.next.next.next=head1
print(Node.circular(head1))
head2=Node(7)
head2.next=Node(20)
head2.next.next=Node(30)
print(Node.circular(head2))
print(Node.circular(None))



