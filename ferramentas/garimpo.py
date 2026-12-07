#!/usr/bin/env python3
"""garimpo.py — acha um trecho útil em conversas antigas do Claude Code, em TODOS os projetos, sem retomar a sessão.

    python3 ferramentas/garimpo.py projetos                    # lista os projetos e quantas sessões cada um tem
    python3 ferramentas/garimpo.py buscar "frete grátis"        # busca o termo em todas as sessões de todos os projetos
    python3 ferramentas/garimpo.py mostrar 3f2a --termo grátis  # mostra só as falas da sessão 3f2a… em volta do termo

Por padrão lê ~/.claude/projects (onde o Claude Code guarda cada sessão como um arquivo .jsonl).
--raiz <pasta> lê outra pasta: o kit traz conversas-exemplo/projects para treinar sem tocar nas suas.
Só lê, nunca grava. Mostra só texto de você e do Claude: resultados de ferramenta (arquivos lidos,
saídas de comando) ficam de fora, porque são o que mais pesa e o que menos serve numa sessão nova.
O formato do .jsonl é interno do Claude Code e muda entre versões: o script ignora a linha que não entende.
"""
import json
import os
import sys
from pathlib import Path


def raiz_padrao():
    base = os.environ.get("CLAUDE_CONFIG_DIR") or str(Path.home() / ".claude")
    return Path(base) / "projects"


def opcao(nome, padrao=None):
    return sys.argv[sys.argv.index(nome) + 1] if nome in sys.argv else padrao


def falas(arq):
    """(data, quem, texto, é_ferramenta) de cada linha que o script entende."""
    for ln in arq.open(encoding="utf-8", errors="replace"):
        try:
            d = json.loads(ln)
            msg = d.get("message") or {}
            quem = msg.get("role") or d.get("type")
            conteudo = msg.get("content")
        except (ValueError, AttributeError):
            continue
        if quem not in ("user", "assistant"):
            continue
        data = (d.get("timestamp") or "")[:16].replace("T", " ")
        if isinstance(conteudo, str):
            yield data, quem, conteudo, False, d.get("cwd")
        elif isinstance(conteudo, list):
            textos = [b.get("text", "") for b in conteudo if isinstance(b, dict) and b.get("type") == "text"]
            ferramenta = any(isinstance(b, dict) and b.get("type") in ("tool_result", "tool_use") for b in conteudo)
            yield data, quem, " ".join(t for t in textos if t), ferramenta and not any(textos), d.get("cwd")


def ultima_data(arq):
    """Data da última fala: lê só o fim do arquivo (sessões longas passam de 10 MB)."""
    with arq.open("rb") as f:
        f.seek(max(0, arq.stat().st_size - 65536))
        for ln in reversed(f.read().decode("utf-8", "replace").splitlines()):
            try:
                ts = json.loads(ln).get("timestamp")
            except (ValueError, AttributeError):
                continue
            if ts:
                return ts[:10]
    return "?"


def sessoes(raiz):
    return sorted(raiz.glob("*/*.jsonl"))


def nome_projeto(arq):
    for _, _, _, _, cwd in falas(arq):
        if cwd:
            return cwd
    return arq.parent.name


def trecho(texto, termo, largura=70):
    i = texto.lower().find(termo.lower())
    ini = max(0, i - largura // 2)
    return ("…" if ini else "") + texto[ini:ini + largura].replace("\n", " ") + ("…" if ini + largura < len(texto) else "")


def cmd_projetos(raiz):
    por_projeto = {}
    for s in sessoes(raiz):
        por_projeto.setdefault(s.parent, []).append(s)
    for pasta, lista in sorted(por_projeto.items()):
        ultima = max(ultima_data(s) for s in lista)
        kb = sum(s.stat().st_size for s in lista) / 1024
        print(f"{nome_projeto(lista[0]):24} {len(lista)} sessão(ões)  última: {ultima}  {kb:.1f} KB")


def cmd_buscar(raiz, termo):
    achou, com = 0, set()
    for s in sessoes(raiz):
        for data, quem, texto, _, _ in falas(s):
            if termo.lower() in texto.lower():
                achou += 1
                com.add(s)
                rot = "você " if quem == "user" else "Claude"
                print(f"{nome_projeto(s):20} {s.stem[:8]}  {data}  {rot}: {trecho(texto, termo)}")
    print(f"{achou} trecho(s) com \"{termo}\" em {len(com)} de {len(sessoes(raiz))} sessões.")


def cmd_mostrar(raiz, prefixo, termo):
    alvo = [s for s in sessoes(raiz) if s.stem.startswith(prefixo)]
    if len(alvo) != 1:
        print(f"achei {len(alvo)} sessões que começam com {prefixo}: use mais letras do id"); return 1
    todas = list(falas(alvo[0]))
    texto = [f for f in todas if not f[3] and f[2]]
    omitidas = len(todas) - len(texto)
    if termo:
        idx = [i for i, f in enumerate(texto) if termo.lower() in f[2].lower()]
        manter = sorted({j for i in idx for j in (i - 1, i, i + 1) if 0 <= j < len(texto)})
        texto = [texto[j] for j in manter]
    print(f"sessão {alvo[0].stem[:8]} · {nome_projeto(alvo[0])}")
    for data, quem, t, _, _ in texto:
        print(f"  {data}  {'você ' if quem == 'user' else 'Claude'}: {t}")
    print(f"{len(texto)} fala(s) mostradas · {omitidas} linha(s) de ferramenta omitidas.")
    return 0


def main():
    raiz = Path(os.path.expanduser(opcao("--raiz", str(raiz_padrao()))))
    if len(sys.argv) < 2 or sys.argv[1] not in ("projetos", "buscar", "mostrar"):
        print(__doc__.strip()); return 2
    if not raiz.exists():
        print(f"não achei {raiz}"); return 1
    if sys.argv[1] == "projetos":
        cmd_projetos(raiz)
    elif sys.argv[1] == "buscar":
        cmd_buscar(raiz, sys.argv[2])
    else:
        return cmd_mostrar(raiz, sys.argv[2], opcao("--termo"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
