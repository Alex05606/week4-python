#reverse a DLL
class Node:
    def __init__(self,data):
        self.data=data
        self.prev=None
        self.next=None
class doublylinkedlist:
    def __init__(self):
        self.head=None
    def insert_at_end(self,data):
        new_node=Node(data)
        if self.head is None:
            self.head= new_node
            return
        current=self.head
        while current.next:
            current=current.next
        current.next=new_node
        new_node.prev=current
    def reverse(self):
        current=self.head
        temp=None
        while current:
                temp=current.prev
                current.prev=current.next
                current.next=temp
                current=current.prev
        if temp:
                self.head=temp.prev
    def print(self):
        current=self.head
        while current:
            print(current.data,end=" ")
            current=current.next
            print()
dll=doublylinkedlist()
dll.insert_at_end(70)
dll.insert_at_end(80)
dll.insert_at_end(60)
dll.insert_at_end(20)
print("original\n")
dll.print()
dll.reverse()
print("reverse \n")
dll.print()
            
        
    