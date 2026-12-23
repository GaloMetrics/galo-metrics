# Pendências (16/12/2026)

1. (23/12: Pontenovense, Tupi-Manchester e Granberyense continuam cortados, sem escudo melhor no map11; SAAD refeito) Escudos cortados: a remoção automática de fundo branco apagou partes brancas encostadas na borda de alguns escudos baixados do ogol/escudosfc (ex.: Pontenovense, lado direito sumiu). Revisar todos os escudos adicionados em 16/12 (commits 212a6791, d7c2e3b1) e refazer os cortados sem remover o fundo ou com recorte manual.
2. Fotos de jogadores: atalhos de busca (Commons, Google Imagens, ogol, site do Galo) na lista "O que falta" da área do dono; o dono escolhe e sobe pela página do jogador.

3. Camisas: PÁGINA FORA DO AR desde 17/12/2026 a pedido do dono, até o Football Kit Archive autorizar (e-mail enviado em 17/12) ou surgir outra fonte. O código (vCamisas, CSS .cam-*) continua no app.js; para voltar, recolocar a rota #camisas, o link no menu "Mais história" e o arquivo data/camisas.json (cópia fora do repositório, em /home/claude/guardado/camisas.json, e no histórico do git, commit e4afefa3). 32 camisas antigas (1908 a 1986) ficaram sem ficha porque o Football Kit Archive bloqueou por excesso de pedidos (HTTP 429). Estão em data/camisas.json com "pend":1 e ficam escondidas até serem preenchidas.

## Fontes de escudos
- oGol, escudosfc.com.br, blog Um Grande Escudeiro.
- map11.net (indicado pelo dono em 23/12/2026): mapa com mais de 18 mil clubes, inclusive amadores e extintos; bom para achar escudo de clube pequeno ou antigo. Não declara licença dos logos: usar como referência para achar o escudo e conferir, sem copiar em massa.
