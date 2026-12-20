/* Episódio 2 · Torneio Aberto do Rio de Janeiro, 1937 */
const GALO={camisa:'#fbf6ea',listras:'#1b1714',gola:'#1b1714',calcao:'#fbf6ea',meia:'#1b1714',manga:'#fbf6ea'};
const COMP={...GALO,topete:false};
const AMER={camisa:'#c9372c',gola:'#fbf6ea',calcao:'#fbf6ea',meia:'#c9372c',topete:false};
const FLOR={camisa:'#3f8f4a',gola:'#f1c40f',calcao:'#fbf6ea',meia:'#3f8f4a',topete:false};
const FLU={camisa:'#8c1d3a',listras:'#2f7a4b',gola:'#fbf6ea',calcao:'#fbf6ea',meia:'#8c1d3a',manga:'#8c1d3a',topete:false};
const taca=(id,x,y,s)=>`<g id="${id}" transform="translate(${x},${y}) scale(${s})"><path class="ol" fill="none" stroke-width="12" d="M-62 -118 C-130 -120 -118 -30 -48 -32 M62 -118 C130 -120 118 -30 48 -32"/><path d="M-62 -118 C-130 -120 -118 -30 -48 -32 M62 -118 C130 -120 118 -30 48 -32" fill="none" stroke="#e5b52f" stroke-width="7"/><path class="ol" fill="#f1c40f" d="M-70 -140 H70 C70 -50 48 -6 14 0 V34 H-14 V0 C-48 -6 -70 -50 -70 -140Z"/><path d="M-50 -126 C-50 -70 -40 -36 -24 -22" stroke="#fff3b8" stroke-width="10" fill="none" stroke-linecap="round"/><path class="ol" fill="#8f6339" d="M-44 34 H44 V70 H-44Z"/></g>`;
const flor=(x,y,s,c)=>`<g transform="translate(${x},${y}) scale(${s})">${[0,72,144,216,288].map(a=>`<ellipse class="ol" cx="0" cy="-17" rx="11" ry="16" fill="${c}" transform="rotate(${a})"/>`).join('')}<circle class="ol" r="10" fill="#f1c40f"/></g>`;
const bandeirinhas=y=>`<path class="olg" d="M-400 ${y} Q100 ${y+130} 540 ${y} T1480 ${y}"/>`+Array.from({length:20},(_,i)=>{const x=-360+i*95;const k=((x+400)%940)/940;const yy=y+Math.sin(k*Math.PI)*(x<540?62:-62);return `<path class="ol" d="M${x} ${yy} h46 l-23 54z" fill="${['#1b1714','#fbf6ea','#c9372c','#e5b52f','#3f8f4a'][i%5]}"/>`;}).join('');
const morros=(c1,c2)=>`<path class="ol" fill="${c2}" d="M-400 1130 L-200 900 Q-60 800 60 960 Q150 1040 260 1060 V1200 H-400Z"/><path class="ol" fill="${c1}" d="M470 1150 C560 1120 590 660 730 650 C860 640 880 1010 960 1060 Q1080 1000 1180 1050 L1480 1110 V1200 H470Z"/><path class="ol" fill="${c2}" d="M240 1160 Q330 1010 460 1040 Q560 1060 620 1160Z"/>`;
const calcadao=()=>{let s=`<rect x="-400" y="1390" width="1880" height="1100" fill="#f3ead6"/>`;for(let r=0;r<9;r++){const y=1430+r*118;let d=`M-400 ${y}`;for(let i=0;i<8;i++)d+=` q60 -60 120 0 t120 0`;d+=` V${y+52}`;for(let i=0;i<8;i++)d+=` q-60 60 -120 0 t-120 0`;s+=`<path d="${d}Z" fill="#1b1714"/>`;}return s+`<path d="M-400 1390 H1480" stroke="#1b1714" stroke-width="6"/>`;};
const naCabeca=(p,h)=>p.dom.cab.insertAdjacentHTML('beforeend',h);
const mostra=(el,on)=>{el.style.display=on?'':'none';};
const some=(p,on)=>{p.visivel=on;mostra(p.el,on);};
const salto=(t,v,a)=>Math.abs(Math.sin(t*v))*a;

