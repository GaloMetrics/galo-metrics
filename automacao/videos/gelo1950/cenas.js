/* Episódio 3 · Campeão do Gelo, 1950 (excursão à Europa). Tempos = narração ElevenLabs (eleven_words.json). */
const GALO={camisa:'#fbf6ea',listras:'#1b1714',gola:'#1b1714',calcao:'#1b1714',meia:'#1b1714',manga:'#fbf6ea',topete:false};
const BRANCO={camisa:'#f3efe6',gola:'#8a8a8a',calcao:'#1b1714',meia:'#f3efe6',topete:false};
const VERM={camisa:'#c9372c',gola:'#fbf6ea',calcao:'#fbf6ea',meia:'#c9372c',topete:false};
const GOLEIRO={camisa:'#3a3a3a',gola:'#fbf6ea',calcao:'#1b1714',meia:'#3a3a3a',manga:'#3a3a3a',topete:false};
const naCabeca=(p,h)=>p.dom.cab.insertAdjacentHTML('beforeend',h);
const mostra=(el,on)=>{el.style.display=on?'':'none';};
const some=(p,on)=>{p.visivel=on;mostra(p.el,on);};
const salto=(t,v,a)=>Math.abs(Math.sin(t*v))*a;
const taca=(id,x,y,s)=>`<g id="${id}" transform="translate(${x},${y}) scale(${s})"><path d="M-62 -118 C-130 -120 -118 -30 -48 -32 M62 -118 C130 -120 118 -30 48 -32" fill="none" stroke="#1b1714" stroke-width="12"/><path d="M-62 -118 C-130 -120 -118 -30 -48 -32 M62 -118 C130 -120 118 -30 48 -32" fill="none" stroke="#e5b52f" stroke-width="7"/><path class="ol" fill="#f1c40f" d="M-70 -140 H70 C70 -50 48 -6 14 0 V34 H-14 V0 C-48 -6 -70 -50 -70 -140Z"/><path d="M-50 -126 C-50 -70 -40 -36 -24 -22" stroke="#fff3b8" stroke-width="10" fill="none" stroke-linecap="round"/><path class="ol" fill="#8f6339" d="M-44 34 H44 V70 H-44Z"/></g>`;
/* neve: flocos com posição calculada pelo tempo (o mesmo quadro sai igual na gravação) */
function neve(n,seed,tam){const r=rnd(seed);let s='';for(let i=0;i<n;i++){const x=r()*1500-210,y=r()*2300,v=60+r()*120,a=r()*6,z=(tam||1)*(5+r()*9);s+=`<circle class="fl" data-x="${x}" data-y="${y}" data-v="${v}" data-a="${a}" r="${z}" fill="#fffdf6" opacity="${.55+r()*.45}"/>`;}return s;}
function neveTick(L,t,int){L.querySelectorAll('.fl').forEach((f,i)=>{const y=((+f.dataset.y+t*f.dataset.v)%2300)-200,x=+f.dataset.x+Math.sin(t*.9+ +f.dataset.a)*40;f.setAttribute('cx',x);f.setAttribute('cy',y);f.style.display=(i/ L.children.length)<int?'':'none';});}
const chaoNeve=(y,c)=>`<path class="ol" fill="${c||'#f4f1ea'}" d="M-400 ${y} Q100 ${y-40} 540 ${y} T1480 ${y} V2400 H-400Z"/>`;
function predios(y,cor,neveTopo,ruina){let s='';const r=rnd(77);for(let x=-300;x<1400;x+=150+r()*60){const w=120+r()*70,h=260+r()*380;const top=y-h;
  if(ruina&&r()<.5){s+=`<path class="ol" fill="${cor}" d="M${x} ${y} V${top+60} L${x+w*.3} ${top} L${x+w*.45} ${top+90} L${x+w*.7} ${top+30} L${x+w} ${top+120} V${y}Z"/>`;}
  else{s+=`<rect class="ol" x="${x}" y="${top}" width="${w}" height="${h}" fill="${cor}"/><path class="ol" fill="${cor}" d="M${x-10} ${top} L${x+w/2} ${top-70} L${x+w+10} ${top}Z"/>`;if(neveTopo)s+=`<path fill="#fffdf6" class="ol" d="M${x-12} ${top+2} L${x+w/2} ${top-72} L${x+w+12} ${top+2} q-30 16 -60 0 q-30 16 -60 0 q-30 16 -60 0Z"/>`;}
  for(let j=top+60;j<y-60;j+=90)for(let k=x+18;k<x+w-30;k+=46)s+=`<rect x="${k}" y="${j}" width="24" height="40" fill="${ruina?'#2a2622':'#f6d58a'}" opacity="${ruina?.8:.9}"/>`;}return s;}
