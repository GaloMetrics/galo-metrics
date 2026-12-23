/* Episódio 4 · Galo 2 x 1 Brasil de Pelé, 1969 (tempos já na voz do ElevenLabs) */
const GALO={camisa:'#fbf6ea',listras:'#1b1714',gola:'#1b1714',calcao:'#1b1714',meia:'#1b1714',manga:'#fbf6ea',topete:false};
const SEL={camisa:'#f1c40f',gola:'#1e7f3a',calcao:'#fbf6ea',meia:'#fbf6ea',manga:'#f1c40f',topete:false};
const CINZA={camisa:'#bdb6a8',gola:'#6a645b',calcao:'#6a645b',meia:'#bdb6a8',topete:false};
const naCabeca=(p,h)=>p.dom.cab.insertAdjacentHTML('beforeend',h);
const mostra=(el,on)=>{el.style.display=on?'':'none';};
const some=(p,on)=>{p.visivel=on;mostra(p.el,on);};
const salto=(t,v,a)=>Math.abs(Math.sin(t*v))*a;
const taca=(id,x,y,s)=>`<g id="${id}" transform="translate(${x},${y}) scale(${s})"><path class="ol" fill="#f1c40f" d="M-70 -140 H70 C70 -50 48 -6 14 0 V34 H-14 V0 C-48 -6 -70 -50 -70 -140Z"/><path d="M-50 -126 C-50 -70 -40 -36 -24 -22" stroke="#fff3b8" stroke-width="10" fill="none" stroke-linecap="round"/><path class="ol" fill="#8f6339" d="M-44 34 H44 V70 H-44Z"/></g>`;
/* Jules Rimet: a deusa alada sobre a base */
const rimet=(id,x,y,s)=>`<g id="${id}" transform="translate(${x},${y}) scale(${s})"><path class="ol" fill="#1e7f3a" d="M-52 40 H52 L44 96 H-44Z"/><path class="ol" fill="#e5b52f" d="M-30 40 Q-34 0 -12 -30 L12 -30 Q34 0 30 40Z"/><path class="ol" fill="#f1c40f" d="M-14 -30 Q-80 -60 -96 -150 Q-40 -120 -8 -76 Z M14 -30 Q80 -60 96 -150 Q40 -120 8 -76Z"/><path class="ol" fill="#f1c40f" d="M-40 -150 Q0 -120 40 -150 Q30 -70 0 -60 Q-30 -70 -40 -150Z"/><circle class="ol" cx="0" cy="-40" r="16" fill="#f1c40f"/><path d="M-22 -140 Q-10 -110 -6 -84" stroke="#fff3b8" stroke-width="8" fill="none" stroke-linecap="round"/></g>`;
const estrelas=(n,y)=>Array.from({length:n},(_,i)=>`<path class="ol" fill="#f1c40f" transform="translate(${540+(i-(n-1)/2)*120},${y}) scale(1.4)" d="M0 -26 L7 -8 L26 -8 L11 4 L17 23 L0 12 L-17 23 L-11 4 L-26 -8 L-7 -8Z"/>`).join('');
const cacto=(x,y,s)=>`<g transform="translate(${x},${y}) scale(${s})"><path class="ol" fill="#5e8f4a" d="M-22 0 V-200 Q-22 -230 0 -230 Q22 -230 22 -200 V0Z M22 -110 H52 V-160 Q52 -180 66 -180 Q80 -180 80 -160 V-90 Q80 -80 70 -80 H22Z M-22 -80 H-60 Q-70 -80 -70 -90 V-140 Q-70 -160 -56 -160 Q-42 -160 -42 -140 V-108 H-22Z"/></g>`;
const confete=(n,cores)=>Array.from({length:n},(_,i)=>`<rect class="pap" width="18" height="30" fill="${cores[i%cores.length]}" stroke="#1b1714" stroke-width="2" data-x="${R()*1080}" data-v="${.6+R()}" data-f="${R()*6}"/>`).join('');
const chove=(g,t,vel)=>g.querySelectorAll('.pap').forEach(p=>{const v=+p.dataset.v,f=+p.dataset.f; p.setAttribute('transform',`translate(${+p.dataset.x+Math.sin(t*2+f)*40},${((t*vel*v+f*300)%2300)-300}) rotate(${t*220*v+f*50})`);});
const pulaTorcida=(g,t)=>g.querySelectorAll('.tor').forEach(n=>{const f=+n.dataset.f; n.setAttribute('transform',`translate(0,${-Math.max(0,Math.sin(t*9+f*6))*16})`);});

