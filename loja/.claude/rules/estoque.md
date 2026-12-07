---
paths:
  - "app/estoque.py"
  - "app/pedidos.py"
---

# Regras do estoque

- Reservar baixa o saldo na hora; o saldo nunca fica negativo.
- Se o pedido falhar depois de reservar, devolva tudo o que já reservou.