/* 1 · Gancho: galo carioca no calçadão, a taça some */
cena({nome:'Gancho',ini:0,fim:3.95,trans:'whip',humor:'quente',
 montar(g){
  camada(g,.12,`<rect x="-400" y="-400" width="1880" height="2700" fill="#f4b27a"/><rect x="-400" y="520" width="1880" height="900" fill="#f9d59a"/><circle class="ol" cx="250" cy="700" r="140" fill="#fff1c9"/>`);
  this.nuv=camada(g,.25,nuvem(40,480,1.2)+nuvem(700,400,1.4));
  camada(g,.4,morros('#7d8f5a','#97a268'));
  this.mar=camada(g,.55,`<rect x="-400" y="1150" width="1880" height="260" fill="#8fb79a"/><path d="M-400 1150 H1480" stroke="#1b1714" stroke-width="5"/>`+Array.from({length:16},(_,i)=>`<path class="onda olg" d="M${-300+i*110} ${1190+(i%4)*46} q20 -14 40 0 t40 0" style="stroke:#fbf6ea"/>`).join('')+`<rect x="-400" y="1350" width="1880" height="60" fill="#efd9a6"/>`);
  camada(g,.85,calcadao());
  const mid=camada(g,1);
  this.p=personagem({id:'g1',x:540,y:1190,s:1.45,...GALO,expr:'gargalhada',numero:''});
  naCabeca(this.p,`<g id="rayban"><path class="ol" fill="#1b1714" d="M-82 -82 H-8 Q-4 -24 -44 -24 Q-82 -24 -82 -82Z M8 -82 H82 Q82 -24 44 -24 Q4 -24 8 -82Z"/><path d="M-12 -74 H12" stroke="#1b1714" stroke-width="10"/><path d="M-68 -70 l20 0 M24 -70 l20 0" stroke="#fbf6ea" stroke-width="6" stroke-linecap="round"/></g>`);
  mid.appendChild(this.p.el);
  this.taca=camada(g,1.02,taca('tc1',0,0,1));
  this.puf=camada(g,1.03,`<g id="puf1">${[[-70,0,60],[70,0,60],[0,-70,70],[0,50,62],[0,0,80]].map(([x,y,r])=>`<circle class="ol" cx="${x}" cy="${y}" r="${r}" fill="#fff8e8"/>`).join('')}</g>`);
 },
 camera:[[0,560,1000,1.5,-2],[1.6,540,1010,1.12,0],[2.9,540,1010,1.08,0],[3.95,540,1020,1.22,1]],
 tick(l,t){
  const p=this.p, fim=2.75; p.bracoD=l<fim?-132:-120; p.bracoE=l<fim?8:120; p.pulo=l<fim?salto(t,6,26):0;
  p.alvo=l<fim?'gargalhada':'surpresa'; p.olharAlvo=l<fim?[0,0]:[.8,-1];
  $('rayban').setAttribute('transform',`translate(0,${l<fim?0:lerp(0,54,easeOut((l-fim)/.2))})`);
  const x=800,y=1058-p.pulo; $('tc1').setAttribute('transform',`translate(${x},${y}) rotate(${Math.sin(t*6)*8}) scale(${l<fim?1.15:0})`);
  const k=clamp((l-fim)/.6,0,1), f=$('puf1'); f.setAttribute('opacity',l<fim?0:1-k*k); f.setAttribute('transform',`translate(${x},${y-40}) scale(${.4+k*1.1})`);
  this.mar.querySelectorAll('.onda').forEach((o,i)=>o.setAttribute('transform',`translate(${Math.sin(t*1.6+i)*18},0)`));
  this.nuv.querySelectorAll('.nuvem').forEach((n,i)=>n.setAttribute('transform',`translate(${+n.dataset.x+t*14},${[480,400][i]}) scale(${[1.2,1.4][i]})`));
 }});

/* 2 · Desfile: profissional, amador e Marinha */
cena({nome:'Torneio Aberto',ini:3.95,fim:12.78,trans:'subida',
 montar(g){
  camada(g,.15,`<rect x="-400" y="-400" width="1880" height="2700" fill="#f6cf8c"/>`+nuvem(120,470,1.1,.9)+nuvem(760,560,1.3,.9));
  this.arq=camada(g,.45,arquibancada(760,6,['#1b1714','#fbf6ea','#c9372c','#e5b52f','#3f8f4a'],.9)+`<rect class="ol" x="-400" y="1080" width="1880" height="70" fill="#b98d5c"/>`);
  camada(g,.6,bandeirinhas(690));
  camada(g,.8,gramado(1150,'#5aa84b','#53a044'));
  const mid=camada(g,1);
  this.gl=personagem({id:'g2',x:540,y:1230,s:1.25,...GALO,expr:'feliz'});
  this.a=personagem({id:'pro',x:215,y:1290,s:.98,...AMER,cabelo:'#1b1714',forma:'quadrada',bigode:true,expr:'determinado'});
  this.b=personagem({id:'ama',x:540,y:1330,s:1.0,...FLOR,pele:PELE[2],cabelo:'#1b1714',expr:'gargalhada'});
  this.c=personagem({id:'mar',x:865,y:1290,s:.98,camisa:'#fbf6ea',gola:'#1b1714',calcao:'#fbf6ea',meia:'#fbf6ea',topete:false,pele:PELE[1],forma:'oval',cabelo:'#5a3b22',expr:'feliz'});
  naCabeca(this.b,flor(-78,-140,1.3,'#e8779a'));
  naCabeca(this.c,`<path class="ol" fill="#fbf6ea" d="M-84 -146 Q-96 -216 0 -214 Q96 -216 84 -146Z"/><path class="ol" fill="#1b1714" d="M-88 -156 H88 V-130 H-88Z"/><path d="M0 -196 v26 M-12 -178 q12 18 24 0" stroke="#1b1714" stroke-width="5" fill="none"/>`);
  [this.gl,this.a,this.b,this.c].forEach(p=>mid.appendChild(p.el));
  this.bola=camada(g,1.05,BOLA('b2'));
 },
 camera:[[0,540,1150,1.3,0],[2.2,540,1050,1.05,0],[4.6,540,1050,1.0,0],[5.2,300,1180,1.32,0],[6.2,540,1180,1.32,0],[7.5,800,1180,1.32,0],[8.83,540,1080,1.02,0]],
 tick(l,t){
  const g=this.gl; const sai=ease((l-4.3)/.6); some(g,l<4.95); g.y=lerp(1230,1160,sai); g.x=lerp(540,1300,sai); g.pulo=l<.7?(1-ease(l/.7))*0:salto(t,5,18);
  g.bracoD=l>1?-125+Math.sin(t*9)*14:0; g.alvo=l>1?'gargalhada':'feliz';
  $('b2').setAttribute('transform',`translate(${g.x-170},${1540-salto(t,4,150)}) rotate(${t*200})`); mostra(this.bola,l<4.9);
  [[this.a,4.62],[this.b,5.95],[this.c,7.1]].forEach(([p,i],j)=>{some(p,l>i); const k=clamp((l-i)/.4,0,1); p.s=[.98,1,.98][j]*back(k); p.pulo=k<1?0:salto(l-i,5,20);
   p.bracoD=l<i+1.2?-120+Math.sin(t*10)*12:0;});
  this.a.alvo=l>7.5?'desconfianca':'determinado'; this.a.olharAlvo=l>6?[1,0]:[0,0];
  this.arq.querySelectorAll('.tor').forEach(n=>n.setAttribute('transform',`translate(0,${-Math.max(0,Math.sin(t*7+ +n.dataset.f*6))*12})`));
 }});

