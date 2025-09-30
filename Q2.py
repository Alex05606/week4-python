# Delete notde DLL
class Node:
    def __init__(self,data):
        self.data=data
        self.prev=None
        self.next=None
class doublylinkedlist:
    def __init__(self):
        self.head=None
    def insert_at_begining(self,data):
        new_node=Node(data)
        if self.head is None:
            self.head=new_node
            return
        new_node.next=self.head
        self.head.prev=new_node
        self.head=new_node
    def delete_node(self,key):
        if self.head is None:
            return
        current=self.head
        if current.data==key:
            if current.next:
                self.head=current.next
                self.head.prev=None
            else:
                self.head=None
                return
            if current.next is None:
                current.next.prev=None
            else:
                current.prev.next=current.next
                current.next.prev=current.prev
    def print(self):
        current=self.head
        while current:
            print(current.data,end=" ")
            current=current.next
            print()
dll=doublylinkedlist()
dll.insert_at_begining(10)
dll.insert_at_begining(20)
dll.insert_at_begining(30)
dll.insert_at_begining(40)
print("before delete: ")
dll.print()
dll.delete_node(30)
print("Afyter delete 30")
dll.print()


