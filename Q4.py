class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class CircularLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            new_node.next = self.head
            return
        current = self.head
        while current.next != self.head:
            current = current.next
        current.next = new_node
        new_node.next = self.head

    def insert_at_beginning(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            new_node.next = self.head
            return
        current = self.head
        while current.next != self.head:  
            current = current.next
        current.next = new_node
        new_node.next = self.head
        self.head = new_node

    def display(self):
        if self.head is None:
            print("Empty linked list")
            return
        current = self.head
        while True:
            print(current.data, end="  ")
            current = current.next
            if current == self.head: 
                break
        print()
cll = CircularLinkedList()   
cll.insert_at_beginning(70)
cll.insert_at_beginning(60)
cll.insert_at_beginning(50)

cll.display()

        

        

