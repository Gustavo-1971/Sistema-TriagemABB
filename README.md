# Sistema de Triagem Hospitalar (ABB)

Projeto desenvolvido em Python para gerenciar uma fila de triagem hospitalar utilizando uma **Árvore Binária de Busca (ABB)** como estrutura principal de organização por nível de prioridade.

# Como a ABB foi utilizada

Na aplicação, cada nó (`Node`) da `BinaryTree` armazena um objeto `Paciente` (`nome`, `sintoma` e `prioridade`), utilizando a `prioridade` como chave de ordenação por meio dos métodos especiais `__lt__`, `__gt__` e `__eq__`:

* **Subárvore esquerda (`left`):** pacientes com prioridade menor que a do nó atual.

* **Subárvore direita (`right`):** pacientes com prioridade maior ou igual à do nó atual.

# Funcionalidades e Métodos Principais

* **Cadastro de pacientes (`insert` / `insertRecursive`):** insere o paciente na posição correta da árvore conforme sua prioridade.

* **Busca por prioridade (`search` / `_searchRecursive`):** localiza um paciente percorrendo apenas o ramo correspondente da ABB.

* **Listagem ordenada (`inOrder` / `_inOrderRecursive`):** percorre a árvore em ordem (*esquerda → nó atual → direita*), exibindo os pacientes em ordem crescente de prioridade.

* **Remoção / atendimento (`remove` / `_removeRecursive` / `_minNode`):** remove um paciente pela prioridade e reorganiza a árvore (utilizando o sucessor *in-order* via `_minNode` quando o nó possui dois filhos).

* **Conversão numérico-binária (`intToBin` / `binToInt`):** utilitários para converter valores entre decimal e binário, exibindo também a prioridade em formato binário no `__str__` de `Paciente`.

# Estrutura do Repositório

* `triagem.py`: implementação completa das funções auxiliares (`intToBin`, `binToInt`), das classes (`Paciente`, `Node`, `BinaryTree`) e do menu interativo (`menu()`).

# Como Executar

1. Certifique-se de ter o **Python 3** instalado.

2. Clone o repositório ou baixe o arquivo `triagem.py`:

   git clone https://github.com/Gustavo-1971/Sistema-TriagemABB.git
   cd Sistema-TriagemABB
   

3. Execute o programa no terminal:
   python triagem.py
   
