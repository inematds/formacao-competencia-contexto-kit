---
paths:
  - "api/**/*.py"
---

# Regras da API

- Toda rota recebe o corpo e devolve `(status, resposta)`.
- Erro de entrada do cliente: status 400 com `{"erro": "..."}`, mensagem curta em português, sem ponto final.
- Pedido criado: status 201. Nunca devolva 500 de propósito.
- A rota não calcula nada: chama `app/` e traduz o resultado.
- Rota nova ganha pelo menos um teste em `tests/test_pedidos.py` com o nome da rota no nome do teste.
