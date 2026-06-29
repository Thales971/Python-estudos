"""
Exercício 6 – Função + Média
Crie uma função chamada calcular_media que receba uma lista de números e
retorne a média.
Se a lista estiver vazia, retorne 0.0.
"""

from typing import List


def calcular_media(numeros: List[float]) -> float:
    """Calcula a média de uma lista de números."""
    if not numeros:
        return 0.0
    return sum(numeros) / len(numeros)


# Exemplo de uso
print(calcular_media([1, 2, 3, 4, 5]))  # 3.0
print(calcular_media([]))  # 0.0