function termometro(id,x,y,txt){return `<g id="${id}" transform="translate(${x},${y})"><rect class="ol" x="-34" y="-260" width="68" height="300" rx="34" fill="#fffdf6"/><circle class="ol" cx="0" cy="60" r="56" fill="#c9372c"/><rect id="${id}-m" x="-14" y="-40" width="28" height="100" fill="#c9372c"/>${[-220,-170,-120,-70,-20].map(v=>`<path d="M14 ${v} h18" stroke="#1b1714" stroke-width="4"/>`).join('')}<text x="-70" y="-110" text-anchor="end" font-family="GMCond" font-size="120" fill="#fffdf6" stroke="#1b1714" stroke-width="8" paint-order="stroke">${txt}</text></g>`;}
const casaco=c=>`<g class="casaco" style="display:none"><path class="ol" fill="${c}" d="M-76 40 Q-78 22 -52 20 h104 Q78 22 76 40 L84 214 h-168z"/><path d="M0 26 V212" stroke="#1b1714" stroke-width="5"/><circle cx="-14" cy="80" r="6" fill="#1b1714"/><circle cx="-14" cy="130" r="6" fill="#1b1714"/><circle cx="-14" cy="180" r="6" fill="#1b1714"/><path class="ol" fill="#e5b52f" d="M-40 22 Q0 54 40 22 L46 46 Q0 74 -46 46Z"/></g>`;
const gorro=c=>`<g class="gorro" style="display:none"><path class="ol" fill="${c}" d="M-96 -128 Q-100 -230 0 -232 Q100 -230 96 -128Z"/><rect class="ol" x="-104" y="-142" width="208" height="34" rx="14" fill="#fbf6ea"/><circle class="ol" cx="0" cy="-238" r="22" fill="#fbf6ea"/></g>`;
function veste(p,on){p.el.querySelectorAll('.casaco,.gorro').forEach(e=>e.style.display=on?'':'none');}
function sopro(id){return `<g id="${id}" opacity="0">${[[0,0,18],[30,-12,24],[64,-28,30]].map(([x,y,r])=>`<circle cx="${x}" cy="${y}" r="${r}" fill="#fffdf6" opacity=".8"/>`).join('')}</g>`;}
function bafo(id,x,y,t,f){const k=(t*f)%1;$(id).setAttribute('opacity',(1-k)*.9);$(id).setAttribute('transform',`translate(${x+k*30},${y-k*30}) scale(${.6+k*.8})`);}
const estadio=(cArq)=>`<rect x="-400" y="-400" width="1880" height="2700" fill="#cfd2cf"/>`+arquibancada(520,6,cArq,.85)+`<rect class="ol" x="-400" y="900" width="1880" height="60" fill="#8f8a80"/>`+chaoNeve(990,'#f4f1ea')+`<path d="M-400 1180 H1480" stroke="#d9d2c2" stroke-width="10" stroke-dasharray="40 30"/>`;

/* 1 · Gancho: Europa do pós-guerra, neve, o Galo de camisa listrada tremendo */
cena({nome:'Gancho',ini:0,fim:8.1,trans:'whip',humor:'frio',
 montar(g){
  camada(g,.12,`<rect x="-400" y="-400" width="1880" height="2700" fill="#9a9a94"/>`);
  camada(g,.3,predios(1180,'#6f6a62',true,true));
  this.n1=camada(g,.5,neve(70,11,.8));
  camada(g,.7,chaoNeve(1160));
  const mid=camada(g,1);
  this.p=personagem({id:'g1',x:540,y:1180,s:1.5,...GALO,expr:'medo',cabelo:'#2a1d15'});
  mid.appendChild(this.p.el);
  camada(g,1.02,sopro('so1'));
  this.n2=camada(g,1.2,neve(40,12,1.6));
 },
 camera:[[0,540,1060,1.45,0],[3.5,540,1060,1.15,0],[6.3,540,1060,1.05,0],[8.1,540,1000,1.25,0]],
 tick(l,t){
  const p=this.p; p.x=540+Math.sin(t*38)*4; p.bracoD=-28+Math.sin(t*30)*4; p.bracoE=28-Math.sin(t*30)*4;
  p.alvo=l<6.3?'medo':'determinado'; if(l>6.4){p.bracoD=-130;p.bracoE=0;p.pulo=salto(t,5,18);} else p.pulo=0;
  bafo('so1',610,980,t,.9);
  neveTick(this.n1,t,1); neveTick(this.n2,t,1);
 }});