/* 3 · Oito a um */
const CHUTES=[13.2,13.33,13.46,13.59,13.72,13.85,13.98,14.11];
cena({nome:'8 x 1',ini:12.78,fim:15.82,trans:'flash',
 montar(g){
  camada(g,.3,`<rect x="-400" y="-400" width="1880" height="2700" fill="#e9c98f"/>`+arquibancada(380,4,['#1b1714','#fbf6ea','#3f8f4a'],.8));
  camada(g,.7,gramado(620,'#5aa84b','#53a044')+gol(540,1010,1.9));
  this.bolas=camada(g,.98,CHUTES.map((_,i)=>BOLA('b3'+i)).join(''));
  const mid=camada(g,1);
  this.gk=personagem({id:'gk3',x:540,y:960,s:.95,...FLOR,pele:PELE[2],cabelo:'#1b1714',expr:'medo'});
  this.du=personagem({id:'du3',x:250,y:1330,s:1.15,...COMP,pele:PELE[1],expr:'determinado'});
  this.gu=personagem({id:'gu3',x:830,y:1330,s:1.15,...GALO,expr:'determinado'});
  [this.gk,this.du,this.gu].forEach(p=>mid.appendChild(p.el));
  this.fl=camada(g,1.05,Array.from({length:22},(_,i)=>`<g class="fl" data-x="${330+R()*420}" data-v="${.7+R()*.6}" data-d="${R()*.9}" data-y="${1120+R()*170}">${flor(0,0,1.2,['#e8779a','#fbf6ea','#c9372c','#e5b52f'][i%4])}</g>`).join(''));
 },
 camera:[[0,540,1120,1.2,0],[.5,540,1060,1.05,0],[1.5,540,1060,1.1,0],[2.2,540,1060,1.2,-2],[3.04,540,1060,1.25,-2]],
 tick(l,t){
  CHUTES.forEach((g,i)=>{const k=clamp((t-g+.28)/.28,0,1),e=$('b3'+i);mostra(e,k>0);const x0=i%2?760:320,x1=[190,880,300,790,215,850,350,735][i],y1=[960,950,860,850,800,790,975,970][i];
   e.setAttribute('transform',`translate(${lerp(x0,x1,k)},${lerp(1600,y1,k)-Math.sin(k*Math.PI)*110}) scale(${lerp(1,.75,k)}) rotate(${k*500})`);});
  const b=t>13&&t<14.3; this.gk.x=540+(b?Math.sin(t*24)*110:0); this.gk.rot=b?Math.sin(t*24)*24:0; this.gk.alvo=t<14.3?'medo':'vergonha';
  [this.du,this.gu].forEach((p,j)=>{p.alvo=t>13.9?'gargalhada':'determinado';p.pulo=t>13.9?salto(t+j,6,60):0;p.bracoD=t>13.9?-130:(Math.sin(t*20)>0?-30:0);p.bracoE=t>13.9?130:0;p.olharAlvo=[j?-.6:.6,-.6];});
  this.fl.querySelectorAll('.fl').forEach(n=>{const k=clamp((t-13.9- +n.dataset.d)/(.8/ +n.dataset.v),0,1);n.setAttribute('transform',`translate(${+n.dataset.x+Math.sin(t*3+k*4)*14*(1-k)},${lerp(300,+n.dataset.y,k*k)}) rotate(${k*260})`);n.setAttribute('opacity',k>0?1:0);});
 }});

