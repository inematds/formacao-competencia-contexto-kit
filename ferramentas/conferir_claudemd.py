#!/usr/bin/env python3
"""conferir_claudemd.py — aponta o que provavelmente não deveria estar num CLAUDE.md.

    python3 ferramentas/conferir_claudemd.py loja/CLAUDE.md

A regra do curso é uma só: cada linha passa no teste "sem ela o Claude erraria?" e o arquivo
fica abaixo de 200 linhas (a meta que a documentação do Claude Code dá por arquivo, conferida em 07/12/2026).
Este script não decide por você: ele marca os suspeitos de sempre. Quem julga a linha é você.
Sai com código 1 se o arquivo passa de 200 linhas ou parece ter segredo.
"""
import re
import sys
from pathlib import Path

SUSPEITOS = [
    ("segredo", re.compile(r"(CHAVE|TOKEN|SENHA|SECRET|API_KEY)\s*=|\bsk_[a-z]", re.I),
     "segredo ou valor de chave: tire daqui e bloqueie a leitura do .env (aula 3)"),
    ("árvore", re.compile(r"[├└]──"),
     "árvore de pastas: o Claude descobre sozinho e ela fica velha"),
    ("sumário", re.compile(r"^#+\s*Sumário", re.I),
     "sumário é para gente, não para o agente"),
    ("começar", re.compile(r"^#+.*(Como começar|Getting started|Pré-requisitos)", re.I),
     "instalação e primeiros passos: o modelo já sabe"),
    ("genérica", re.compile(r"código limpo|nomes claros|PEP 8|^- Use Python|Pense antes|Seja cuidadoso|Teste o que", re.I),
     "regra genérica: o Claude já faz sem você pedir"),
    ("pontual", re.compile(r"\b\d{1,2}/\d{1,2}\b|Natal de 20\d\d|Dona |Bar do"),
     "regra de um caso só: vira assombração nas próximas sessões"),
    ("velha", re.compile(r"descontinuad|deprecated|não usar mais", re.I),
     "instrução sobre algo velho: citar faz o Claude usar"),
]


def main():
    if len(sys.argv) < 2:
        print(__doc__.strip()); return 2
    arq = Path(sys.argv[1])
    linhas = arq.read_text(encoding="utf-8").splitlines()
    erro = len(linhas) > 200
    print(f"{arq}: {len(linhas)} linhas (meta: abaixo de 200) {'ACIMA' if erro else 'ok'}")
    achados, dentro_codigo, inicio_codigo = [], False, 0
    for n, ln in enumerate(linhas, 1):
        if ln.startswith("```"):
            if dentro_codigo and n - inicio_codigo > 8:
                achados.append([inicio_codigo, inicio_codigo, "exemplo longo", f"{n - inicio_codigo - 1} linhas de código",
                                "troque por um ponteiro para o arquivo"])
            dentro_codigo, inicio_codigo = not dentro_codigo, n
            continue
        for rot, rx, dica in SUSPEITOS:
            if rx.search(ln):
                anterior = achados[-1] if achados else None
                if anterior and anterior[2] == rot == "árvore" and anterior[1] == n - 1:
                    anterior[1] = n  # árvore de pastas: um aviso só para o bloco inteiro
                else:
                    achados.append([n, n, rot, ln.strip()[:60], dica])
                erro = erro or rot == "segredo"
                break
    for ini, fim, rot, trecho, dica in sorted(achados):
        onde = f"linha {ini}" if ini == fim else f"linhas {ini}-{fim}"
        print(f"  {onde}: [{rot}] {trecho}  → {dica}")
    avisos = len(achados)
    print(f"{avisos} suspeitos. {'Corrija antes de seguir.' if erro else 'Passe o teste da linha no que sobrou.'}")
    return 1 if erro else 0


if __name__ == "__main__":
    sys.exit(main())