/* 2 · Avião: Rio, Recife, Dacar, Lisboa, Zurique, Frankfurt */
const MV=(x,y)=>[x*1.2,y*1.2+380];
const ROTA=[['RIO',...MV(161.46,967.98),8.6,30,-25,'start'],['RECIFE',...MV(252.86,804.14),10.32,30,-25,'start'],['DACAR',...MV(445.15,553.42),11.0,30,-25,'start'],['LISBOA',...MV(536.66,288.47),11.76,-30,12,'end'],['ZURIQUE',...MV(731.59,193.1),12.56,-30,45,'end'],['FRANKFURT',...MV(733.14,162.89),13.1,-30,-28,'end']];
cena({nome:'Avião',ini:8.1,fim:13.4,trans:'corte',humor:'quente',
 montar(g){
  camada(g,.15,`<rect x="-400" y="-400" width="1880" height="2700" fill="#efe2bd"/>`);
  camada(g,1,`<g transform="translate(0,380) scale(1.2)">${MAPA_VOO}</g>`);
  this.rota=camada(g,1,`<path id="rt" d="M${ROTA.map(r=>r[1]+' '+r[2]).join(' L')}" fill="none" stroke="#c9372c" stroke-width="7" stroke-dasharray="20 14"/>`+ROTA.map((r,i)=>`<g id="pt${i}" transform="translate(${r[1]},${r[2]})"><circle class="ol" r="16" fill="#e5b52f"/><text x="${r[4]}" y="${r[5]}" text-anchor="${r[6]}" font-family="GMCond" font-size="46" fill="#1b1714" stroke="#efe2bd" stroke-width="8" paint-order="stroke">${r[0]}</text></g>`).join(''));
  this.av=camada(g,1,`<g id="aviao"><path class="ol" fill="#fbf6ea" d="M-110 0 Q-100 -26 -40 -24 H90 Q130 -20 130 0 Q130 20 90 24 H-40 Q-100 26 -110 0Z"/><path class="ol" fill="#c9372c" d="M-10 -20 L-60 -110 H-20 L50 -20Z M-10 20 L-60 110 H-20 L50 20Z"/><path class="ol" fill="#c9372c" d="M-100 -10 L-130 -60 H-104 L-80 -14Z"/>${[0,1,2,3].map(i=>`<circle cx="${-20+i*30}" cy="-4" r="7" fill="#1b1714"/>`).join('')}</g>`);
 },
 camera:[[0,540,960,1.0,0],[5.3,540,960,1.02,0]],
 tick(l,t){
  let i=0;while(i<ROTA.length-1&&t>=ROTA[i+1][3])i++;
  const a=ROTA[i],b=ROTA[Math.min(i+1,ROTA.length-1)];const k=b===a?1:ease((t-a[3])/(b[3]-a[3]));
  const x=lerp(a[1],b[1],k),y=lerp(a[2],b[2],k)-Math.sin(k*Math.PI)*30,ang=Math.atan2(b[2]-a[2],b[1]-a[1])*180/Math.PI;
  $('aviao').setAttribute('transform',`translate(${x},${y-75}) rotate(${ang}) scale(.72)`);
  ROTA.forEach((r,j)=>{const kk=clamp((t-r[3]+.1)/.3,0,1);$('pt'+j).setAttribute('transform',`translate(${r[1]},${r[2]}) scale(${back(kk)})`);});
 }});

/* 3 · Munique: primeira neve, sem roupa de frio, compram agasalhos */
cena({nome:'Munique',ini:13.4,fim:20.35,trans:'whip',humor:'frio',
 montar(g){
  camada(g,.1,`<rect x="-400" y="-400" width="1880" height="2700" fill="#b9bdb8"/>`);
  camada(g,.3,predios(1150,'#a9937a',true,false)+`<g transform="translate(540,640)"><rect class="ol" x="-230" y="-60" width="460" height="110" rx="12" fill="#1b1714"/><text y="28" text-anchor="middle" font-family="GMCond" font-size="76" fill="#e5b52f" letter-spacing="6">MÜNCHEN</text></g>`);
  this.n1=camada(g,.5,neve(90,21,.9));
  camada(g,.7,chaoNeve(1130));
  const mid=camada(g,1);
  this.a=personagem({id:'m1',x:350,y:1180,s:1.15,...GALO,expr:'surpresa',cabelo:'#1b1714',pele:PELE[1]});
  this.b=personagem({id:'m2',x:730,y:1190,s:1.15,...GALO,expr:'surpresa',cabelo:'#5a3b22',flip:true});
  [this.a,this.b].forEach((p,i)=>{p.dom.corpo.insertAdjacentHTML('beforeend',casaco(i?'#6d4a2a':'#8f6339'));naCabeca(p,gorro(i?'#c9372c':'#e5b52f'));mid.appendChild(p.el);});
  camada(g,1.02,sopro('so3a')+sopro('so3b'));
  this.n2=camada(g,1.2,neve(50,22,1.5));
 },
 camera:[[0,540,1000,1.0,0],[2.4,540,900,1.2,0],[4.6,540,980,1.08,0],[6.95,540,1000,1.12,0]],
 tick(l,t){
  const int=clamp((t-13.4)/1.6,.15,1), comp=t>=18.3;
  [this.a,this.b].forEach((p,i)=>{
   if(t<15.9){p.alvo='surpresa';p.olharAlvo=[0,-1];p.bracoD=-90-Math.sin(t*3+i)*20;p.bracoE=40;}
   else if(!comp){p.alvo='medo';p.olharAlvo=[0,0];p.x=(i?730:350)+Math.sin(t*40+i)*4;p.bracoD=-24;p.bracoE=24;}
   else{p.alvo='gargalhada';p.bracoD=-120;p.bracoE=0;p.pulo=salto(t+i,5,16);}
   veste(p,comp);
  });
  if(comp){const k=clamp((t-18.3)/.25,0,1);[this.a,this.b].forEach(p=>p.s=1.15*(1+.12*Math.sin(k*Math.PI)));}
  bafo('so3a',430,980,t,.8); bafo('so3b',650,990,t+.4,.8);
  neveTick(this.n1,t,int); neveTick(this.n2,t,int);
 }});

