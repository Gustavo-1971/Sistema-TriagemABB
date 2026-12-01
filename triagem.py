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


def menu():
    triagem = BinaryTree()

    while True:
        print("\nSISTEMA DE TRIAGEM (ABB): ")
        print("1 - Cadastrar paciente")
        print("2 - Buscar paciente por prioridade")
        print("3 - Listar pacientes ordenados por prioridade")
        print("4 - Encaminhar / remover paciente por prioridade")
        print("5 - Converter código/prioridade (Int <-> Binário)")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            while True:
                nome = input("Digite o nome do paciente: ").strip()
                sintoma = input("Digite o sintoma principal: ").strip()
                try:
                    prioridade = int(input("Digite a prioridade (número inteiro, ex.: 1 a 5): ").strip())
                    if not nome or not sintoma:
                        print("Erro: nome e sintoma não podem ficar vazios.")
                    else:
                        triagem.insert(Paciente(nome, sintoma, prioridade))
                        print("Paciente cadastrado na triagem!")
                except ValueError:
                    print("Erro: digite um número inteiro válido para a prioridade.")

                continuar = input("Deseja cadastrar outro paciente? (s/n): ").strip().lower()
                if continuar != "s":
                    break

        elif opcao == "2":
            if triagem.isEmpty():
                print("A árvore de triagem está vazia.")
                continue
            try:
                prioridade = int(input("Prioridade para buscar: ").strip())
                encontrado = triagem.search(prioridade)
                if encontrado:
                    print("Encontrado:", encontrado)
                else:
                    print("Nenhum paciente encontrado com essa prioridade.")
            except ValueError:
                print("Erro: digite um número inteiro válido.")

        elif opcao == "3":
            if triagem.isEmpty():
                print("Nenhum paciente na triagem no momento.")
            else:
                print("\n--- Pacientes ordenados por prioridade ---")
                triagem.inOrder()

        elif opcao == "4":
            if triagem.isEmpty():
                print("A árvore de triagem está vazia. Nada para remover.")
                continue
            try:
                prioridade = int(input("Prioridade do paciente a remover: ").strip())
                if triagem.search(prioridade) is None:
                    print("Paciente não encontrado para remoção.")
                else:
                    triagem.remove(prioridade)
                    print("Paciente removido da árvore.")
            except ValueError:
                print("Erro: digite um número inteiro válido.")

        elif opcao == "5":
            print("a) Inteiro para binário")
            print("b) Binário para inteiro")
            sub = input("Escolha (a/b): ").strip().lower()
            if sub == "a":
                try:
                    valor = int(input("Digite um número inteiro: ").strip())
                    print("Binário:", intToBin(valor))
                except ValueError:
                    print("Erro: digite um número inteiro válido.")
            elif sub == "b":
                texto = input("Digite um número binário (ex.: 101): ").strip()
                try:
                    print("Inteiro:", binToInt(texto))
                except ValueError:
                    print("Erro: texto binário inválido (use apenas 0 e 1).")
            else:
                print("Sub-opção inválida.")

        elif opcao == "0":
            print("Encerrando sistema de triagem.")
            break

        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    menu()
