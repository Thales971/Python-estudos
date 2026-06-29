"""
Funções em Python - Exemplos didáticos
"""

from typing import List, Dict, Optional, TypedDict


# ============================================================
# 1. Função básica
# ============================================================
def saudacao(nome: str) -> str:
    """Retorna uma mensagem de saudação personalizada."""
    return f"Olá, {nome}! Bem-vindo ao sistema."


# Usando a função
mensagem = saudacao("Thales")
print(mensagem)


# ============================================================
# 2. Parâmetros com valores padrão
# ============================================================
def calcular_desconto(preco: float, percentual: float = 10.0) -> float:
    """Calcula o preço com desconto."""
    desconto = preco * (percentual / 100)
    return preco - desconto


print(calcular_desconto(100))       # usa 10% padrão
print(calcular_desconto(100, 20))   # 20% de desconto


# ============================================================
# 3. Type Hints avançados (úteis no FastAPI)
# ============================================================
class ResumoPedidos(TypedDict):
    cliente: str
    total: float
    quantidade_pedidos: int


def processar_pedidos(
    pedidos: List[Dict[str, float]],
    cliente: str,
    cupom: Optional[str] = None
) -> ResumoPedidos:
    """Processa uma lista de pedidos e retorna o total."""
    total = sum(pedido["valor"] for pedido in pedidos)

    if cupom == "DESCONTO10":
        total *= 0.9

    return {
        "cliente": cliente,
        "total": round(total, 2),
        "quantidade_pedidos": len(pedidos)
    }