/* 4 · Estreia em Munique: −4 °C, Galo 4 x 3 1860, 40 mil */
cena({nome:'1860',ini:20.35,fim:28.1,trans:'flash',humor:'frio',
 montar(g){
  this.arq=camada(g,.3,estadio(['#3a3a3a','#fbf6ea','#8f8a80','#c9372c']));
  this.n1=camada(g,.5,neve(60,31,.8));
  camada(g,.7,gol(540,1000,1.1));
  const mid=camada(g,1);
  this.gk=personagem({id:'e1',x:540,y:880,s:.7,...BRANCO,expr:'medo',cabelo:'#c9a46a'});
  this.at=personagem({id:'e2',x:420,y:1300,s:1.2,...GALO,expr:'determinado',cabelo:'#1b1714',pele:PELE[2]});
  mid.appendChild(this.gk.el); mid.appendChild(this.at.el);
  this.bola=camada(g,1.05,BOLA('b4'));
  this.ter=camada(g,1.1,termometro('te4',900,1500,'−4 °C'));
  this.n2=camada(g,1.2,neve(36,32,1.5));
 },
 camera:[[0,540,1100,1.0,0],[2.6,400,1300,1.12,0],[3.2,540,1000,1.0,0],[7.75,540,960,1.08,0]],
 tick(l,t){
  const tg=[23.16,23.44,23.68,23.84]; let bx=this.at.x+120,by=1560,bs=1;
  const i=tg.findIndex(x=>t<x+.6&&t>=x-.25); if(i>=0){const k=ease((t-(tg[i]-.25))/.5);bx=lerp(560,540+(i%2?-150:150),k);by=lerp(1560,920,k);bs=lerp(1,.6,k);}
  $('b4').setAttribute('transform',`translate(${bx},${by}) scale(${bs}) rotate(${t*300})`);
  this.gk.x=540+(i>=0?(i%2?-90:90):Math.sin(t*2)*30); this.gk.rot=i>=0?(i%2?-40:40):0;
  this.at.alvo=t>23?'gargalhada':'determinado'; this.at.bracoD=t>23?-130:0; this.at.pulo=t>23.2?salto(t,5,20):0;
  const kt=clamp((t-21.1)/.35,0,1); $('te4').setAttribute('transform',`translate(900,1500) scale(${back(kt)})`); $('te4').style.display=t<26.2?'':'none';
  $('te4-m').setAttribute('y',lerp(-200,10,ease((t-21.1)/1.2))); $('te4-m').setAttribute('height',lerp(250,50,ease((t-21.1)/1.2)));
  this.arq.querySelectorAll('.tor').forEach(n=>n.setAttribute('transform',`translate(0,${t>26.3?-Math.max(0,Math.sin(t*8+ +n.dataset.f*6))*14:0})`));
  neveTick(this.n1,t,1); neveTick(this.n2,t,1);
 }});

/* 5 · Hamburgo 4 x 0 e a taça do Torneio de Inverno */
cena({nome:'Hamburgo',ini:28.1,fim:33.45,trans:'subida',humor:'ouro',
 montar(g){
  this.arq=camada(g,.3,estadio(['#3a3a3a','#fbf6ea','#c9372c','#e5b52f']));
  this.n1=camada(g,.5,neve(50,41,.8));
  const mid=camada(g,1);
  this.p=personagem({id:'h1',x:540,y:1230,s:1.4,...GALO,expr:'feliz',cabelo:'#1b1714'});
  this.q=personagem({id:'h2',x:250,y:1290,s:1.0,...GALO,expr:'gargalhada',cabelo:'#5a3b22',pele:PELE[1]});
  this.r=personagem({id:'h3',x:830,y:1290,s:1.0,...GALO,expr:'gargalhada',cabelo:'#1b1714',pele:PELE[2],flip:true});
  [this.q,this.r,this.p].forEach(p=>mid.appendChild(p.el));
  this.tc=camada(g,1.02,taca('tc5',0,0,1));
 },
 camera:[[0,540,1100,1.05,0],[3.9,540,1050,1.0,0],[5.35,540,980,1.15,0]],
 tick(l,t){
  const tc=t>=32.0, k=clamp((t-32.0)/.4,0,1);
  this.p.bracoD=tc?-160:-40; this.p.bracoE=tc?160:40; this.p.alvo=tc?'gargalhada':'feliz';
  [this.q,this.r].forEach((p,i)=>{p.pulo=salto(t+i,5,22);p.bracoD=-120;});
  $('tc5').setAttribute('transform',`translate(540,${880-this.p.pulo}) scale(${back(k)*1.2}) rotate(${Math.sin(t*5)*5})`);
  this.p.pulo=tc?salto(t,4,18):0;
  this.arq.querySelectorAll('.tor').forEach(n=>n.setAttribute('transform',`translate(0,${-Math.max(0,Math.sin(t*8+ +n.dataset.f*6))*14})`));
  neveTick(this.n1,t,1);
 }});

