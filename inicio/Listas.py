# Criação e manipulação básica
numeros = [10, 20, 30, 40, 50]

numeros.append(60)          # adiciona no final
numeros.insert(0, 5)        # insere na posição 0
numeros.pop()               # remove o último
numeros.remove(20)          # remove o primeiro valor 20

print(numeros[0])           # acesso por índice
print(len(numeros))         # tamanho

# List Comprehension (muito usado em backend)
quadrados = [x**2 for x in range(1, 6)]        # [1, 4, 9, 16, 25]
pares = [x for x in range(20) if x % 2 == 0]
