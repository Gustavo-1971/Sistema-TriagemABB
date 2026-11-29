 #ProjetoTriagem

def intToBin(num):
    if num == 0:
        return "0"
    if num < 0:
        return "-" + intToBin(-num)
    if num == 1:
        return "1"
    return intToBin(num // 2) + str(num % 2)


def binToInt(texto):
    return int(texto.strip(), 2)


class Paciente:
    def __init__(self, nome, sintoma, prioridade):
        self.nome = nome
        self.sintoma = sintoma
        self.prioridade = prioridade

    def __lt__(self, other):
        if isinstance(other, Paciente):
            return self.prioridade < other.prioridade
        return self.prioridade < other

    def __gt__(self, other):
        if isinstance(other, Paciente):
            return self.prioridade > other.prioridade
        return self.prioridade > other

    def __eq__(self, other):
        if isinstance(other, Paciente):
            return self.prioridade == other.prioridade
        return self.prioridade == other

    def __str__(self):
        return f"[P{self.prioridade} | bin:{intToBin(self.prioridade)}] {self.nome} - {self.sintoma}"


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinaryTree:
    def __init__(self):
        self.root = None

    def insert(self, data):
        newNode = Node(data)

        if self.isEmpty():
            self.root = newNode
            return

        self.insertRecursive(self.root, newNode)

    def insertRecursive(self, currentNode, newNode):
        if newNode.data < currentNode.data:
            if currentNode.left is None:
                currentNode.left = newNode
            else:
                self.insertRecursive(currentNode.left, newNode)
        else:
            if currentNode.right is None:
                currentNode.right = newNode
            else:
                self.insertRecursive(currentNode.right, newNode)

    def isEmpty(self):
        return self.root is None

    def search(self, prioridade):
        return self._searchRecursive(self.root, prioridade)

    def _searchRecursive(self, currentNode, prioridade):
        if currentNode is None:
            return None
        if prioridade == currentNode.data.prioridade:
            return currentNode.data
        if prioridade < currentNode.data.prioridade:
            return self._searchRecursive(currentNode.left, prioridade)
        return self._searchRecursive(currentNode.right, prioridade)

    def inOrder(self):
        self._inOrderRecursive(self.root)

    def _inOrderRecursive(self, currentNode):
        if currentNode is not None:
            self._inOrderRecursive(currentNode.left)
            print(currentNode.data)
            self._inOrderRecursive(currentNode.right)

    def remove(self, prioridade):
        self.root = self._removeRecursive(self.root, prioridade)

    def _removeRecursive(self, currentNode, prioridade):
        if currentNode is None:
            return None

        if prioridade < currentNode.data.prioridade:
            currentNode.left = self._removeRecursive(currentNode.left, prioridade)
        elif prioridade > currentNode.data.prioridade:
            currentNode.right = self._removeRecursive(currentNode.right, prioridade)
        else:
            if currentNode.left is None:
                return currentNode.right
            if currentNode.right is None:
                return currentNode.left

            sucessor = self._minNode(currentNode.right)
            currentNode.data = sucessor.data
            currentNode.right = self._removeRecursive(currentNode.right, sucessor.data.prioridade)

        return currentNode

    def _minNode(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current
