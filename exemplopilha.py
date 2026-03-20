# ultimo que entra primeiro que sai
# elemento do topo precisa ser removido

# push()
# Insere um novo elemento no topo da pilha.
#  pop()
# Remove o elemento que está no topo da pilha.
#  peek (ou top)
# Consulta o elemento do topo sem removê-lo.
#  isEmpty
# Verifica se a pilha está vazia.
class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None
        

class Stack:
    def __init__(self):
        self.topo = None
        self._size = 0

    def push(self, data):
        new_node = Node(data)    
        new_node.next = self.topo   # o novo nó aponta para o antigo elemento da pilha (antigo elemento vai para baixo)
        self.topo = new_node  # e o topo passa ser o novo nó
        self._size = self._size + 1
        
#2 é o topo da pilha
# inseri 3 
# 3 é o novo topo
# 

    def pop(self):
        if self.topo is None:
            return None
        removed = self.topo
        self.topo = self.topo.next
        self._size = self._size - 1
        return removed.data

    def peek(self):
        if self.topo is None:
            return None
        return self.topo.data
    
    def __len__(self):
        return self._size
s = Stack()

s.push(10)
s.push(20)
print(s.peek())
s.push(30)
print(s.peek())
s.pop()
print(s.peek())