/* 4 · America: três a zero */
const G4=[18.56,18.92,19.28];
cena({nome:'3 x 0',ini:15.82,fim:21.08,trans:'corte',humor:'quente',
 montar(g){
  camada(g,.3,`<rect x="-400" y="-400" width="1880" height="2700" fill="#f0c48a"/>`+arquibancada(380,4,['#c9372c','#fbf6ea','#1b1714'],.8));
  camada(g,.7,gramado(620,'#5aa84b','#53a044')+gol(540,930,1.7));
  const mid=camada(g,1);
  this.gk=personagem({id:'gk4',x:540,y:960,s:.82,camisa:'#e5b52f',gola:'#1b1714',calcao:'#1b1714',meia:'#1b1714',pele:PELE[0],cabelo:'#5a3b22',topete:false,forma:'quadrada',expr:'determinado'});
  this.am=personagem({id:'am4',x:860,y:1330,s:1.0,...AMER,cabelo:'#1b1714',forma:'quadrada',bigode:true,expr:'determinado'});
  this.gu=personagem({id:'gu4',x:320,y:1360,s:1.25,...GALO,expr:'determinado'});
  [this.gk,this.am,this.gu].forEach(p=>mid.appendChild(p.el));
  this.b=camada(g,1.02,BOLA('b4'));
 },
 camera:[[0,820,1200,1.5,2],[1.5,760,1200,1.25,0],[1.9,500,1150,1.08,0],[3.6,500,1060,1.05,0],[4.2,360,1220,1.35,-1],[5.26,350,1210,1.45,-1]],
 tick(l,t){
  let i=G4.findIndex(g=>t<g+.06), bx=470,by=1690,s=1; if(i<0)i=3;
  if(i<3){const k=ease((t-(G4[i]-.3))/.3);bx=lerp(470,[380,700,400][i],k);by=lerp(1690,[860,850,900][i],k)-Math.sin(k*Math.PI)*90;s=lerp(1,.62,k);} else {bx=400;by=900;s=.62;}
  $('b4').setAttribute('transform',`translate(${bx},${by}) scale(${s}) rotate(${t*600})`);
  const d=t>18.3&&t<19.6?[-1,1,0][Math.min(i,2)]:0; this.gk.x=540+d*190;this.gk.rot=d*60;this.gk.y=960+(d?50:0);this.gk.alvo=t>18.5?'medo':'determinado';
  const fe=t>19.3; this.gu.alvo=fe?'gargalhada':'determinado';this.gu.pulo=fe?salto(t,6,70):0;this.gu.bracoD=fe?-130:(t>18.2?-40*Math.abs(Math.sin(t*9)):0);this.gu.bracoE=fe?130:0;this.gu.olharAlvo=fe?[0,0]:[.5,-.7];
  this.am.alvo=t>19.1?'surpresa':t>18.6?'medo':'determinado';this.am.olharAlvo=[-.8,-.3];
 }});

/* 5 · A virada do America, na prorrogação */
cena({nome:'5 x 6',ini:21.08,fim:23.98,trans:'iris',humor:'frio',
 montar(g){
  camada(g,.2,`<rect x="-400" y="-400" width="1880" height="2700" fill="#4a3f46"/><circle class="ol" cx="820" cy="560" r="80" fill="#f3ead6"/>`);
  camada(g,.45,arquibancada(700,5,['#c9372c','#fbf6ea','#8f3a30'],.85));
  camada(g,.6,[60,1020].map(x=>`<rect class="ol" x="${x-12}" y="430" width="24" height="620" fill="#6f665a"/><rect class="ol" x="${x-70}" y="380" width="140" height="70" rx="8" fill="#2b2622"/><path d="M${x} 440 L${x-340} 1900 H${x+340}Z" fill="#fff6d8" opacity=".13"/>`+[-40,0,40].map(d=>`<circle cx="${x+d}" cy="415" r="15" fill="#fff4c2"/>`).join('')).join(''));
  camada(g,.8,gramado(1060,'#437d3b','#3d7436'));
  const mid=camada(g,1);
  this.a1=personagem({id:'a51',x:250,y:1200,s:.9,...AMER,cabelo:'#1b1714',forma:'quadrada',bigode:true,expr:'gargalhada'});
  this.a2=personagem({id:'a52',x:830,y:1200,s:.9,...AMER,pele:PELE[2],cabelo:'#1b1714',expr:'gargalhada'});
  this.gl=personagem({id:'g5',x:540,y:1330,s:1.3,...GALO,expr:'surpresa'});
  naCabeca(this.gl,`<g id="suor">${[[-118,-90],[120,-110],[-96,-150]].map(([x,y])=>`<path class="ol" d="M${x} ${y} q-13 22 0 28 q13 -6 0 -28z" fill="#fbf6ea"/>`).join('')}</g>`);
  [this.a1,this.a2,this.gl].forEach(p=>mid.appendChild(p.el));
 },
 camera:[[0,540,1180,1.5,0],[.7,540,1100,1.1,0],[1.7,540,1100,1.08,0],[2.0,540,1180,1.42,-2],[2.9,540,1190,1.5,-3]],
 tick(l,t){
  [this.a1,this.a2].forEach((p,j)=>{p.pulo=salto(t+j*.4,6,90);p.bracoD=-130+Math.sin(t*12)*12;p.bracoE=130-Math.sin(t*12)*12;});
  const g=this.gl;g.alvo=t<21.9?'surpresa':t<22.8?'medo':'triste';g.olharAlvo=t<22.8?[Math.sin(t*9),-.2]:[0,.8];g.rot=t>22.8?lerp(0,-7,ease((t-22.8)/.5)):0;g.y=1330+(t>22.8?30*ease((t-22.8)/.4):0);
  $('suor').setAttribute('transform',`translate(0,${(t*70)%26})`);
 }});

