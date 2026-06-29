"""Exercício 7 – Funções + Menu
Transforme o menu do Exercício 4 do Módulo 1 em funções:
- exibir_menu()
- adicionar_item(itens: list) -> list
- listar_itens(itens: list) -> None
"""

from typing import List


def exibir_menu() -> None:
    """Exibe o menu de opções."""
    print("\n" + "=" * 30)
    print("📋 MENU PRINCIPAL")
    print("=" * 30)
    print("1. Adicionar item")
    print("2. Listar itens")
    print("3. Sair")
    print("=" * 30)


def adicionar_item(itens: List[str]) -> List[str]:
    """Solicita um item ao usuário e adiciona à lista."""
    item = input("Digite o nome do item: ").strip()

    if not item:
        print("❌ Item vazio não pode ser adicionado!")
        return itens

    itens.append(item)
    print(f"✅ Item '{item}' adicionado com sucesso!")
    return itens


def listar_itens(itens: List[str]) -> None:
    """Exibe todos os itens da lista."""
    if not itens:
        print("📭 Lista vazia!")
        return

    print("\n📦 Itens na lista:")
    for i, item in enumerate(itens, 1):
        print(f"   {i}. {item}")


def main() -> None:
    """Função principal que executa o menu."""
    itens: List[str] = []

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            adicionar_item(itens)
        elif opcao == "2":
            listar_itens(itens)
        elif opcao == "3":
            print("👋 Saindo do programa...")
            break
        else:
            print("❌ Opção inválida! Tente novamente.")


if __name__ == "__main__":
    main()
