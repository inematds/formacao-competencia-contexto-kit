---
paths:
  - "tests/**/*.py"
---

# Regras dos testes

- Teste que mexe no estoque restaura `estoque.SALDO` no `setUp`.
- O nome do teste diz o comportamento: `test_sem_estoque_devolve_o_que_reservou`.
- Nada de dados reais de clientes.