/* 6 · Repescagem: o galo volta pela porta dos fundos */
cena({nome:'Repescagem',ini:23.98,fim:31.98,trans:'whip',
 montar(g){
  camada(g,.5,`<rect x="-400" y="-400" width="1880" height="1900" fill="#c98f5e"/>${Array.from({length:17},(_,r)=>Array.from({length:12},(_,c)=>(r*7+c*5)%4?'':`<rect x="${-380+c*160+(r%2)*80}" y="${300+r*70}" width="130" height="46" rx="4" fill="#b87c4d"/>`).join('')).join('')}<rect x="-400" y="1470" width="1880" height="900" fill="#a99a80"/><path d="M-400 1470 H1480" stroke="#1b1714" stroke-width="6"/>`);
  camada(g,.6,`<rect class="ol" x="310" y="800" width="460" height="690" fill="#1b1714"/><rect class="ol" x="270" y="650" width="540" height="112" rx="10" fill="#171512"/><rect x="284" y="664" width="512" height="84" rx="6" fill="none" stroke="#e5b52f" stroke-width="5"/><text x="540" y="732" text-anchor="middle" font-family="GMCond" font-size="72" letter-spacing="4" fill="#f3ead6">REPESCAGEM</text>`);
  this.porta=camada(g,.62,`<g id="porta6"><rect class="ol" x="0" y="0" width="460" height="690" fill="#7b4c2a"/><rect class="ol" x="50" y="50" width="360" height="260" fill="#8d5a34"/><rect class="ol" x="50" y="370" width="360" height="260" fill="#8d5a34"/><circle class="ol" cx="420" cy="345" r="16" fill="#e5b52f"/></g>`);
  const mid=camada(g,1);
  this.gl=personagem({id:'g6',x:540,y:1230,s:1.3,...GALO,expr:'determinado'});
  mid.appendChild(this.gl.el);
  this.esc=camada(g,1.05,['CARB','BARR'].map((k,i)=>`<g id="e6${i}"><circle class="ol" r="128" fill="#f3ead6"/><image href="${ESC[k]}" x="-92" y="-92" width="184" height="184"/></g>`).join(''));
  this.seis=camada(g,1,`<g id="seis6">${['GALO','AMER','FLU','BONS','FLA','PORT'].map((k,i)=>`<g class="s6"><circle class="ol" r="82" fill="#f3ead6"/>${ESC[k]?`<image href="${ESC[k]}" x="-58" y="-58" width="116" height="116"/>`:`<path class="ol" d="M-40 -46 H40 V10 Q40 40 0 54 Q-40 40 -40 10Z" fill="#171512"/><text y="20" text-anchor="middle" font-family="GMCond" font-size="54" fill="#e5b52f">P</text>`}</g>`).join('')}</g>`);
 },
 camera:[[0,540,1060,1.15,0],[.9,540,1100,1.3,0],[1.6,540,1060,1.1,0],[5.8,540,1060,1.06,0],[6.3,540,1060,1.0,0],[8,540,1040,1.06,0]],
 tick(l,t){
  const ab=back((t-24.88)/.35); $('porta6').setAttribute('transform',`translate(310,800) scale(${t<24.88?1:lerp(1,.1,clamp(ab,0,1))},1)`);
  const g=this.gl,s=ease((t-24.9)/.6); some(g,t>24.88); g.s=lerp(.8,1.3,s); g.y=lerp(1230,1240,s); 
  const c=[27.95,29.28]; const ch=c.some(x=>t>x-.12&&t<x+.25); g.rot=ch?-12:0; g.bracoD=ch?-95:t>30.5?-135:0; g.bracoE=t>30.5?135:0; g.alvo=t>30.4?'gargalhada':t<25.6?'determinado':'determinado'; g.pulo=t>30.5?salto(t,6,50):ch?40:0; g.olharAlvo=t<30?[.7,-.2]:[0,-.8];
  c.forEach((x,i)=>{const e=$('e6'+i),k=ease((t-(x-.8))/.5),v=clamp((t-x)/.5,0,1);mostra(e,t>x-.8&&t<x+.6);e.setAttribute('transform',`translate(${lerp(1300,800,k)+v*700},${1130-v*900}) rotate(${v*540}) scale(${1-v*.3})`);});
  document.querySelectorAll('.s6').forEach((e,i)=>{const k=clamp((t-30.36-i*.1)/.3,0,1);e.setAttribute('transform',`translate(${170+i*148},${600+(i%2)*0}) scale(${k?back(k)*.84:0})`);});
 }});

