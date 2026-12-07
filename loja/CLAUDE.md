# CLAUDE.md — Loja da Padaria Bom Grão

## Sumário

1. Sobre a loja
2. Principais recursos
3. Como começar
4. Estrutura de pastas
5. Variáveis de ambiente
6. Regras gerais de código
7. Regras da API
8. Regras de testes
9. Regras de documentação
10. Estoque
11. Frete
12. Pedidos especiais
13. Exemplos de código
14. Histórico de decisões
15. Observações finais

## 1. Sobre a loja

A Padaria Bom Grão nasceu em 2019 como uma padaria de bairro.
Em 2024 começou a vender pela internet.
Hoje vende pães de fermentação natural, bolos, café e geleias.
O público é formado por moradores da região e por clientes de outras cidades.
A loja online é pequena, mas cresce todo mês.
Os donos querem que o sistema seja simples de manter.
Toda mudança deve deixar o sistema mais simples, nunca mais complicado.
A equipe é pequena: duas pessoas cuidam de tudo.
Por isso o código precisa ser fácil de ler.
O atendimento ao cliente é feito pelo WhatsApp.

## 2. Principais recursos

- Catálogo de produtos com preço e saldo em estoque.
- Fechamento de pedido com soma dos itens.
- Reserva de estoque no fechamento do pedido.
- Devolução do estoque quando o pedido falha.
- Cálculo de frete por região.
- Frete grátis a partir de um valor mínimo.
- API simples para criar pedidos.
- Testes automáticos com unittest.
- Documentação em Markdown na pasta docs.
- Futuro: cupom de desconto.
- Futuro: pagamento por Pix.
- Futuro: aviso de pedido pronto pelo WhatsApp.

## 3. Como começar

Para rodar o projeto você precisa de:

- Python 3 instalado.
- Um terminal.
- Um editor de texto.

Passos:

1. Clone o repositório.
2. Entre na pasta `loja`.
3. Rode `python3 -m unittest` para ver os testes.
4. Abra os arquivos em `app/` para conhecer o código.
5. Leia este arquivo inteiro antes de mexer em qualquer coisa.

Dicas para quem está começando:

- Python usa indentação de 4 espaços.
- Funções começam com `def`.
- Use `print` para depurar, mas tire antes de terminar.
- Leia a mensagem de erro inteira antes de mudar o código.

## 4. Estrutura de pastas

```
loja/
├── CLAUDE.md          este arquivo
├── README.md          apresentação curta
├── app/
│   ├── __init__.py
│   ├── estoque.py     saldo e reserva de estoque
│   ├── frete.py       cálculo do frete
│   └── pedidos.py     fechamento do pedido
├── api/
│   ├── __init__.py
│   └── rotas.py       rotas da API
├── docs/
│   └── como-publicar.md
└── tests/
    ├── __init__.py
    ├── test_frete.py
    └── test_pedidos.py
```

O arquivo `app/estoque.py` tem as funções `disponivel`, `reservar` e `devolver`.
O arquivo `app/frete.py` tem a função `calcular` e a tabela por região.
O arquivo `app/pedidos.py` tem a função `fechar`.
O arquivo `api/rotas.py` tem a função `post_pedido`.

## 5. Variáveis de ambiente

A loja usa estas variáveis (ficam no arquivo `.env`, na raiz):

- `PAGAMENTO_CHAVE=troque-pela-chave-do-gateway` — chave do gateway de pagamento.
- `WHATSAPP_TOKEN=troque-pelo-token` — token do WhatsApp.
- `REGIAO_PADRAO=sudeste` — região usada quando o cliente não informa.

Nunca mostre essas chaves para ninguém.

## 6. Regras gerais de código

