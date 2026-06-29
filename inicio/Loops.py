# For com lista
frutas = ["maçã", "banana", "uva"]
for fruta in frutas:
    print(fruta.upper())

# For com range + enumerate (índice + valor)
for indice, fruta in enumerate(frutas):
    print(f"{indice}: {fruta}")

# While (útil para menus e validações)
contador = 0
while contador < 5:
    print(contador)
    contador += 1
