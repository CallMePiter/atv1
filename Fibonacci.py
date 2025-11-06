import random
import time

# 1. Busca em Lista

def pesquisa_sequencial(lista, valor):
    comparacoes = 0
    for i in range(len(lista)):
        comparacoes += 1
        if lista[i] == valor:
            return i, comparacoes
    return -1, comparacoes

def pesquisa_binaria(lista, valor):
    inicio = 0
    fim = len(lista) - 1
    comparacoes = 0
    while inicio <= fim:
        meio = (inicio + fim) // 2
        comparacoes += 1
        if lista[meio] == valor:
            return meio, comparacoes
        elif lista[meio] < valor:
            inicio = meio + 1
        else:
            fim = meio - 1
    return -1, comparacoes

print("=== BUSCA EM LISTA ===")
lista = random.sample(range(0, 1000), 100)
valor = random.choice(lista)
print("Valor procurado:", valor)

inicio = time.time()
res, comp = pesquisa_sequencial(lista, valor)
fim = time.time()
print("Pesquisa Sequencial -> posição:", res, "| comparações:", comp, "| tempo:", round(fim - inicio, 6), "s")

lista.sort()
inicio = time.time()
res, comp = pesquisa_binaria(lista, valor)
fim = time.time()
print("Pesquisa Binária -> posição:", res, "| comparações:", comp, "| tempo:", round(fim - inicio, 6), "s")

print("\n=== ORDENAÇÃO ===")

def ordenacao_selecao(lista):
    for i in range(len(lista)):
        menor = i
        for j in range(i + 1, len(lista)):
            if lista[j] < lista[menor]:
                menor = j
        lista[i], lista[menor] = lista[menor], lista[i]
    return lista

def quicksort(lista):
    if len(lista) <= 1:
        return lista
    pivo = lista[len(lista)//2]
    esquerda = [x for x in lista if x < pivo]
    meio = [x for x in lista if x == pivo]
    direita = [x for x in lista if x > pivo]
    return quicksort(esquerda) + meio + quicksort(direita)

lista = [random.randint(0, 10000) for _ in range(1000)]

inicio = time.time()
ordenacao_selecao(lista.copy())
fim = time.time()
print("Ordenação por Seleção -> tempo:", round(fim - inicio, 6), "s")

inicio = time.time()
quicksort(lista.copy())
fim = time.time()
print("Quicksort -> tempo:", round(fim - inicio, 6), "s")

inicio = time.time()
sorted(lista)
fim = time.time()
print("Sorted (função do Python) -> tempo:", round(fim - inicio, 6), "s")

print("\n=== RECURSIVIDADE ===")

def fatorial(n):
    if n == 0 or n == 1:
        return 1
    return n * fatorial(n - 1)

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def soma_lista(lista):
    if len(lista) == 0:
        return 0
    return lista[0] + soma_lista(lista[1:])

print("Fatorial de 5 =", fatorial(5))
print("Fibonacci de 10 =", fibonacci(10))
print("Soma dos números da lista [1,2,3,4,5] =", soma_lista([1,2,3,4,5]))