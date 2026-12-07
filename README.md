# Kit Contexto Enxuto

Kit do curso **Contexto: o que o agente lê** (Formação Competência com Agentes · curso 2 de 15, INEMA.CLUB, conteúdo aberto e gratuito).

Um projeto de exemplo (`loja/`, a loja online de uma padaria) que começa com um CLAUDE.md inchado, e as ferramentas para medir e enxugar o que o Claude Code lê. Python 3 puro (3.8 ou mais novo), sem dependências, sem chave de API. Nada aqui grava no seu `~/.claude`. Só o `garimpo.py` lê de lá (as suas conversas antigas), e só quando você roda sem `--raiz`.

## Uma tag por aula

| tag | o que muda no kit |
|---|---|
| `aula1` | a loja com o CLAUDE.md inchado + `ferramentas/medir.py` (o que entra sempre × sob demanda) e `ferramentas/conferir_claudemd.py` (os suspeitos) |
| `aula2` | CLAUDE.md raiz enxuto, regras de API, testes e docs em `.claude/rules/` |
| `aula3` | CLAUDE.md da pasta `api/`, `.claude/settings.json` que nega a leitura do `.env` |
| `aula4` | `ferramentas/garimpo.py` (busca em conversas antigas) + `conversas-exemplo/` + a decisão garimpada virando rule |
| `aula5` | subagentes `revisor` e `simplificador` em `.claude/agents/` + `ferramentas/conferir_agentes.py` + `prompts/subagentes.md` |
| `aula6` | `ferramentas/inventario.py`, `prompts/cartoes.md` e o bug do frete corrigido |
| `aula7` | memória mínima: `.memory/` + hook `SessionStart`/`PreCompact` que injeta o `PRIME.md` |

```bash
git clone https://github.com/inematds/formacao-competencia-contexto-kit ~/formacao-competencia-contexto-kit
cd ~/formacao-competencia-contexto-kit && git checkout -q aula1
python3 ferramentas/medir.py loja
```

## O processo, do início ao fim

1. 🧠 Você clona o kit e vai para a tag da aula (`git checkout -q aulaN`).
2. ⚙️ `python3 ferramentas/medir.py loja` mostra o que entra sempre e o que entra sob demanda.
3. ⚙️ `python3 ferramentas/conferir_claudemd.py loja/CLAUDE.md` aponta os suspeitos do CLAUDE.md.
4. 🧠 Você corta, move para rules e confere de novo (aulas 2 e 3).
5. ⚙️ `python3 ferramentas/garimpo.py buscar "termo"` acha decisões em conversas antigas (aula 4).
6. 🧠 Você delega a subagentes com os prompts de `prompts/` (aulas 5 e 6), dentro do Claude Code.
7. ⚙️ `python3 ferramentas/inventario.py loja` gera o esqueleto do inventário (aula 6).
8. ⚙️ O hook `loja/.claude/hooks/prime.py` injeta a memória mínima em toda sessão (aula 7).

Os testes da loja: `cd loja && python3 -m unittest` (até a tag `aula5`, um teste falha de propósito: é o bug que a aula 6 resolve).
