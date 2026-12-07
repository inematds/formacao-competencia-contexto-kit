# Quatro jeitos de delegar a um subagente

Cole dentro do Claude Code, aberto na pasta `loja/`. O subagente trabalha numa janela de contexto própria e devolve só o resumo.

## 1. Revisão com olhos frescos
Use o subagente revisor para revisar app/frete.py. Foco nos casos-limite do frete grátis.

## 2. Explorar antes de agir
Antes de mexer em qualquer coisa, use subagentes Explore para descobrir como o frete é calculado e quem chama app/frete.py.
Devolva: os arquivos, as funções e o lugar exato onde uma mudança no frete grátis entraria. Não edite nada.

## 3. Verificação em paralelo
Em paralelo, um subagente por arquivo de teste (tests/test_frete.py e tests/test_pedidos.py): diga que cenários estão cobertos e que cenários importantes faltam.
Use só subagentes: não leia esses arquivos nesta janela.

## 4. Simplificar sem mudar o comportamento
Use o subagente simplificador em app/pedidos.py.
Depois, liste um por um os testes que rodaram e o resultado de cada um.
