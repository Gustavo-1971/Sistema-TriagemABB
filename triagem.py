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