/* 1 · Gancho: o craque de amarelo com a taça, e o Galo entra no quadro */
cena({nome:'Gancho',ini:0,fim:4.0,trans:'whip',humor:'quente',
 montar(g){
  camada(g,.15,`<rect x="-400" y="-400" width="1880" height="2700" fill="#f6cf8c"/><rect x="-400" y="300" width="1880" height="600" fill="#f9dfaa"/>`);
  this.arq=camada(g,.45,`<g>${arquibancada(560,6,['#f1c40f','#1e7f3a','#fbf6ea','#f1c40f'],.9)}</g>`);
  camada(g,.7,gramado(1060,'#5aa84b','#53a044'));
  const mid=camada(g,1);
  this.pe=personagem({id:'h1',x:640,y:1290,s:1.25,...SEL,pele:PELE[3],cabelo:'#1b1714',numero:'10',expr:'feliz'});
  this.ga=personagem({id:'h2',x:-300,y:1330,s:1.2,...GALO,pele:PELE[1],numero:'9',expr:'determinado'});
  mid.appendChild(this.pe.el); mid.appendChild(this.ga.el);
  this.taca=camada(g,1.02,taca('tc1',0,0,1));
 },
 camera:[[0,640,1000,1.55,-2],[2.3,600,1060,1.15,0],[4.0,540,1080,1.05,0]],
 tick(l,t){
  const p=this.pe, vira=2.48, k=easeOut((l-vira+.3)/.5);
  p.bracoD=l<vira?-150:-60; p.bracoE=l<vira?150:40; p.alvo=l<vira?'gargalhada':'surpresa'; p.olharAlvo=l<vira?[0,-.6]:[-1,0];
  const tx=lerp(660,880,clamp((l-vira)/.4,0,1)), ty=lerp(860,1500,ease((l-vira)/.6));
  $('tc1').setAttribute('transform',`translate(${l<vira?640:tx},${l<vira?860+Math.sin(t*4)*10:ty}) rotate(${l<vira?Math.sin(t*3)*6:(l-vira)*300}) scale(1.05)`);
  this.ga.x=lerp(-300,330,k); this.ga.alvo=l<vira+.4?'determinado':'gargalhada'; this.ga.bracoD=l>vira+.4?-130:0; this.ga.bracoE=l>vira+.4?130:0; this.ga.pulo=l>vira+.4?salto(t,6,30):0;
  pulaTorcida(this.arq,t);
 }});

/* 2 · Agosto de 1969: Saldanha e a campanha perfeita das Eliminatórias */
cena({nome:'Eliminatórias',ini:4.0,fim:15.8,trans:'subida',
 montar(g){
  camada(g,.15,`<rect x="-400" y="-400" width="1880" height="2700" fill="#efe3c7"/>`);
  this.arq=camada(g,.5,`<g>${arquibancada(400,9,['#f1c40f','#1e7f3a','#fbf6ea','#f1c40f','#e8dfcb'],1)}</g>`+bandeira(120,520,.9,'#1e7f3a')+bandeira(880,560,.9,'#f1c40f'));
  camada(g,.75,gramado(1080,'#5aa84b','#53a044'));
  const mid=camada(g,1);
  this.j=[personagem({id:'e1',x:300,y:1300,s:.9,...SEL,pele:PELE[1],numero:'8',expr:'feliz'}),
          personagem({id:'e2',x:780,y:1300,s:.9,...SEL,pele:PELE[2],numero:'7',expr:'feliz'})];
  this.sal=personagem({id:'sal',x:540,y:1380,s:1.15,camisa:'#5d4632',gola:'#efe3c7',manga:'#5d4632',calcao:'#3b3026',meia:'#3b3026',pele:PELE[0],cabelo:'#9a948a',topete:false,expr:'determinado',bigode:false});
  naCabeca(this.sal,`<path class="ol" fill="#c9372c" d="M-10 40 L10 40 L16 120 L0 140 L-16 120Z" transform="translate(0,0)"/>`);
  this.j.forEach(p=>mid.appendChild(p.el)); mid.appendChild(this.sal.el);
  this.conf=camada(g,1.3,confete(26,['#f1c40f','#1e7f3a','#fbf6ea']));
 },
 camera:[[0,540,900,1.25,0],[3.0,540,1150,1.25,0],[5.6,540,1080,1.0,0],[11.8,540,1060,1.04,0]],
 tick(l,t){
  const s=this.sal, entra=easeOut((t-7.0)/.7); s.x=lerp(1400,540,entra); s.alvo=t<9.4?'determinado':'gargalhada';
  s.bracoD=t>8.5?-100+Math.sin(t*10)*20:0; s.olharAlvo=[0,-.2];
  this.j.forEach((p,i)=>{p.pulo=t>10.7?salto(t,5.5,40+i*10):0; p.bracoD=t>10.7?-130:0; p.bracoE=t>10.7?130:0; p.alvo=t>10.7?'gargalhada':'feliz';});
  pulaTorcida(this.arq,t); this.arq.querySelectorAll('.band').forEach((b,i)=>b.setAttribute('transform',`rotate(${Math.sin(t*5+i)*9})`));
  chove(this.conf,t,t>12.7?260:0);
 }});

