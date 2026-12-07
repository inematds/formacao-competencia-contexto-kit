#!/usr/bin/env python3
"""medir.py — mostra o que o Claude Code lê de um projeto e quando, com um tamanho estimado.

    python3 ferramentas/medir.py loja                      # o que entra sempre × o que entra sob demanda
    python3 ferramentas/medir.py loja --tocando api/rotas.py   # o que entra quando o Claude mexe nesse arquivo

Regras de carga (documentação do Claude Code, conferida em 07/12/2026):
  sempre      CLAUDE.md e CLAUDE.local.md da pasta onde a sessão abre (e de .claude/CLAUDE.md),
              rules de .claude/rules/ SEM o campo `paths`, e o que um hook SessionStart injeta.
  sob demanda CLAUDE.md de subpasta (quando o Claude lê ou edita algo nela) e rules COM `paths`
              (quando o Claude lê ou edita um arquivo que casa com o padrão).
Tokens: estimativa grosseira (caracteres ÷ 4). O número de verdade é o do /context, dentro da sessão.
Não lê o seu ~/.claude: só a pasta do projeto.
"""
import re
import sys
from pathlib import Path


def tokens(texto):
    return round(len(texto) / 4)


def glob_para_regex(padrao):
    """Glob no estilo do campo `paths`: ** (qualquer pasta), * (dentro de uma pasta), ?, {a,b}."""
    i, saida = 0, ""
    while i < len(padrao):
        c = padrao[i]
        if padrao.startswith("**/", i):
            saida += "(?:.*/)?"; i += 3; continue
        if padrao.startswith("**", i):
            saida += ".*"; i += 2; continue
        if c == "*":
            saida += "[^/]*"
        elif c == "?":
            saida += "[^/]"
        elif c == "{":
            fim = padrao.index("}", i)
            saida += "(?:" + "|".join(re.escape(x) for x in padrao[i + 1:fim].split(",")) + ")"
            i = fim
        else:
            saida += re.escape(c)
        i += 1
    return re.compile(saida + r"\Z")


def paths_da_rule(texto):
    """Lê o campo `paths` do frontmatter (lista YAML ou texto separado por vírgula). None = sem paths."""
    m = re.match(r"---\n(.*?)\n---\n", texto, re.S)
    if not m:
        return None
    linhas, achou, padroes = m.group(1).splitlines(), False, []
    for ln in linhas:
        if re.match(r"paths:\s*$", ln):
            achou = True; continue
        m2 = re.match(r"paths:\s*(.+)$", ln)
        if m2:
            return [p.strip().strip("\"'") for p in m2.group(1).strip("[]").split(",") if p.strip()]
        if achou:
            m3 = re.match(r"\s*-\s*(.+)$", ln)
            if m3:
                padroes.append(m3.group(1).strip().strip("\"'")); continue
            break
    return padroes if achou else None


def hook_injeta(raiz):
    cfg = raiz / ".claude" / "settings.json"
    prime = raiz / ".memory" / "PRIME.md"
    if cfg.exists() and prime.exists() and "SessionStart" in cfg.read_text(encoding="utf-8"):
        return prime
    return None


def linha(rot, arq, raiz):
    t = arq.read_text(encoding="utf-8")
    return f"  {str(arq.relative_to(raiz)):34} {len(t.splitlines()):4} linhas  ≈{tokens(t):5} tokens   {rot}"


def main():
    if len(sys.argv) < 2:
        print(__doc__.strip()); return 2
    raiz = Path(sys.argv[1]).resolve()
    tocando = sys.argv[sys.argv.index("--tocando") + 1] if "--tocando" in sys.argv else None
    sempre, sob_demanda = [], []
    for nome in ("CLAUDE.md", "CLAUDE.local.md", ".claude/CLAUDE.md"):
        if (raiz / nome).exists():
            sempre.append((raiz / nome, "raiz"))
    for sub in sorted(raiz.rglob("CLAUDE.md")):
        if sub.parent != raiz and ".claude" not in sub.parts:
            sob_demanda.append((sub, f"ao mexer em {sub.parent.relative_to(raiz)}/"))
    for r in sorted((raiz / ".claude" / "rules").rglob("*.md")) if (raiz / ".claude" / "rules").exists() else []:
        p = paths_da_rule(r.read_text(encoding="utf-8"))
        if p is None:
            sempre.append((r, "rule sem paths"))
        else:
            sob_demanda.append((r, "paths: " + ", ".join(p)))
    h = hook_injeta(raiz)
    if h:
        sempre.append((h, "hook SessionStart"))

    print(f"Projeto: {raiz.name}")
    print("SEMPRE (entra em toda sessão, antes do 1º pedido):")
    for arq, rot in sempre:
        print(linha(rot, arq, raiz))
    total = sum(tokens(a.read_text(encoding="utf-8")) for a, _ in sempre)
    print(f"  total sempre: ≈{total} tokens")
    print("SOB DEMANDA (só quando o Claude mexe no lugar certo):")
    for arq, rot in sob_demanda:
        print(linha(rot, arq, raiz))
    if not sob_demanda:
        print("  (nada: tudo está no que entra sempre)")
    if tocando:
        print(f"MEXENDO EM {tocando}, entra também:")
        extra = []
        for arq, rot in sob_demanda:
            if rot.startswith("paths: "):
                if any(glob_para_regex(p).match(tocando) for p in rot[7:].split(", ")):
                    extra.append(arq)
            elif tocando.startswith(str(arq.parent.relative_to(raiz)) + "/"):
                extra.append(arq)
        for arq in extra:
            print(f"  {arq.relative_to(raiz)}")
        if not extra:
            print("  (nada a mais)")
    print("Tokens ≈ caracteres ÷ 4 (estimativa). O número exato: /context dentro da sessão.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
