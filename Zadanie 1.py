class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

def addElement(head, value):
    new_node = Node(value)

    if head is None:
        return new_node

    p = head # Zmienna pomocnicza p
    while p.next is not None:
        p = p.next

    p.next = new_node
    return head

# Dodawanie elementów
head = None
head = addElement(head, 1)
head = addElement(head, 3)
head = addElement(head, 2)


# Wypisywanie danych z listy
p = head
while p is not None:
    print(p.value, end=" -> ")
    p = p.next
print("None")
