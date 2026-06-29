"""
Exercício 5 – Função + Adicionar Item
Crie uma função chamada adicionar_item que receba uma lista e um item,
adicione o item na lista e retorne a lista atualizada.
Use type hints corretos.
"""

from typing import List, Any


def adicionar_item(lista: List[Any], item: Any) -> List[Any]:
    """Adiciona um item à lista e retorna a lista atualizada."""
    lista.append(item)
    return lista


# Exemplo de uso
minha_lista = [1, 2, 3]
minha_lista = adicionar_item(minha_lista, 4)
print(minha_lista)  # [1, 2, 3, 4]