/* 6 · Alemanha volta à FIFA; seleção alemã sem jogos; Galo 3 x 1 Schalke */
cena({nome:'FIFA',ini:33.45,fim:43.4,trans:'whip',humor:'quente',
 montar(g){
  camada(g,.1,`<rect x="-400" y="-400" width="1880" height="2700" fill="#e8d6ae"/>`);
  this.jor=camada(g,.5,`<g id="jor"><rect class="ol" x="-330" y="-420" width="660" height="820" fill="#f6efdc"/><text x="0" y="-330" text-anchor="middle" font-family="GMCond" font-size="64" fill="#1b1714">DIE ZEITUNG · 1950</text><path d="M-300 -300 H300" stroke="#1b1714" stroke-width="6"/><text x="0" y="-200" text-anchor="middle" font-family="GMCond" font-size="96" fill="#1b1714">FIFA ACEITA</text><text x="0" y="-100" text-anchor="middle" font-family="GMCond" font-size="96" fill="#1b1714">A ALEMANHA</text><text x="0" y="-30" text-anchor="middle" font-family="GMCond" font-size="44" fill="#6d4a2a">SETEMBRO DE 1950</text>${[40,90,140,190,240,290,340].map(y=>`<rect x="-300" y="${y}" width="${y%100?600:420}" height="18" fill="#cfc4a8"/>`).join('')}</g>`);
  this.campo=camada(g,.7,gramado(1300,'#e9e4d6','#dcd6c6'));
  const mid=camada(g,1);
  this.gl=personagem({id:'f1',x:380,y:1330,s:1.15,...GALO,expr:'determinado',cabelo:'#1b1714',pele:PELE[1]});
  this.sc=personagem({id:'f2',x:760,y:1340,s:1.05,...BRANCO,expr:'surpresa',cabelo:'#c9a46a',flip:true});
  mid.appendChild(this.sc.el); mid.appendChild(this.gl.el);
  this.bola=camada(g,1.05,BOLA('b6'));
 },
 camera:[[0,540,700,1.25,0],[2.6,540,760,1.05,0],[6.4,540,900,1.0,0],[9.95,540,1100,1.05,0]],
 tick(l,t){
  const kj=clamp((t-33.6)/.45,0,1); $('jor').setAttribute('transform',`translate(540,${lerp(1500,820,ease(kj))}) rotate(${lerp(18,-3,ease(kj))}) scale(${t>39.9?lerp(1,.6,ease((t-39.9)/.5)):1})`);
  const ent=ease((t-40.0)/.5); some(this.gl,t>39.9); some(this.sc,t>39.9); mostra(this.bola,t>39.9);
  this.gl.x=lerp(-200,380,ent); this.sc.x=lerp(1300,760,ent);
  this.gl.alvo=t>42.5?'gargalhada':'determinado'; this.gl.bracoD=t>42.5?-130:0; this.gl.pulo=t>42.6?salto(t,5,20):0;
  this.sc.alvo=t>42.5?'triste':'surpresa';
  $('b6').setAttribute('transform',`translate(${this.gl.x+130},${1600-salto(t,5,40)}) rotate(${t*260})`);
 }});