/* 7 · Quadro-negro da fase final */
cena({nome:'Fase final',ini:31.98,fim:36.7,trans:'zoom',
 montar(g){
  camada(g,.6,`<rect x="-400" y="-400" width="1880" height="2700" fill="#d8c193"/><rect x="-400" y="1460" width="1880" height="900" fill="#a97b4e"/><path d="M-400 1460 H1480" stroke="#1b1714" stroke-width="6"/>`);
  const linha=(y,k,n,id)=>`<g id="${id}"><image href="${ESC.GALO}" x="160" y="${y-55}" width="104" height="110"/><text id="${id}p" x="540" y="${y+34}" text-anchor="middle" font-family="GMCond" font-size="100" fill="#f3ead6">x</text>${ESC[k]?`<image href="${ESC[k]}" x="816" y="${y-55}" width="104" height="110"/>`:`<path d="M824 ${y-50} H912 V${y+10} Q912 ${y+42} 868 ${y+56} Q824 ${y+42} 824 ${y+10}Z" fill="#171512" stroke="#e5b52f" stroke-width="5"/><text x="868" y="${y+22}" text-anchor="middle" font-family="GMCond" font-size="60" fill="#e5b52f">P</text>`}<text x="540" y="${y+92}" text-anchor="middle" font-family="GMCond" font-size="38" letter-spacing="3" fill="#e5b52f">${n}</text></g>`;
  camada(g,.9,`<rect class="ol" x="90" y="480" width="900" height="760" rx="14" fill="#8f6339"/><rect class="ol" x="120" y="510" width="840" height="700" fill="#2d3a30"/><text x="540" y="610" text-anchor="middle" font-family="GMCond" font-size="76" letter-spacing="5" fill="#f3ead6">FASE FINAL</text><path d="M200 640 H880" stroke="#f3ead6" stroke-width="4" stroke-dasharray="14 8"/>${linha(745,'PORT','PORTUGUESA CARIOCA','l1')}${linha(925,'BONS','BONSUCESSO','l2')}${linha(1095,'FLU','FLUMINENSE','l3')}`);
  const mid=camada(g,1.05); this.gl=personagem({id:'g7',x:540,y:1410,s:.78,...GALO,expr:'feliz'}); mid.appendChild(this.gl.el);
 },
 camera:[[0,540,900,1.15,0],[1.8,540,920,1.08,0],[3.68,540,960,1.0,0]],
 tick(l,t){
  const b=(id,x,txt)=>{const e=$(id),k=clamp((t-x)/.3,0,1);e.setAttribute('opacity',k);$(id+'p').textContent=txt;};
  b('l1',32.3,'2 x 1');b('l2',34.0,'1 x 2');b('l3',35.8,'?');
  const g=this.gl;g.alvo=t<33.95?'gargalhada':t<35.7?'triste':'determinado';g.bracoD=t<33.95?-130:0;g.bracoE=t<33.95?130:0;g.pulo=t<33.95?salto(t,6,34):0;g.olharAlvo=[0,t<33.95?-.5:.7];
 }});

/* 8 · Túnel: cara a cara com o Fluminense, e a luz apaga */
const APAGA=39.84;
cena({nome:'O jogo que não houve',ini:36.7,fim:41.42,trans:'corte',
 montar(g){
  camada(g,.3,`<rect x="-400" y="-400" width="1880" height="2700" fill="#6b6255"/><path class="ol" d="M300 1180 V700 Q540 480 780 700 V1180Z" fill="#f9dfaa"/><path d="M300 1060 H780 V1180 H300Z" fill="#5aa84b"/>`);
  camada(g,.55,`<path class="ol" d="M-400 -400 H300 V700 V1180 L-400 1700Z" fill="#8a7f6d"/><path class="ol" d="M1480 -400 H780 V700 V1180 L1480 1700Z" fill="#7c7262"/><path class="ol" d="M-400 1700 L300 1180 H780 L1480 1700 V2400 H-400Z" fill="#9a8d77"/>`);
  camada(g,.7,`<path class="olg" d="M540 -300 V520"/><path class="ol" d="M440 580 Q540 470 640 580Z" fill="#3b362e"/><circle id="lamp8" class="ol" cx="540" cy="592" r="28" fill="#fff4c2"/><path id="luz8" d="M460 590 L60 1900 H1020 L620 590Z" fill="#fff6d8" opacity=".2"/>`);
  const mid=camada(g,1);
  this.gl=personagem({id:'g8',x:290,y:1280,s:1.25,...GALO,expr:'raiva'});
  this.f=personagem({id:'f8',x:790,y:1280,s:1.25,flip:true,...FLU,cabelo:'#1b1714',forma:'quadrada',expr:'raiva'});
  mid.appendChild(this.gl.el);mid.appendChild(this.f.el);
  this.b=camada(g,1.1,BOLA('b8'));
  this.esc=camada(g,1.5,`<rect id="breu" x="-800" y="-800" width="2700" height="3600" fill="#0c0b0a" opacity="0"/>`);
  this.olhos=camada(g,1,[[290,1],[790,-1]].map(([x,d],i)=>`<g id="ol8${i}" transform="translate(${x},1215)">${[-48,48].map(q=>`<ellipse cx="${q}" rx="31" ry="38" fill="#fffdf6"/><circle class="pu" cx="${q+d*6}" r="16" fill="#1b1714"/>`).join('')}</g>`).join(''));
 },
 camera:[[0,540,1080,1.0,0],[1.6,540,1150,1.2,0],[3.1,540,1170,1.32,0],[4.72,540,1170,1.32,0]],
 tick(l,t){
  const k=ease(l/.7);this.gl.x=lerp(60,300,k);this.f.x=lerp(1020,780,k);this.gl.olharAlvo=[1,0];this.f.olharAlvo=[1,0];
  [this.gl,this.f].forEach((p,j)=>{p.rot=(j?-1:1)*(3+Math.sin(t*3)*1.5);p.alvo=t>39?'desconfianca':'raiva';});
  $('b8').setAttribute('transform',`translate(540,1650) rotate(${Math.sin(t*2)*8}) scale(1.2)`);
  const pisca=t>38.68&&t<APAGA?(Math.sin(t*38)>.3?1:.35):1,on=t<APAGA?pisca:0;
  $('lamp8').setAttribute('fill',on>.5?'#fff4c2':'#5a5348');$('luz8').setAttribute('opacity',.22*on);$('breu').setAttribute('opacity',t<APAGA?(1-pisca)*.5:.96);
  mostra(this.olhos,t>APAGA+.12);const p=(t>40.5&&t<40.62)||(t>40.95&&t<41.05);[0,1].forEach(i=>$('ol8'+i).setAttribute('transform',`translate(${i?780:300},1215) scale(1,${p?.08:1})`));
 }});

