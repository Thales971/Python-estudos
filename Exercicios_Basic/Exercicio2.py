'''
#Crie um dicionário que represente 4 produtos (nome como chave,
# preço como valor). Em seguida,
# faça:
#Depois:

#Adicione um novo produto
#Aumente 10% no preço de todos os produtos
#Imprima só os nomes dos produtos que custam mais de R$ 50

'''

produtos = {
    "Produto 1": 30.0,
    "Produto 2": 60.0,
    "Produto 3": 45.0,
    "Produto 4": 75.0
}

# Adicione um novo produto
produtos["Produto 5"] = 80.0

# Aumente 10% no preço de todos os produtos
for produto in produtos:
    produtos[produto] *= 1.1

# Imprima só os nomes dos produtos que custam mais de R$ 50
for produto, preco in produtos.items():
    if preco > 50:
        print(produto)