/* 7 · Viena: o vagão desengatado e os goleiros correndo atrás */
cena({nome:'Trem',ini:43.4,fim:48.35,trans:'flash',humor:'frio',
 montar(g){
  camada(g,.1,`<rect x="-400" y="-400" width="1880" height="2700" fill="#c4c6c0"/>`);
  this.mont=camada(g,.25,`<g id="mont">${Array.from({length:8},(_,i)=>`<path class="ol" fill="#8f8a80" d="M${-400+i*360} 1050 L${-250+i*360} 760 L${-100+i*360} 1050Z"/><path class="ol" fill="#fffdf6" d="M${-292+i*360} 840 L${-250+i*360} 760 L${-208+i*360} 840 q-20 12 -42 0 q-20 12 -42 0Z"/>`).join('')}</g>`);
  this.n1=camada(g,.45,neve(50,51,.8));
  camada(g,.7,chaoNeve(1080)+`<rect x="-400" y="1250" width="1880" height="16" fill="#6d4a2a"/><rect x="-400" y="1290" width="1880" height="16" fill="#6d4a2a"/>`);
  this.tr=camada(g,.9,`<g id="trem">${[0,1,2].map(i=>`<g transform="translate(${-i*330},0)"><rect class="ol" x="-150" y="-200" width="300" height="190" rx="10" fill="${i?'#7a2a22':'#1b1714'}"/>${i?[-100,-20,60].map(x=>`<rect class="ol" x="${x}" y="-170" width="60" height="60" fill="#f6d58a"/>`).join(''):'<rect class="ol" x="40" y="-280" width="50" height="90" fill="#1b1714"/>'}<circle class="ol" cx="-90" cy="0" r="30" fill="#3a3a3a"/><circle class="ol" cx="90" cy="0" r="30" fill="#3a3a3a"/></g>`).join('')}</g><g id="vagao"><rect class="ol" x="-150" y="-200" width="300" height="190" rx="10" fill="#7a2a22"/><rect class="ol" x="-100" y="-170" width="60" height="60" fill="#f6d58a"/><rect class="ol" x="40" y="-170" width="60" height="60" fill="#f6d58a"/><circle class="ol" cx="-90" cy="0" r="30" fill="#3a3a3a"/><circle class="ol" cx="90" cy="0" r="30" fill="#3a3a3a"/></g><g id="fumaca">${[0,1,2,3].map(i=>`<circle class="fm" r="${30+i*12}" fill="#fffdf6" opacity=".8"/>`).join('')}</g>`);
  const mid=camada(g,1);
  this.k1=personagem({id:'t1',x:300,y:1300,s:.85,...GOLEIRO,expr:'medo',cabelo:'#1b1714'});
  this.k2=personagem({id:'t2',x:150,y:1310,s:.85,...GOLEIRO,expr:'medo',cabelo:'#5a3b22',pele:PELE[2]});
  mid.appendChild(this.k1.el); mid.appendChild(this.k2.el);
 },
 camera:[[0,540,1000,1.0,0],[3.4,540,1050,1.05,0],[4.95,460,1150,1.15,0]],
 tick(l,t){
  const sol=47.2, vx=t<sol?0:(t-sol);
  const tx=540+Math.sin(t*20)*2; $('trem').setAttribute('transform',`translate(${tx+lerp(0,900,ease(vx/1.1))},1240)`);
  const vagX=t<sol?tx-990:lerp(tx-990,tx-1150,ease(vx/1.1)); $('vagao').setAttribute('transform',`translate(${t<sol?tx-990:vagX},1240)`);
  $('mont').setAttribute('transform',`translate(${-((t*120)%360)},0)`);
  $('fumaca').querySelectorAll('.fm').forEach((c,i)=>{const k=((t*1.2)+i*.25)%1;c.setAttribute('cx',tx+lerp(0,900,ease(vx/1.1))+40-k*260);c.setAttribute('cy',960-k*220);c.setAttribute('opacity',(1-k)*.85);});
  const corre=t>sol+.2; some(this.k1,t>sol); some(this.k2,t>sol);
  [this.k1,this.k2].forEach((p,i)=>{p.x=lerp(i?20:120,i?380:520,ease((t-sol-.2)/1.0)); p.pulo=corre?salto(t+i,9,30):0; p.bracoD=corre?-100+Math.sin(t*18+i)*40:0; p.bracoE=corre?60-Math.sin(t*18+i)*40:0;});
  neveTick(this.n1,t,1);
 }});

