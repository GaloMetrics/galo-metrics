/* placares: [início, fim, adversário, cor, [[t,'a x b'],...]] */
const PLAC=[[13.0,15.8,'FLOR','#3f8f4a',[...CHUTES.map((g,i)=>[g,(i+1)+' x 0']),[14.24,'8 x 1']]],
 [16.4,21.1,'AMERICA','#c9372c',[[18.56,'1 x 0'],[18.92,'2 x 0'],[19.28,'3 x 0']]],
 [21.1,23.95,'AMERICA','#c9372c',[[21.1,'3 x 0'],[21.3,'3 x 2'],[21.6,'4 x 3'],[21.95,'5 x 5'],[22.84,'5 x 6']]]];
/* cartões: [texto, classe, topo, início, fim] */
const CARDS=[['RIO DE JANEIRO, 1937','ouro',345,4.3,8.5],['TORNEIO ABERTO','tinta',455,6.8,8.6],['PROFISSIONAL','ouro',480,9.15,10.15],['AMADOR','ouro',480,10.3,11.15],['TIME DA MARINHA','ouro',480,11.4,12.7],
 ['★ DUDA 3 · GUARÁ 2','ouro',500,14.5,15.75],['3 GOLS EM 23 MINUTOS','ouro',1400,19.5,21.0],['PRORROGAÇÃO','tinta',500,22.75,23.9],
 ['GALO 2 x 0 CARBONÍFERA','ouro',400,27.95,29.0],['GALO 3 x 1 BARROSO','ouro',400,29.3,30.3],['ENTRE OS 6 FINALISTAS','tinta',314,30.6,31.9],
 ['PRÓXIMO: FLUMINENSE','tinta',380,36.9,39.7],['JOGO NÃO REALIZADO','ouro',700,40.1,41.35],['1937: AS LIGAS SE UNEM','tinta',380,43.5,47.2],
 ['GOL DO GUARÁ NOS DOIS JOGOS','ouro',400,26.3,27.7],['4 TIMES EMPATADOS','tinta',314,49.2,54.5]];
const CEL=CARDS.map(c=>{const e=document.createElement('div');e.className='card '+c[1];e.style.top=c[2]+'px';e.textContent=c[0];$('stage').insertBefore(e,$('leg'));return e;});
function janela(t,a,b,d){ return Math.min(ease((t-a)/d), ease((b-t)/d)); }
function hud(t){
  const P=$('placar'),s=PLAC.find(p=>t>=p[0]&&t<p[1]);
  if(s){ const k=s[0]===21.1?1:janela(t,s[0],s[1]+(s[1]===21.1?1:0),.25);P.style.opacity=k;P.style.transform=`translateX(-50%) translateY(${(1-k)*-30}px)`;
   const a=P.querySelector('.i');a.textContent=s[2];a.style.background=s[3];a.style.color='#fbf6ea';
   let u=null;s[4].forEach(g=>{if(t>=g[0])u=g;});const n=$('pn');n.textContent=u?u[1]:'0 x 0';
   const kb=u?clamp((t-u[0])/.5,0,1):1;n.style.transform=`scale(${1+.35*Math.sin(kb*Math.PI)})`;n.style.color=kb<1?'#e5b52f':'';
   if(u&&t-u[0]<.05)tremida=.7; } else P.style.opacity=0;
  [2.75,27.95,29.28,45.88].forEach(x=>{if(t>=x&&t-x<.05)tremida=1;});
  CARDS.forEach((c,i)=>{const k=janela(t,c[3],c[4],.22),e=CEL[i];e.style.opacity=k;e.style.transform=`translate(-50%,${(1-k)*24}px) rotate(${i%2?-2:2}deg) scale(${.82+.18*back(k)})`;});
  $('fim').style.opacity=clamp((t-FIM)/.35,0,1);
}
