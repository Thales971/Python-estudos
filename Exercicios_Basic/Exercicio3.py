'''
Exercício 3 – Tuplas + Unpacking
Crie uma lista de tuplas (nome, idade). Use loop + unpacking para imprimir
apenas as pessoas maiores de 18 anos.
'''

pessoas = [("Alice", 17), ("Bob", 20), ("Charlie", 15), ("David", 22)]

for nome, idade in pessoas:
    if idade > 18:
        print(nome)
