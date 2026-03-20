# 1. Inversão de string usando pilha 
# Escreva um programa que inverta uma palavra usando uma pilha.

# Exemplo:

# Entrada:
# ALGORITMO
# Saída Esperada:
# OMTIROGLA

# Dica:
# Empilhar cada caractere
# Desempilhar até a pilha esvaziar

class Node:

    def __init__(self,  data = 0):
        self.next = None
        self.data = data
        
class Stack:
    
    def __init__(self):
        self._size =0
        self.topo = None
        
    def push(self, data):
        
        for i in data: 
            new_node = Node(i)    
            new_node.next = self.topo   # o novo nó aponta para o antigo elemento da pilha (antigo elemento vai para baixo)
            self.topo = new_node  # e o topo passa ser o novo nó
            self._size = self._size + 1
        
    def print_stack(self):
        pointer = self.topo
        if pointer:
            for _ in range(self._size):
                print(pointer.data, end= "")
                pointer= pointer.next
        else:
            print(" A pilha está vazia. ")
        
    def desempilhar(self):
        while self._size>0:
            print(self.topo.data, end="")
            self.topo = self.topo.next 
            self._size = self._size - 1

pilha = Stack()

pilha.push("algoritmo")
pilha.desempilhar()
