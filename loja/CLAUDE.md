# Loja da Padaria Bom Grão

Python 3 puro, sem framework e sem dependências. Testes com `unittest`.

## Comando
- Testes: `python3 -m unittest` dentro de `loja/`. Rode antes de dizer que terminou; se falhar, mostre a saída.

## O que você erraria sem isto
- Nunca use `pytest`: o projeto usa `unittest`.
- Não leia o `.env`: ele guarda as chaves. Se precisar de um valor, pergunte.
- Regra de negócio fica em `app/`; `api/` só traduz o resultado de `app/` em `(status, resposta)`.
- Mudança pequena e simples: a equipe que mantém a loja tem duas pessoas.

## Onde estão as outras regras (carregam sozinhas, só quando servem)
- API: `.claude/rules/api.md`, ao mexer em `api/`.
- Testes: `.claude/rules/testes.md`, ao mexer em `tests/`.
- Documentação: `.claude/rules/docs.md`, ao mexer em `docs/`.
- Estoque: `.claude/rules/estoque.md`, ao mexer em `app/estoque.py` ou `app/pedidos.py`.
- Frete: `.claude/rules/frete.md`, ao mexer em `app/frete.py` ou no teste dele.

## Memória
- O resumo de `.memory/PRIME.md` entra sozinho em toda sessão (hook em `.claude/settings.json`).
- Ao terminar uma tarefa, atualize `.memory/contexto.md` e a linha "Agora:" do PRIME.md.
