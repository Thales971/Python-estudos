'''
Exercício 4 – While + Input
Faça um mini-menu de console que fica rodando até o usuário digitar “sair”.
Opções:

Adicionar item
Listar itens
Sair
'''

itens = []
while True:
    print("Menu:")
    print("1. Adicionar item")
    print("2. Listar itens")
    print("3. Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        item = input("Digite o item a ser adicionado: ")
        itens.append(item)
        print(f"Item '{item}' adicionado.")
    elif opcao == "2":
        print("Itens na lista:")
        for i, item in enumerate(itens, start=1):
            print(f"{i}. {item}")
    elif opcao == "3":
        print("Saindo do programa...")
        break
    else:
        print("Opção inválida. Tente novamente.")
