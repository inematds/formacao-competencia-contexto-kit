"""Rotas da API da loja (sem framework: cada rota recebe o corpo e devolve (status, resposta))."""
from app import pedidos


def post_pedido(corpo):
    itens = corpo.get("itens") or []
    regiao = corpo.get("regiao", "")
    if not itens:
        return 400, {"erro": "pedido sem itens"}
    try:
        return 201, pedidos.fechar([(i["sku"], i["qtd"], i["preco"]) for i in itens], regiao)
    except (KeyError, ValueError) as e:
        return 400, {"erro": str(e)}
