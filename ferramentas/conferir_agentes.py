#!/usr/bin/env python3
"""conferir_agentes.py — confere os subagentes de um projeto (.claude/agents/*.md) antes de você usá-los.

    python3 ferramentas/conferir_agentes.py loja

Cobra o que a documentação do Claude Code pede no frontmatter (conferida em 07/12/2026):
`name` e `description` obrigatórios; `tools` opcional (sem ele, o subagente herda todas as ferramentas);
`model` opcional (sonnet, opus, haiku, fable, inherit ou um id completo de modelo).
Diz também se o subagente pode editar arquivos: revisor que edita deixa de ser revisor.
"""
import re
import sys
from pathlib import Path

FERRAMENTAS = {"Read", "Write", "Edit", "Bash", "Grep", "Glob", "WebFetch", "WebSearch", "Agent", "NotebookEdit", "Skill"}
MODELOS = {"sonnet", "opus", "haiku", "fable", "inherit"}
EDITAM = {"Write", "Edit", "NotebookEdit"}


def frontmatter(texto):
    m = re.match(r"---\n(.*?)\n---\n(.*)", texto, re.S)
    if not m:
        return None, texto
    campos = {}
    for ln in m.group(1).splitlines():
        if ":" in ln:
            k, v = ln.split(":", 1)
            campos[k.strip()] = v.strip()
    return campos, m.group(2).strip()


def main():
    if len(sys.argv) < 2:
        print(__doc__.strip()); return 2
    pasta = Path(sys.argv[1]) / ".claude" / "agents"
    arquivos = sorted(pasta.glob("*.md"))
    if not arquivos:
        print(f"nenhum subagente em {pasta}"); return 1
    erros = 0
    for arq in arquivos:
        campos, corpo = frontmatter(arq.read_text(encoding="utf-8"))
        problemas = []
        if campos is None:
            problemas.append("sem frontmatter entre ---")
            campos = {}
        for obrig in ("name", "description"):
            if not campos.get(obrig):
                problemas.append(f"falta {obrig}")
        if ":" in campos.get("name", ""):
            problemas.append("name não pode ter ':'")
        tools = [t.strip() for t in campos.get("tools", "").split(",") if t.strip()]
        for t in tools:
            if t.split("(")[0] not in FERRAMENTAS and not t.startswith("mcp__"):
                problemas.append(f"ferramenta desconhecida: {t}")
        modelo = campos.get("model", "inherit")
        if modelo not in MODELOS and not modelo.startswith("claude-"):
            problemas.append(f"model desconhecido: {modelo}")
        if not corpo:
            problemas.append("sem instruções depois do frontmatter")
        edita = "sim" if (not tools or EDITAM & set(tools)) else "não"
        print(f"{arq.name}: name={campos.get('name', '?')} · tools={', '.join(tools) or 'todas (herda)'} · model={modelo} · edita arquivos: {edita}")
        for p in problemas:
            print(f"  ERRO: {p}")
        erros += len(problemas)
    print(f"{len(arquivos)} subagente(s), {erros} erro(s).")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