/* 9 · As pazes: cartolas apertam as mãos e a tabela é carimbada */
cena({nome:'As pazes',ini:41.42,fim:47.36,trans:'flash',
 montar(g){
  camada(g,.4,`<rect x="-400" y="-400" width="1880" height="2700" fill="#8c5a43"/>${Array.from({length:10},(_,i)=>`<rect x="${-380+i*190}" y="-400" width="95" height="1900" fill="#7f4f3a"/>`).join('')}<rect class="ol" x="330" y="520" width="420" height="300" fill="#e5b52f"/><rect class="ol" x="356" y="546" width="368" height="248" fill="#f3ead6"/><circle class="ol" cx="540" cy="670" r="82" fill="#fbf6ea"/><path d="M540 634 l34 25 -13 40 h-42 l-13 -40z" fill="#1b1714"/>`);
  const mid=camada(g,1);
  const C={gola:'#fbf6ea',topete:false,bigode:true};
  this.a=personagem({id:'c91',x:270,y:1170,s:1.15,...C,camisa:'#3b3026',calcao:'#3b3026',meia:'#1b1714',cabelo:'#2a1d15',chapeu:'#2b2622',forma:'oval',expr:'raiva'});
  this.b=personagem({id:'c92',x:810,y:1170,s:1.15,flip:true,...C,camisa:'#6a645b',calcao:'#6a645b',meia:'#1b1714',cabelo:'#9a9284',chapeu:'#5d4632',oculos:true,expr:'raiva'});
  mid.appendChild(this.a.el);mid.appendChild(this.b.el);
  this.mao=camada(g,1.01,`<g id="aperto"><path d="M-135 -14 H-30" stroke="#1b1714" stroke-width="42" stroke-linecap="round"/><path d="M-135 -14 H-30" stroke="#3b3026" stroke-width="32" stroke-linecap="round"/><path d="M135 -14 H30" stroke="#1b1714" stroke-width="42" stroke-linecap="round"/><path d="M135 -14 H30" stroke="#6a645b" stroke-width="32" stroke-linecap="round"/><path class="ol" d="M-46 -38 Q0 -50 46 -38 L46 8 Q0 22 -46 8Z" fill="#f1c9a2"/><path class="olg" d="M-14 -40 v24 M4 -42 v26 M22 -40 v24"/></g>`);
  const cx=(x,y,w)=>`<rect class="ol" x="${x}" y="${y}" width="${w}" height="44" fill="#fbf6ea"/>`;
  this.mesa=camada(g,1.08,`<rect class="ol" x="-400" y="1390" width="1880" height="1000" fill="#7b4c2a"/><g transform="translate(540,1490)"><path class="ol" d="M-400 -70 H400 L430 250 H-430Z" fill="#f3ead6"/><text y="-12" text-anchor="middle" font-family="GMCond" font-size="54" letter-spacing="3" fill="#1b1714">TORNEIO ABERTO · 1937</text>${[-360,-120,120].map(x=>cx(x,16,240)).join('')}</g>`);
  this.car=camada(g,1.1,`<g id="carimbo9"><rect x="-300" y="-72" width="600" height="144" rx="14" fill="#f3ead6" opacity=".92"/><rect x="-300" y="-72" width="600" height="144" rx="14" fill="none" stroke="#c9372c" stroke-width="13"/><text y="42" text-anchor="middle" font-family="GMCond" font-size="116" letter-spacing="7" fill="#c9372c">ENCERRADO</text></g>`);
 },
 camera:[[0,540,1060,1.25,0],[1.6,540,1080,1.12,0],[2.4,540,1120,1.25,0],[3.4,540,1140,1.15,0],[4.2,540,1300,1.25,0],[5.94,540,1300,1.3,0]],
 tick(l,t){
  const j=ease((t-42.8)/.6),ok=t>43.44;this.a.x=lerp(220,305,j);this.b.x=lerp(860,775,j);
  [this.a,this.b].forEach(p=>{p.alvo=t<43.2?'raiva':t<45.3?'feliz':'gargalhada';p.olharAlvo=[1,0];p.bracoD=ok?-34:0;p.dom.bD.style.display=ok?'none':'';});
  mostra(this.mao,ok);$('aperto').setAttribute('transform',`translate(540,${1300+Math.sin(t*13)*13*(t<45?1:.4)})`);
  const k=clamp((t-45.72)/.16,0,1);mostra(this.car,k>0);$('carimbo9').setAttribute('transform',`translate(540,1500) rotate(-7) scale(${lerp(2.4,1,k*k)})`);
 }});

