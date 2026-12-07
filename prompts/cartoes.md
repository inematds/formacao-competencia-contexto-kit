# Cartões de prompt para projeto grande

Regra de todos: diga ONDE olhar antes de dizer O QUE fazer. Troque o que está entre [colchetes].

## Inventário (uma vez, ao chegar num projeto)
Rodei `python3 ~/formacao-competencia-contexto-kit/ferramentas/inventario.py . > INVENTARIO.md`. Use um subagente Explore por pasta de primeiro nível para completar o INVENTARIO.md:
o que cada pasta faz em uma frase, código morto, bugs conhecidos, testes que falham e uma lista curta dos arquivos que eu mais vou editar.
Curto e em português simples. Não mude nenhum outro arquivo.

## 1. Reconhecer
Antes de mudar qualquer coisa, leia [arquivo] e me explique em 5 linhas como [assunto] funciona hoje.

## 2. Varredura paralela
Use três subagentes, um para cada área ([área 1], [área 2], [área 3]), e me diga como elas se ligam. Só o resumo volta para cá.

## 3. Correção cirúrgica
Em [arquivo], a função [função] faz [o que faz de errado]. A regra certa é [regra]. Corrija só essa função e rode [comando de teste].

## 4. Planta (modo plano)
Quero [recurso novo]. Analise [pasta 1] e [pasta 2] e proponha um plano de implementação. Não edite nada até eu aprovar.

## 5. Efeito cascata
Acabei de mudar [o quê] em [arquivo]. O que mais no projeto precisa mudar para acompanhar? Liste arquivo e linha.

## 6. Guarda
Revise o meu último commit (ou, se você não faz commit, as mudanças ainda não salvas no git, que o `git diff` mostra) e confira se ele respeita as regras do CLAUDE.md e das rules que valem para os arquivos que mudaram.