/* 8 · Paris: −6 °C, Barbatana cai com hipotermia, e o Galo ganha */
cena({nome:'Paris',ini:48.35,fim:55.55,trans:'whip',humor:'frio2',
 montar(g){
  camada(g,.1,`<rect x="-400" y="-400" width="1880" height="2700" fill="#3c3540"/>`+Array.from({length:40},(_,i)=>`<circle cx="${(i*263)%1500-200}" cy="${(i*197)%800+100}" r="3" fill="#fffdf6" opacity=".7"/>`).join(''));
  camada(g,.25,`<g transform="translate(820,1000)"><path class="ol" fill="#5c4f4a" d="M-150 0 L-40 -520 L-20 -820 L0 -900 L20 -820 L40 -520 L150 0 H90 Q0 -120 -90 0Z"/><path d="M-90 -260 H90 M-50 -520 H50" stroke="#1b1714" stroke-width="10"/></g>`+arquibancada(780,4,['#3a3a3a','#c9372c','#fbf6ea'],.8));
  this.n1=camada(g,.45,neve(70,61,.8));
  camada(g,.7,chaoNeve(1050,'#ece8de'));
  const mid=camada(g,1);
  this.ba=personagem({id:'p1',x:420,y:1250,s:1.2,...GALO,expr:'medo',cabelo:'#1b1714',pele:PELE[2]});
  this.c2=personagem({id:'p2',x:820,y:1280,s:1.05,...GALO,expr:'surpresa',cabelo:'#5a3b22',flip:true});
  mid.appendChild(this.c2.el); mid.appendChild(this.ba.el);
  this.ter=camada(g,1.1,termometro('te8',900,1560,'−6 °C'));
  this.n2=camada(g,1.2,neve(40,62,1.5));
 },
 camera:[[0,540,1000,1.0,0],[2.7,420,1150,1.2,0],[5.6,540,1050,1.05,0],[7.2,540,1050,1.1,0]],
 tick(l,t){
  const kt=clamp((t-49.4)/.35,0,1); $('te8').setAttribute('transform',`translate(900,1560) scale(${back(kt)})`); $('te8').style.display=t<51.1?'':'none';
  $('te8-m').setAttribute('y',lerp(-200,30,ease((t-49.4)/1.2))); $('te8-m').setAttribute('height',lerp(250,30,ease((t-49.4)/1.2)));
  const cai=clamp((t-51.84)/.45,0,1), lev=clamp((t-54.0)/.5,0,1);
  this.ba.rot=lerp(0,-82,ease(cai))*(1-ease(lev)); this.ba.y=1250+lerp(0,150,ease(cai))*(1-ease(lev)); this.ba.x=420+Math.sin(t*40)*(t<51.8?5:0);
  this.ba.alvo=t>54.1?'gargalhada':'medo'; this.ba.bracoD=t>54.3?-130:-20;
  this.c2.alvo=t>54.1?'gargalhada':(t>51.9?'medo':'surpresa'); this.c2.bracoD=t>54.1?-130:-60; this.c2.pulo=t>54.3?salto(t,5,20):0;
  neveTick(this.n1,t,1); neveTick(this.n2,t,1);
 }});

/* 9 · Mapa: 10 jogos, 5 países e o Sarre; 5V 3E 2D; 250 mil */
const PONTOS=[['MUNIQUE',11.575,48.137],['HAMBURGO',9.993,53.551],['BREMEN',8.802,53.079],['GELSENKIRCHEN',7.086,51.517],['VIENA',16.373,48.208],['SAARBRÜCKEN',6.997,49.240],['BRUXELAS',4.352,50.850],['BRAUNSCHWEIG',10.521,52.269],['LUXEMBURGO',6.130,49.611],['PARIS',2.352,48.857]];
const ME=[[571.21,591.5],[498.87,245.79],[453.32,276.35],[384.57,375.63],[775.72,573.3],[377.1,521.52],[272.88,413.54],[520.69,327.75],[341.73,496.56],[180.77,534.73]].map(([x,y])=>[x*1.2,y*1.2+720]);
const NOME_EUR=[[34,12,'start'],[34,12,'start'],[-34,12,'end'],[-34,-14,'end'],[-34,12,'end'],[34,44,'start'],[-34,12,'end'],[34,12,'start'],[-34,-14,'end'],[-34,12,'end']];
cena({nome:'Mapa',ini:55.55,fim:68.12,trans:'subida',humor:'',
 montar(g){
  camada(g,.1,`<rect x="-400" y="-400" width="1880" height="2700" fill="#1b1714"/>`);
  camada(g,1,`<g transform="translate(0,720) scale(1.2)">${MAPA_EUR}</g>`
   +PONTOS.map((p,i)=>`<g id="mp${i}" transform="translate(${ME[i][0]},${ME[i][1]})"><circle class="ol" r="20" fill="#e5b52f"/><text y="9" text-anchor="middle" font-family="GMCond" font-size="24" fill="#1b1714">${i+1}</text><text x="${NOME_EUR[i][0]}" y="${NOME_EUR[i][1]}" text-anchor="${NOME_EUR[i][2]}" font-family="GMCond" font-size="30" fill="#fbf6ea" stroke="#171714" stroke-width="7" paint-order="stroke">${p[0]}</text></g>`).join('')
   +`<g id="sarre" transform="translate(${ME[5][0]},${ME[5][1]})"><circle r="58" fill="none" stroke="#fbf6ea" stroke-width="7" stroke-dasharray="14 10"/><text x="0" y="130" text-anchor="middle" font-family="GMCond" font-size="44" fill="#fbf6ea" stroke="#171714" stroke-width="8" paint-order="stroke">SARRE</text><text x="0" y="170" text-anchor="middle" font-family="GMCond" font-size="30" fill="#e5b52f" stroke="#171714" stroke-width="6" paint-order="stroke">1947 · 1956</text></g>`);
  this.cont=camada(g,1,[['5','VITÓRIAS','#e5b52f',61.04],['3','EMPATES','#fbf6ea',62.2],['2','DERROTAS','#8f8a80',63.36]].map(([n,tx,c,a],i)=>`<g id="ct${i}" data-a="${a}" transform="translate(${200+i*340},590)"><rect class="ol" x="-140" y="-130" width="280" height="250" rx="18" fill="#2a241c" stroke="${c}"/><text y="40" text-anchor="middle" font-family="GMCond" font-size="170" fill="${c}">${n}</text><text y="100" text-anchor="middle" font-family="GMCond" font-size="44" fill="#fbf6ea">${tx}</text></g>`).join(''));
 },
 camera:[[0,540,1150,1.08,0],[2.4,520,1250,1.15,0],[5.0,540,1150,1.05,0],[5.45,540,960,1.0,0],[12.57,540,960,1.0,0]],
 tick(l,t){
  PONTOS.forEach((p,i)=>{const k=clamp((t-55.6-i*.09)/.25,0,1);$('mp'+i).setAttribute('transform',`translate(${ME[i][0]},${ME[i][1]}) scale(${back(k)})`);});
  const ks=clamp((t-58.0)/.3,0,1); $('sarre').setAttribute('opacity',ks*(t<61?1:.35)); $('sarre').setAttribute('transform',`translate(${ME[5][0]},${ME[5][1]}) scale(${1+.08*Math.sin(t*6)})`);
  [0,1,2].forEach(i=>{const e=$('ct'+i),a=+e.dataset.a,k=clamp((t-a)/.35,0,1);e.setAttribute('opacity',k);e.setAttribute('transform',`translate(${200+i*340},${590+(1-back(k))*80})`);});
 }});

