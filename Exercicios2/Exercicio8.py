"""Exercício 4 (desafio)
Crie uma função buscar_produto que receba um dicionário de produtos e o nome
de um produto.
Retorne o preço se encontrar, ou None se não encontrar.
Use type hints."""

from typing import Dict, Optional


def buscar_produto(
    produtos: Dict[str, float],
    nome_produto: str
) -> Optional[float]:
    """Busca o preço de um produto pelo nome."""
    return produtos.get(nome_produto)


# Exemplo de uso
produtos = {
    "Produto 1": 30.0,
    "Produto 2": 60.0,
    "Produto 3": 45.0,
    "Produto 4": 75.0
}

# Testando a função
print(buscar_produto(produtos, "Produto 2"))  # 60.0

print(buscar_produto(produtos, "Produto 5"))  # None
