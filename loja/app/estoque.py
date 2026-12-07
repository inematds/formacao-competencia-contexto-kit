"""Estoque em memória: saldo por código de produto (sku)."""

SALDO = {"PAO-FERM": 40, "BOLO-CEN": 12, "CAFE-500": 25, "GELEIA-MOR": 8}


def disponivel(sku):
    return SALDO.get(sku, 0)


def reservar(sku, qtd):
    if qtd <= 0:
        raise ValueError("quantidade precisa ser maior que zero")
    if disponivel(sku) < qtd:
        raise ValueError(f"sem estoque de {sku}: pedido {qtd}, saldo {disponivel(sku)}")
    SALDO[sku] -= qtd


def devolver(sku, qtd):
    SALDO[sku] = SALDO.get(sku, 0) + qtd
