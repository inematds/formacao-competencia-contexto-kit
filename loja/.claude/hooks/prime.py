#!/usr/bin/env python3
"""Hook de memória mínima: injeta .memory/PRIME.md no começo da sessão e protege o resumo na compactação.

Ligado em .claude/settings.json nos eventos SessionStart e PreCompact. Lê do stdin o JSON que o
Claude Code manda (campo hook_event_name) e responde:
  SessionStart → JSON com hookSpecificOutput.additionalContext = o PRIME (entra no contexto do Claude)
  PreCompact   → texto simples: vira instrução para o resumo da compactação
Teste sem abrir o Claude: echo '{"hook_event_name":"SessionStart","source":"startup"}' | python3 .claude/hooks/prime.py
"""
import json
import os
import sys
from pathlib import Path

# Primeiro ao lado do próprio hook (<projeto>/.claude/hooks/prime.py); depois a pasta onde a sessão abriu.
candidatos = [Path(__file__).resolve().parents[2], Path(os.environ.get("CLAUDE_PROJECT_DIR") or ".")]
prime = next((c / ".memory" / "PRIME.md" for c in candidatos if (c / ".memory" / "PRIME.md").exists()),
             candidatos[0] / ".memory" / "PRIME.md")
try:
    evento = json.load(sys.stdin).get("hook_event_name", "")
except ValueError:
    evento = ""
if not prime.exists():
    sys.exit(0)  # sem memória, o hook não atrapalha a sessão
texto = prime.read_text(encoding="utf-8").strip()
if evento == "SessionStart":
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": texto}}, ensure_ascii=False))
elif evento == "PreCompact":
    print("Ao resumir esta conversa, mantenha as decisões e o próximo passo. Memória do projeto:\n" + texto)
