class Node:
    def __init__(self, data = None):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self._size = 0
        self.tail = 0

    def size(self):
        return print("Tamanho da lista: ", self._size)

    def insert_beginning(self,value):

        if self.head:
            pointer = self.head
            self.head = Node(value)
            self.head.next = pointer
        else:
            self.head = Node(value)
        self._size += 1

    def insert_end(self,value):
        if self.head:
            pointer = self.head
            while(pointer.next):
                pointer = pointer.next
            pointer.next = Node(value)
        else:
            self.head = Node(value)
        self._size += 1


    def search(self, index):
        pointer = self.head 
        for _ in range(index):
            if pointer:
                pointer = pointer.next
            else:
                raise IndexError("list index out of range")  
        if pointer:
            return print("Nó encontrado: ", pointer.data)
        else:
            raise IndexError("list index out of range")
        
    def remove(self, index):
        pointer = self.head 
        for _ in range(index-1): 
            if pointer:
                pointer = pointer.next
            else:
                raise IndexError("list index out of range")  
        if pointer:
            removed_item = pointer.next
            removed_item_data = pointer.next.data 
            next_pointer = removed_item.next
            pointer.next = next_pointer 
            self._size -=1
            return print("Item removido: ", removed_item_data)
        else:
            raise IndexError("list index out of range")
        
    def print_list(self):
        pointer = self.head
        for i in range(self._size):
            if pointer:
                print(f"Nó {i}: ", pointer.data)
                pointer= pointer.next

    def is_empty(self):
        pointer = self.head
        if pointer:
            print(f"A lista não está vazia, valor do elemento head: {pointer.data}")
        else: 
            print("A lista está vazia")

lista2 = LinkedList()         
lista2.insert_beginning(1)
lista2.insert_end(2)
lista2.insert_end(9)
lista2.insert_end(4)
lista2.search(2) 
lista2.print_list()
lista2.size()
lista2.remove(2)
lista2.size()
lista2.print_list()
lista2.is_empty()
lista2.insert_beginning(10)
lista2.print_list()
lista2.search(1)
lista3 = LinkedList()
lista2.is_empty()

