# Galo Metrics

## Arquivos grandes
- data/galo.json, data/esc.json e jogos_raw.json: nunca abrir inteiros; consultar com Python, imprimindo o mínimo.
- app.js e app.css: grep -n e só o trecho (sed -n 'X,Yp' | cut -c1-300). Editar com substituição pontual em Python, nunca reescrever.
- automacao/historico.json: só os últimos 14 dias.
- automacao/FORMATOS.md: índice (grep -n '^## ') e só a seção usada. REGRAS.md pode ser lido inteiro.
- Páginas geradas (jogador/, jogo/, adversario/ etc.): não abrir nem listar as pastas inteiras.
- Conferir visual com 1 a 3 imagens reduzidas.

## Economia
- Responder ao dono em português, curto e direto, sem travessões; detalhar só se ele pedir ou a tarefa exigir.
- Não repetir o que ele disse; resumir o que foi feito em no máximo uma linha, salvo quando a rotina pedir resumo.
- Buscar só o trecho necessário; não reler arquivo que não mudou.
- Saída de comandos: só erros e resultado final (head, tail, wc, cut); nunca JSON grande.
- Subagente com modelo menor só para buscas e logs grandes, trazendo só o resumo; tarefa pequena, fazer direto.
- Fazer chamadas independentes juntas.
- Tarefa simples: executar direto. Complexa: plano curto antes.
- Ao compactar, preservar só: tarefa atual, decisões, arquivos alterados e próximo passo.
