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


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


if __name__ == "__main__":
    no = Node(10)
    print(no.data)
    print(intToBin(10))
    print(binToInt("1010"))