/* 3 · Pelé, Tostão, Gérson, Jairzinho: ninguém segurava */
const CRAQ=[[15.84,'10',PELE[3]],[16.44,'9',PELE[1]],[17.12,'8',PELE[0]],[17.72,'7',PELE[2]]];
cena({nome:'Craques',ini:15.8,fim:20.1,trans:'flash',humor:'ouro2',
 montar(g){
  camada(g,.2,`<rect x="-400" y="-400" width="1880" height="2700" fill="#f0c46a"/>`+Array.from({length:14},(_,i)=>`<path d="M540 900 L${540+Math.cos(i/14*6.283)*2000} ${900+Math.sin(i/14*6.283)*2000} L${540+Math.cos((i+.5)/14*6.283)*2000} ${900+Math.sin((i+.5)/14*6.283)*2000}Z" fill="#f9dfaa" opacity=".6"/>`).join(''));
  camada(g,.6,gramado(1180,'#5fb04f','#56a648'));
  const mid=camada(g,1);
  this.c=CRAQ.map(([_,n,pe],i)=>personagem({id:'k'+i,x:180+i*240,y:1280,s:.86,...SEL,pele:pe,cabelo:'#1b1714',numero:n,expr:'determinado'}));
  this.c.forEach(p=>mid.appendChild(p.el));
  this.zg=personagem({id:'kz',x:540,y:1560,s:1.0,...CINZA,cabelo:'#5a3b22',expr:'medo',forma:'quadrada'});
  camada(g,1.15).appendChild(this.zg.el);
  this.bola=camada(g,1.2,BOLA('b3'));
 },
 camera:[[0,180,1150,1.6,0],[.6,420,1150,1.45,0],[1.3,660,1150,1.35,0],[1.95,900,1150,1.3,0],[2.8,540,1200,1.0,0],[4.3,540,1220,1.05,0]],
 tick(l,t){
  this.c.forEach((p,i)=>{const t0=CRAQ[i][0], k=back(clamp((t-t0)/.35,0,1)); some(p,t>=t0-.05); p.s=.86*k; p.alvo=t>18.77?'gargalhada':'determinado';
    p.pulo=t>18.77?salto(t,5,30+i*6):0; p.bracoD=t>18.77?-120:0;});
  const zz=t>18.77; this.zg.y=zz?1600:1560; this.zg.rot=zz?lerp(0,80,clamp((t-18.77)/.3,0,1)):0; this.zg.x=zz?620:540; this.zg.alvo=zz?'vergonha':'medo'; some(this.zg,t>18.3);
  const bx=zz?lerp(540,1100,clamp((t-18.77)/.6,0,1)):lerp(240,540,clamp((t-17.9)/.8,0,1));
  $('b3').setAttribute('transform',`translate(${bx},${1590-salto(t,6,40)}) rotate(${t*500})`); $('b3').style.display=t>17.9?'':'none';
 }});