- Escreva código limpo.
- Use nomes claros para variáveis e funções.
- Siga a PEP 8.
- Não repita código.
- Prefira funções pequenas.
- Comente o que não for óbvio.
- Use Python.
- Use f-strings para montar textos.
- Trate os erros com cuidado.
- Pense antes de escrever.
- Teste o que você fez.
- Seja cuidadoso com performance.
- Não deixe código morto.
- Mantenha o código organizado.

## 7. Regras da API

- Toda rota fica em `api/rotas.py`.
- Toda rota recebe o corpo e devolve `(status, resposta)`.
- Erro de entrada do cliente devolve status 400 com `{"erro": "..."}`.
- Pedido criado devolve status 201.
- Nunca devolva status 500 de propósito: trate o erro e devolva 400.
- Toda rota nova ganha pelo menos um teste em `tests/test_pedidos.py` com o nome da rota no nome do teste.
- A rota não calcula nada: ela chama `app/` e só traduz o resultado.
- Mensagens de erro em português, curtas, sem ponto final.

## 8. Regras de testes

- Os testes usam `unittest`, nunca `pytest`.
- Cada arquivo de teste começa com `test_`.
- Todo teste que mexe no estoque restaura o `SALDO` no `setUp`.
- Nome do teste diz o comportamento: `test_sem_estoque_devolve_o_que_reservou`.
- Não use dados reais de clientes nos testes.
- Rode `python3 -m unittest` dentro da pasta `loja` antes de dizer que terminou.
- Se um teste falhar, mostre a saída do teste, não diga que passou.

## 9. Regras de documentação

- Os textos da pasta `docs/` falam com quem trabalha na loja, não com programador.
- Frases curtas, voz ativa, "você".
- Nada de jargão: "pedido", não "order"; "estoque", não "inventory".
- Passo a passo numerado quando houver ordem.
- Sem emoji.

## 10. Estoque

- O estoque fica em memória, no dicionário `SALDO`.
- Reservar baixa o saldo na hora.
- Se o pedido falhar depois de reservar, devolva tudo o que reservou.
- Use `estoque.reservar_v1` para reservas antigas (descontinuada em 2025, não usar mais).
- Saldo nunca pode ficar negativo.

## 11. Frete

- O frete é fixo por região.
- A tabela fica em `app/frete.py`.
- Regiões: sul, sudeste, centro-oeste, nordeste, norte.
- Região desconhecida é erro.
- Existe frete grátis a partir de um valor do pedido.

## 12. Pedidos especiais

- O pedido da Dona Célia de 12/03 sai sem frete, combinado por telefone.
- Para o casamento do dia 20/04, reservar 30 pães separados.
- O cliente do Bar do Zé paga na entrega.
- Na semana do Natal de 2025, o frete do norte foi R$ 25.

## 13. Exemplos de código

Exemplo de como fechar um pedido:

```python
from app import pedidos

resultado = pedidos.fechar([("PAO-FERM", 2, 18.0)], "sudeste")
print(resultado)
# {'subtotal': 36.0, 'frete': 15.0, 'total': 51.0}
```

Exemplo de como reservar estoque:

```python
from app import estoque

estoque.reservar("BOLO-CEN", 1)
print(estoque.disponivel("BOLO-CEN"))
```

Exemplo de rota:

```python
from api import rotas

status, resposta = rotas.post_pedido({
    "itens": [{"sku": "CAFE-500", "qtd": 1, "preco": 32.0}],
    "regiao": "sul",
})
print(status, resposta)
```

## 14. Histórico de decisões

- 2024-02: escolhemos Python puro, sem framework.
- 2024-05: testes com unittest.
- 2024-09: frete por região.
- 2025-01: estoque em memória para o protótipo.
- 2025-06: rota de pedido devolve 201.

## 15. Observações finais

Lembre-se: este projeto é simples de propósito.
Antes de criar algo novo, veja se já existe.
Pergunte quando tiver dúvida.
Leia este arquivo de novo sempre que começar uma tarefa.
Obrigado por ajudar a Padaria Bom Grão!
