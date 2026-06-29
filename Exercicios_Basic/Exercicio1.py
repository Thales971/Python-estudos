
'''

#Listas + Comprehension
#Crie uma lista com os números de 1 a 20. Gere duas novas listas:

#Uma só com os números pares
#Uma com o quadrado de cada número ímpar

'''


# Criação da lista de números de 1 a 20
numeros = list(range(1, 21))

print("Números de 1 a 20:", numeros)

# Lista com os números pares usando list comprehension
pares = [num for num in numeros if num % 2 == 0]
print("Números pares:", pares)

# Lista com o quadrado de cada número ímpar usando list comprehension
impares_quadrados = [num ** 2 for num in numeros if num % 2 != 0]
print("Quadrados dos números ímpares:", impares_quadrados)