/* 4 · Mineirão: três dias depois, 71 mil pessoas */
cena({nome:'Mineirão',ini:20.1,fim:27.2,trans:'iris',
 montar(g){
  camada(g,.15,`<rect x="-400" y="-400" width="1880" height="2700" fill="#e8b96f"/><rect x="-400" y="200" width="1880" height="700" fill="#f3cf8e"/>`);
  this.nuv=camada(g,.25,nuvem(60,260,1.2,.9)+nuvem(760,180,1.4,.9));
  camada(g,.45,`<path class="ol" d="M-400 820 Q540 470 1480 820 V1120 H-400Z" fill="#b8ae9c"/>`+[[-30,560],[1110,560]].map(([x,y])=>`<g transform="translate(${x},${y})"><rect class="ol" x="-18" y="0" width="36" height="420" fill="#8c8473"/><rect class="ol" x="-80" y="-80" width="160" height="90" rx="8" fill="#3b362e"/>${[0,1,2].map(i=>`<circle class="ol luz" cx="${-50+i*50}" cy="-35" r="18" fill="#fff6c8"/>`).join('')}</g>`).join(''));
  this.arq=camada(g,.55,`<g>${arquibancada(700,6,['#1b1714','#fbf6ea','#1b1714','#e8dfcb'],.9)}</g>`+bandeira(140,700,.8,'#1b1714')+bandeira(900,720,.8,'#1b1714'));
  camada(g,.6,`<path class="ol" d="M-400 1040 Q540 950 1480 1040 V1120 H-400Z" fill="#9a9180"/>`);
  camada(g,.8,gramado(1110,'#5aa84b','#53a044')+`<path d="M-400 1560 H1480" stroke="#fbf6ea" stroke-width="9"/><ellipse cx="540" cy="1560" rx="300" ry="90" fill="none" stroke="#fbf6ea" stroke-width="9"/>`);
  const mid=camada(g,1);
  this.t=[personagem({id:'m1',x:330,y:1330,s:.92,...GALO,pele:PELE[1],numero:'8',expr:'determinado'}),
          personagem({id:'m3',x:750,y:1330,s:.92,...GALO,pele:PELE[0],cabelo:'#5a3b22',numero:'7',expr:'determinado'}),
          personagem({id:'m2',x:540,y:1400,s:1.08,...GALO,pele:PELE[2],cabelo:'#1b1714',numero:'9',expr:'feliz'})];
  this.t.forEach(p=>mid.appendChild(p.el));
  this.conf=camada(g,1.3,confete(30,['#fbf6ea','#1b1714','#e5b52f']));
 },
 camera:[[0,540,900,1.2,0],[2.6,540,1000,1.05,0],[4.9,540,1300,1.15,0],[7.1,540,1150,1.0,0]],
 tick(l,t){
  this.t.forEach((p,j)=>{const k=ease((t-24.0-j*.12)/2.2); p.y=lerp(2050,[1330,1330,1400][j],k)-(k<1&&k>0?salto(t,8+j,14):0); p.s=lerp(1.45,[.92,.92,1.08][j],k); p.olharAlvo=[0,-.2];});
  this.t[2].bracoD=t>25.6?-120+Math.sin(t*9)*16:0; this.t[2].alvo=t>25.6?'gargalhada':'feliz';
  pulaTorcida(this.arq,t); this.arq.querySelectorAll('.band').forEach((b,i)=>b.setAttribute('transform',`rotate(${Math.sin(t*5+i)*9})`));
  chove(this.conf,t,t>25.1?240:0);
  this.nuv.querySelectorAll('.nuvem').forEach((n,i)=>n.setAttribute('transform',`translate(${+n.dataset.x+t*10},${[260,180][i]}) scale(${[1.2,1.4][i]})`));
  document.querySelectorAll('.luz').forEach((c,i)=>c.setAttribute('opacity',.75+.25*Math.sin(t*13+i*2)));
 }});

