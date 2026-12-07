#!/usr/bin/env python3
"""inventario.py — o esqueleto do inventário de um projeto: pastas, funções, instruções e testes.

    python3 ferramentas/inventario.py loja > loja/INVENTARIO.md

É a parte que um script faz sem errar (contar e listar). A parte que pede leitura (o que cada pasta faz,
código morto, riscos) você pede aos subagentes com o cartão "Inventário" de prompts/cartoes.md,
partindo deste esqueleto. O inventário não vai para o CLAUDE.md: é uma cola que você cita com @ quando precisa.
Só lê. Ignora .git, __pycache__ e a pasta .claude (que aparece na seção de instruções).
"""
import re
import sys
from pathlib import Path

PULA = {".git", "__pycache__", ".claude", ".memory"}


def main():
    if len(sys.argv) < 2:
        print(__doc__.strip()); return 2
    raiz = Path(sys.argv[1]).resolve()
    arquivos = [p for p in sorted(raiz.rglob("*")) if p.is_file() and not PULA & set(p.relative_to(raiz).parts)
                and not p.name.startswith(".") and p.name != "INVENTARIO.md"]
    print(f"# Inventário · {raiz.name}\n")
    print("## Pastas\n")
    pastas = {}
    for p in arquivos:
        pastas.setdefault(str(p.parent.relative_to(raiz)), []).append(p)
    for pasta, lista in pastas.items():
        linhas = sum(len(p.read_text(encoding="utf-8", errors="replace").splitlines()) for p in lista)
        print(f"- `{pasta}/` · {len(lista)} arquivo(s) · {linhas} linhas")
    print("\n## Funções por arquivo\n")
    for p in arquivos:
        if p.suffix == ".py" and not p.name.startswith("test_"):
            defs = re.findall(r"^def (\w+)", p.read_text(encoding="utf-8"), re.M)
            if defs:
                print(f"- `{p.relative_to(raiz)}`: " + ", ".join(f"`{d}`" for d in defs))
    print("\n## Instruções para o agente\n")
    for p in sorted(raiz.rglob("CLAUDE.md")) + sorted((raiz / ".claude" / "rules").glob("*.md")):
        print(f"- `{p.relative_to(raiz)}` · {len(p.read_text(encoding='utf-8').splitlines())} linhas")
    print("\n## Testes\n")
    total = 0
    for p in arquivos:
        if p.name.startswith("test_"):
            n = len(re.findall(r"^\s+def test_", p.read_text(encoding="utf-8"), re.M))
            total += n
            print(f"- `{p.relative_to(raiz)}` · {n} teste(s)")
    print(f"- total: {total} teste(s)")
    print("\n## Para preencher com os subagentes\n")
    print("- O que cada pasta faz, em uma frase.")
    print("- Código morto ou duplicado.")
    print("- Bugs conhecidos e testes que falham.")
    print("- Lista curta: os arquivos que você mais vai editar.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
