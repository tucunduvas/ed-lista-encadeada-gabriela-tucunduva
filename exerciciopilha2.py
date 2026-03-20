# 2. Verificação de parênteses
# Implemente um verificador de parênteses confirmando se os mesmos estão balanceados.

# Exemplo:

# Válido:
# ((A+B) * C)
# Inválido:
# (A+B))

# Teste:

# ((A+B) * C)
# (A+B))
# ((A+B)

class Node:

    def __init__(self, data = 0):
        self.next = None
        self.data = data

class Stack:

    def __init__(self):
        self.topo = None
        self._size = 0

    def verificar_parenteses(self, input):
        contador = 0
        
        for i in input:
            if i == "(":
                new_node = Node(i)
                new_node.next = self.topo 
                self.topo = new_node
                self._size += 1
            elif self.topo:
                if i == ")":
                    novo_topo = self.topo.next
                    self.topo = novo_topo
                    self._size -= 1
            else:
                if i == ")":
                    contador += 1

        if self.topo or contador>0:
            print(f"Os parênteses estão desequilibrados: {input}")
        else:
            print(f"Os parênteses estão equilibrados: {input}")

    def mostrar_pilha(self):
            pointer = self.topo
            for _ in range(self._size):
                print(pointer.data, end="")
                pointer = pointer.next

pilha = Stack()
pilha2 = Stack()
pilha3 = Stack()
pilha4 = Stack()
print("Teste 1")
pilha.verificar_parenteses("((A+B)+C)))))")

print(" ")
print("Teste 2")
pilha2.verificar_parenteses("((A+B) * C)")

print(" ")
print("Teste 3")
pilha3.verificar_parenteses("(A+B))")

print(" ")
print("Teste 4")
pilha4.verificar_parenteses("((A+B)")
