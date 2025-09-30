class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class CircularLinkedList:
    def __init__(self):
        self.head = None
    def sortedinsert(self, data):
        new_node = Node(data)
        if self.head is None:
            new_node.next = new_node
            self.head = new_node
            return
        current = self.head
        if data < self.head.data:
            while current.next != self.head:
                current = current.next
            current.next = new_node
            new_node.next = self.head
            self.head = new_node
            return
        while (current.next != self.head) and (current.next.data < data):
            current = current.next
        new_node.next = current.next
        current.next = new_node
    def print_list(self):
        if not self.head:
            print("The list is empty")
            return
        current = self.head
        while True:
            print(current.data, end=" ")
            current = current.next
            if current == self.head:
                break
        print("(back to head)")
cll = CircularLinkedList()
cll.sortedinsert(10)
cll.sortedinsert(20)
cll.sortedinsert(30)
cll.sortedinsert(40)
cll.sortedinsert(5)   
cll.sortedinsert(25)  
cll.print_list()


    