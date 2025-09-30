# Insertation at begining DLL
class Node:
    def __init__(self,data):
        self.data=data
        self.prev=None
        self.next=None
class Doublylinkedlist:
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
        def print(self):
             current=self.head
             while current:
                  print(current.data,end=" ")
                  current=current.next
                  print()
dll=Doublylinkedlist()
dll.insert_at_begining(10)
dll.insert_at_begining(20)
dll.insert_at_begining(30)
dll.print()
           
             



    