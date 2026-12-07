"""Fecha um pedido: soma os itens, reserva o estoque e calcula o frete."""
from app import estoque, frete


def fechar(itens, regiao):
    """itens = [(sku, quantidade, preço unitário)]"""
    subtotal = round(sum(qtd * preco for _, qtd, preco in itens), 2)
    reservados = []
    try:
        for sku, qtd, _ in itens:
            estoque.reservar(sku, qtd)
            reservados.append((sku, qtd))
        valor_frete = frete.calcular(subtotal, regiao)
    except ValueError:
        for sku, qtd in reservados:
            estoque.devolver(sku, qtd)
        raise
    return {"subtotal": subtotal, "frete": valor_frete, "total": round(subtotal + valor_frete, 2)}