/* 5 · O jogo: Amauri Horta, Pelé, Dario. Galo 2 x 1 */
const G1=28.4,G2=29.9,G3=31.4,FESTA=32.2;
cena({nome:'Jogo',ini:27.2,fim:34.2,trans:'zoom',humor:'quente',
 montar(g){
  camada(g,.3,`<rect x="-400" y="-400" width="1880" height="2700" fill="#e9c98f"/>`+arquibancada(360,4,['#1b1714','#fbf6ea','#f1c40f'],.8));
  camada(g,.7,gramado(620,'#5aa84b','#53a044')+gol(540,930,1.7));
  const mid=camada(g,1);
  this.gkB=personagem({id:'gkb',x:540,y:960,s:.82,camisa:'#3b3833',gola:'#f1c40f',calcao:'#fbf6ea',meia:'#3b3833',pele:PELE[1],expr:'determinado',topete:false});
  this.gkG=personagem({id:'gkg',x:540,y:960,s:.82,camisa:'#6a645b',gola:'#1b1714',calcao:'#1b1714',meia:'#1b1714',pele:PELE[0],cabelo:'#5a3b22',expr:'determinado',topete:false,forma:'quadrada'});
  this.ah=personagem({id:'ah',x:300,y:1420,s:1.1,...GALO,pele:PELE[0],cabelo:'#5a3b22',numero:'8',expr:'determinado'});
  this.pe=personagem({id:'pe5',x:780,y:1420,s:1.1,...SEL,pele:PELE[3],cabelo:'#1b1714',numero:'10',expr:'determinado'});
  this.da=personagem({id:'da',x:300,y:1420,s:1.1,...GALO,pele:PELE[2],cabelo:'#1b1714',numero:'9',expr:'determinado'});
  [this.gkB,this.gkG,this.ah,this.pe,this.da].forEach(p=>mid.appendChild(p.el));
  this.bola=camada(g,1,BOLA('b5'));
  this.conf=camada(g,1.3,confete(40,['#fbf6ea','#1b1714','#e5b52f']));
 },
 camera:[[0,320,1260,1.5,0],[1.2,540,1050,1.0,0],[1.5,700,1260,1.45,0],[2.7,540,1050,1.0,0],[3.0,320,1260,1.5,0],[4.2,540,1050,1.0,0],[5.0,540,1100,1.0,0],[7.0,540,1150,1.1,0]],
 tick(l,t){
  const fase=t<G1+.8?0:t<G2+.8?1:t<FESTA?2:3;
  some(this.gkB,fase!==1); some(this.gkG,fase===1); some(this.ah,fase===0||fase===3); some(this.pe,fase===1); some(this.da,fase>=2);
  if(fase===3){this.ah.x=330;this.da.x=750;this.ah.y=this.da.y=1380;} else {this.ah.x=300;this.da.x=300;this.ah.y=this.da.y=1420;}
  const gt=[G1,G2,G3][Math.min(fase,2)], sx=fase===1?780:300;
  let bx,by,bs;
  if(fase===3){bx=540;by=840;bs=.62;}
  else if(t<gt-.55){bx=sx+(fase===1?-110:110);by=1690;bs=1;}
  else{const k=ease((t-(gt-.55))/.55); bx=lerp(sx+(fase===1?-110:110),[600,450,620][fase],k); by=lerp(1690,830,k)-Math.sin(k*Math.PI)*120; bs=lerp(1,.62,k);}
  $('b5').setAttribute('transform',`translate(${bx},${by}) scale(${bs}) rotate(${t*600})`);
  const gk=fase===1?this.gkG:this.gkB, pul=fase<3&&t>gt-.15&&t<gt+.8?(fase===1?-1:1):0;
  gk.x=540+pul*190; gk.rot=pul*62; gk.y=960+(pul?50:0); gk.alvo=pul?'medo':(fase===3?'triste':'determinado');
  const sc=[this.ah,this.pe,this.da][Math.min(fase,2)];
  if(fase<3){ sc.alvo=t>gt?'gargalhada':'determinado'; sc.bracoD=t>gt?-120:0; sc.bracoE=t>gt?120:0; sc.olharAlvo=[0,-.6]; }
  else [this.ah,this.da].forEach((p,i)=>{p.alvo='gargalhada';p.pulo=salto(t,5.5+i,90);p.bracoD=-130;p.bracoE=130;});
  chove(this.conf,t,fase===3?300:0); this.conf.style.display=fase===3?'':'none';
 }});