/* 10 · Classificação quando parou: quatro empatados na frente */
const CLAS=[['FLU','FLUMINENSE',2,1,50.92],['AMER','AMERICA',2,1,51.88],['GALO','GALO',2,2,53.84],['BONS','BONSUCESSO',2,2,52.64],['PORT','PORTUGUESA',0,1,49.3],['FLA','FLAMENGO',0,1,49.3]];
cena({nome:'Empatados',ini:47.36,fim:54.66,trans:'iris',
 montar(g){
  camada(g,.6,`<rect x="-400" y="-400" width="1880" height="2700" fill="#d8c193"/><rect x="-400" y="1460" width="1880" height="900" fill="#a97b4e"/><path d="M-400 1460 H1480" stroke="#1b1714" stroke-width="6"/>`);
  camada(g,.9,`<rect class="ol" x="80" y="400" width="920" height="850" rx="14" fill="#8f6339"/><rect class="ol" x="110" y="430" width="860" height="790" fill="#2d3a30"/><text x="540" y="516" text-anchor="middle" font-family="GMCond" font-size="60" letter-spacing="3" fill="#f3ead6">QUANDO O TORNEIO PAROU</text><text x="728" y="572" text-anchor="middle" font-family="GMCond" font-size="32" fill="#e5b52f">JOGOS</text><text x="874" y="572" text-anchor="middle" font-family="GMCond" font-size="32" fill="#e5b52f">PONTOS</text>${CLAS.map(([k,n,p,j],i)=>{const y=640+i*104+(i>3?6:0),c=i>3?'#a9a795':k==='GALO'?'#1b1714':'#f3ead6';return `<g id="cl${i}"><rect x="130" y="${y-48}" width="820" height="94" rx="10" fill="${k==='GALO'?'#f1c40f':'#fff'}" opacity="${k==='GALO'?1:i>3?0:.08}"/><image href="${ESC[k]}" x="152" y="${y-41}" width="80" height="80"/><text x="262" y="${y+21}" font-family="GMCond" font-size="60" letter-spacing="2" fill="${c}">${n}</text><text x="728" y="${y+19}" text-anchor="middle" font-family="GMCond" font-size="50" fill="${c}">${j}</text><text x="874" y="${y+26}" text-anchor="middle" font-family="GMCond" font-size="74" fill="${c}">${p}</text></g>`;}).join('')}`);
  const mid=camada(g,1.05);this.gl=personagem({id:'g10',x:540,y:1400,s:.78,...GALO,expr:'desconfianca'});mid.appendChild(this.gl.el);
 },
 camera:[[0,540,900,1.12,0],[2.0,540,940,1.0,0],[6.2,540,940,1.0,0],[7.3,540,930,1.06,0]],
 tick(l,t){
  CLAS.forEach((c,i)=>{const k=clamp((t-c[4])/.3,0,1),e=$('cl'+i),s=k?lerp(1.12,1,easeOut(k)):1,y=640+i*104;e.setAttribute('opacity',k*(i>3?.8:1));e.setAttribute('transform',`translate(${540*(1-s)},${y*(1-s)}) scale(${s})`);});
  const f=t>53.84,p=this.gl;p.alvo=f?'gargalhada':t>49.1?'surpresa':'desconfianca';p.olharAlvo=f?[0,0]:[Math.sin(t*2)*.5,-.8];p.bracoD=f?-130:0;p.bracoE=f?130:0;p.pulo=f?salto(t,6,40):0;
 }});

/* 11 · Sem final, sem taça, sem campeão */
cena({nome:'Sem campeão',ini:54.66,fim:57.8,trans:'iris',humor:'frio2',
 montar(g){
  camada(g,.3,`<rect x="-400" y="-400" width="1880" height="2700" fill="#2b2620"/><path d="M400 -200 L120 1600 H960 L680 -200Z" fill="#fff6d8" opacity=".2"/><rect x="-400" y="1480" width="1880" height="900" fill="#3a332a"/>`);
  camada(g,1,`<ellipse cx="540" cy="1500" rx="330" ry="46" fill="#000" opacity=".35"/><path class="ol" d="M350 1030 H730 V1080 H700 V1470 H740 V1510 H340 V1470 H380 V1080 H350Z" fill="#d8cfbb"/><rect class="ol" x="410" y="1150" width="260" height="150" rx="8" fill="#e5b52f"/><text x="540" y="1204" text-anchor="middle" font-family="GMCond" font-size="31" letter-spacing="1" fill="#1b1714">CAMPEÃO DE 1937</text><path d="M446 1264 H634" stroke="#1b1714" stroke-width="5" stroke-dasharray="12 9"/>`);
  this.t=camada(g,1,taca('tc10',540,910,1.7));
  this.x=camada(g,1.02,`<g id="fant10" opacity="0"><path d="M421 672 H659 C659 825 622 900 564 910 V968 H516 V910 C458 900 421 825 421 672Z" fill="none" stroke="#f3ead6" stroke-width="6" stroke-dasharray="18 14"/></g>`);
 },
 camera:[[0,540,960,1.45,0],[3.1,540,1060,1.12,0]],
 tick(l,t){const k=clamp((t-55.84)/.35,0,1);$('tc10').setAttribute('opacity',1-k);$('tc10').setAttribute('transform',`translate(540,${910-k*60}) scale(1.7)`);$('fant10').setAttribute('opacity',k*.8);}});

const FIM=57.8;
