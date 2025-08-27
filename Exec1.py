
from No import No
from Stack import Stack


root = No(10)

root.esquerda = No(5)
root.esquerda.esquerda = No(2)
root.esquerda.direita = No(7)

root.direita = No(15)
root.direita.direita = No(20);


def pre_ordem_iterativo(raiz):
    pilha = Stack()

    if raiz is None:
        return

    pilha.push(raiz)

    while not pilha.is_empty():
        no_atual = pilha.pop()
        print(no_atual.valor)

        if no_atual.direita:
            pilha.push(no_atual.direita)
        if no_atual.esquerda:
            pilha.push(no_atual.esquerda)


pre_ordem_iterativo(root)