/* 10 · Volta a BH: carro de bombeiros, 50 mil nas ruas, Campeão do Gelo */
cena({nome:'BH',ini:68.12,fim:76.0,trans:'zoom',humor:'ouro',
 montar(g){
  camada(g,.1,`<rect x="-400" y="-400" width="1880" height="2700" fill="#f4b27a"/><circle class="ol" cx="820" cy="560" r="120" fill="#fff1c9"/>`);
  camada(g,.3,predios(1100,'#e9c98f',false,false));
  this.mult=camada(g,.55,arquibancada(1000,4,['#1b1714','#fbf6ea','#1b1714','#e5b52f'],1));
  camada(g,.7,`<rect x="-400" y="1240" width="1880" height="1200" fill="#8f8a80"/><path d="M-400 1500 H1480" stroke="#fbf6ea" stroke-width="12" stroke-dasharray="70 50"/>`);
  this.cam=camada(g,.85,`<g id="bomb"><rect class="ol" x="-330" y="-170" width="520" height="170" rx="14" fill="#c9372c"/><rect class="ol" x="190" y="-230" width="170" height="230" rx="14" fill="#c9372c"/><rect class="ol" x="220" y="-200" width="110" height="80" fill="#f6d58a"/><path d="M-320 -200 L170 -260" stroke="#e5b52f" stroke-width="14"/><circle class="ol" cx="-220" cy="10" r="48" fill="#3a3a3a"/><circle class="ol" cx="250" cy="10" r="48" fill="#3a3a3a"/><text x="-70" y="-60" text-anchor="middle" font-family="GMCond" font-size="54" fill="#fbf6ea">BOMBEIROS</text></g>`);
  const mid=camada(g,1);
  this.j=[0,1,2].map(i=>personagem({id:'bh'+i,x:0,y:0,s:.75,...GALO,expr:'gargalhada',cabelo:['#1b1714','#5a3b22','#1b1714'][i],pele:PELE[i]}));
  this.j.forEach(p=>mid.appendChild(p.el));
  this.conf=camada(g,1.1,Array.from({length:60},(_,i)=>`<rect class="pap" data-x="${(i*97)%1300-100}" data-v="${120+(i*37)%160}" data-f="${i}" width="18" height="30" fill="${['#e5b52f','#fbf6ea','#1b1714'][i%3]}"/>`).join(''));
 },
 camera:[[0,540,1100,1.05,0],[4.0,540,1050,1.0,0],[7.88,540,900,1.15,0]],
 tick(l,t){
  const bx=lerp(-300,560,ease(l/2.2)); $('bomb').setAttribute('transform',`translate(${bx},1330)`);
  this.j.forEach((p,i)=>{p.x=bx-220+i*170; p.y=1080-salto(t+i*.3,5,18); p.bracoD=-130+Math.sin(t*8+i)*14; p.bracoE=i===1?140:0;});
  this.mult.querySelectorAll('.tor').forEach(n=>n.setAttribute('transform',`translate(0,${-Math.max(0,Math.sin(t*9+ +n.dataset.f*6))*16})`));
  this.conf.querySelectorAll('.pap').forEach(p=>{const v=+p.dataset.v,f=+p.dataset.f;p.setAttribute('transform',`translate(${+p.dataset.x+Math.sin(t*2+f)*30},${((t*v+f*53)%2100)-150}) rotate(${t*200+f*40})`);});
 }});

const FIM=76.0;
