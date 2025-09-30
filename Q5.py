class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class CircularLinkedList:
    def __init__(self):
        self.head = None
    def create(self, n):
        self.head = Node(1)
        prev = self.head
        for i in range(2, n+1):  
            new_node = Node(i)
            prev.next = new_node
            prev = new_node
        prev.next = self.head     
    def josephus(self, k):
        current = self.head
        prev = None
        while current.next != current:  
            count = 1
            while count != k:
                prev = current
                current = current.next
                count += 1
            print("Eliminated:", current.data)
            prev.next = current.next    
            current = current.next      
        return current.data   
n = int(input("Enter number of people: "))
k = int(input("Enter step count k: "))
cll = CircularLinkedList()  
cll.create(n)
safe = cll.josephus(k)
print("Safe position is:", safe)

        






