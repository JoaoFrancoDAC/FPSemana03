from collections import deque

palavras_input = input()
palavras = palavras_input.split()
fila = deque(palavras)

print(fila)

print("Palavras:")
while fila:
    palavra = fila.popleft()
    if "a" in palavra:
        print(palavra)