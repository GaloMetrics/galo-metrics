# Galo Metrics: regras para gastar poucos tokens

- Nunca abrir inteiros data/galo.json (5 MB), data/esc.json (4 MB) nem jogos_raw.json: consultar só com Python (python3 -c / script), imprimindo o mínimo.
- app.js e app.css são grandes: usar grep -n e ler só o trecho (sed -n 'X,Yp' | cut -c1-300). Editar com substituições pontuais em Python, nunca reescrever o arquivo.
- automacao/historico.json: ler só os registros dos últimos 14 dias (filtrar com Python).
- automacao/FORMATOS.md: ler o índice (grep -n '^## ') e só a seção do formato escolhido. REGRAS.md pode ser lido inteiro.
- Páginas estáticas (jogador/, jogo/, adversario/ etc.) são geradas: não abrir nem listar as pastas inteiras.
- Conferir resultado visual com 1 a 3 imagens reduzidas, não com dezenas.
- Saída de comandos curta: head, tail, wc, cut; nada de imprimir JSON grande.
- Respostas ao dono: curtas, em português, sem travessões.
