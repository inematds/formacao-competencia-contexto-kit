"""Frete da loja: grátis a partir de R$ 150,00 no pedido; abaixo disso, valor fixo por região."""

TABELA = {"sul": 18.0, "sudeste": 15.0, "centro-oeste": 22.0, "nordeste": 25.0, "norte": 30.0}
FRETE_GRATIS_A_PARTIR_DE = 150.0


def calcular(subtotal, regiao):
    if subtotal >= FRETE_GRATIS_A_PARTIR_DE:
        return 0.0
    if regiao not in TABELA:
        raise ValueError(f"região desconhecida: {regiao}")
    return TABELA[regiao]