/* 6 · Depois: nove meses, México, a Jules Rimet */
const LEVANTA=44.4;
cena({nome:'México',ini:34.2,fim:49.9,trans:'iris',humor:'ouro',
 montar(g){
  camada(g,.12,`<rect x="-400" y="-400" width="1880" height="2700" fill="#f2a65a"/><rect x="-400" y="500" width="1880" height="700" fill="#f7c27c"/><circle class="ol" cx="760" cy="560" r="150" fill="#fff1c9"/>`);
  camada(g,.3,`<path class="ol" fill="#c77a52" d="M-400 1000 L-120 760 L120 900 L380 720 L700 920 L980 760 L1480 960 V1200 H-400Z"/>`+cacto(60,1110,1.1)+cacto(1010,1120,.9));
  this.arq=camada(g,.5,`<g>${arquibancada(980,3,['#f1c40f','#1e7f3a','#fbf6ea'],.8)}</g>`);
  camada(g,.75,gramado(1180,'#5fb04f','#56a648'));
  const mid=camada(g,1);
  this.c=[personagem({id:'x1',x:300,y:1360,s:.9,...SEL,pele:PELE[1],cabelo:'#1b1714',numero:'9',expr:'feliz'}),
          personagem({id:'x3',x:780,y:1360,s:.9,...SEL,pele:PELE[2],cabelo:'#1b1714',numero:'7',expr:'feliz'}),
          personagem({id:'x2',x:540,y:1420,s:1.08,...SEL,pele:PELE[3],cabelo:'#1b1714',numero:'10',expr:'feliz'})];
  this.c.forEach(p=>mid.appendChild(p.el));
  this.rim=camada(g,1.02,rimet('rim',0,0,1));
  this.est=camada(g,1.05,`<g id="est6">${estrelas(3,620)}</g>`);
  this.conf=camada(g,1.3,confete(44,['#f1c40f','#1e7f3a','#fbf6ea','#e5b52f']));
 },
 camera:[[0,540,700,1.3,0],[3.2,540,800,1.15,0],[5.0,540,1150,1.05,0],[9.8,540,1150,1.0,0],[10.6,540,1000,1.22,0],[15.7,540,1020,1.1,0]],
 tick(l,t){
  const up=t>LEVANTA, k=ease((t-LEVANTA+.1)/.5), p=this.c[2];
  this.c.forEach((q,i)=>{q.alvo=up?'gargalhada':'feliz'; q.pulo=up&&i<2?salto(t,5+i,60):0; if(i<2){q.bracoD=up?-130:0;q.bracoE=up?130:0;}});
  p.bracoD=up?-160:0; p.bracoE=up?160:0; p.olharAlvo=up?[0,-1]:[0,0];
  const ry=up?lerp(1260,1420-1.08*420,k):1260; $('rim').setAttribute('transform',`translate(${up?540:880},${up?ry:1350}) scale(${up?1.0:.8}) rotate(${up?Math.sin(t*4)*4:0})`);
  $('rim').style.display=t>40.2?'':'none';
  const e=$('est6'), ke=back(clamp((t-46.9)/.5,0,1)); e.setAttribute('opacity',t>46.9?1:0); e.setAttribute('transform',`translate(540,0) scale(${ke}) translate(-540,0)`);
  pulaTorcida(this.arq,t); chove(this.conf,t,up?280:0); this.conf.style.display=up?'':'none';
 }});

/* 7 · Antes, depois, e no caminho o Galo */
cena({nome:'No caminho',ini:49.9,fim:57.16,trans:'iris',humor:'ouro2',
 montar(g){
  camada(g,.2,`<rect x="-400" y="-400" width="1880" height="2700" fill="#1f1b16"/><path d="M540 -200 L120 1900 H960Z" fill="#fff6d8" opacity=".10"/><path d="M540 -200 L300 1900 H780Z" fill="#fff6d8" opacity=".10"/>`);
  camada(g,.7,`<ellipse cx="540" cy="1530" rx="420" ry="70" fill="#fff6d8" opacity=".14"/>`);
  const mid=camada(g,1);
  this.ga=personagem({id:'f1',x:540,y:1340,s:.8,...GALO,pele:PELE[2],cabelo:'#1b1714',numero:'9',expr:'determinado'});
  mid.appendChild(this.ga.el);
 },
 camera:[[0,540,1000,1.08,0],[7.26,540,1000,1.0,0]],
 tick(l,t){
  const g=this.ga, chega=t>55.32; g.alvo=chega?'gargalhada':'determinado'; g.bracoD=chega?-130:-20; g.bracoE=chega?130:20; g.pulo=chega?salto(t,5,40):0; g.olharAlvo=chega?[0,-.4]:[0,0];
  g.y=lerp(1700,1340,easeOut(l/1.2));
 }});
const FIM=57.16;
