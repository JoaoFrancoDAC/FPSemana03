from collections import deque

numeros_input = input()
numeros = list(map(int, numeros_input.split()))

pilha = deque(numeros)
print(pilha)
while pilha:
    elemento = pilha.pop()
    print(elemento * 2)