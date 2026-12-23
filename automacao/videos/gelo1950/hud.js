/* placares: [início, fim, adversário, cor de fundo, cor do texto, [[t,'a x b'],...]] */
const PLAC=[[22.9,28.0,'1860','#f3efe6','#1b1714',[[23.16,'1 x 0'],[23.44,'2 x 1'],[23.68,'3 x 2'],[23.84,'4 x 3']]],
 [28.6,31.9,'HAMBURGO','#f3efe6','#c9372c',[[29.0,'1 x 0'],[29.2,'2 x 0'],[29.4,'3 x 0'],[29.6,'4 x 0']]],
 [41.6,43.4,'SCHALKE','#f3efe6','#1b1714',[[42.56,'3 x 1']]],
 [54.1,55.55,'STADE FRANÇAIS','#c9372c','#fbf6ea',[[54.64,'2 x 1']]]];
/* cartões: [texto, classe, topo, início, fim] */
const CARDS=[['1950','ouro',470,0.24,4.5],['EUROPA DO PÓS-GUERRA','tinta',580,3.0,5.2],['CAMPEÃO DO GELO','ouro',500,6.4,8.05],
 ['2 DIAS DE AVIÃO','tinta',360,8.4,13.3],['PRIMEIRA NEVE DA VIDA','ouro',840,14.6,15.85],['SEM ROUPA DE FRIO','tinta',840,16.9,18.25],['AGASALHOS NA CIDADE','ouro',840,18.6,20.3],
 ['ESTREIA · MUNIQUE','tinta',500,20.5,22.8],['40 MIL ALEMÃES','ouro',1380,26.3,28.0],['TORNEIO DE INVERNO','ouro',500,32.1,33.4],
 ['SELEÇÃO ALEMÃ: 0 JOGOS','tinta',1420,36.6,39.9],['GELSENKIRCHEN','ouro',500,40.1,41.5],
 ['VIENA','ouro',380,43.6,45.4],['KAFUNGA E MÃO DE ONÇA','tinta',500,45.5,48.2],
 ['PARIS · PARC DES PRINCES','tinta',360,48.6,51.1],['BARBATANA: HIPOTERMIA','ouro',500,51.3,53.9],
 ['10 JOGOS','ouro',360,55.6,60.9],['5 PAÍSES + O SARRE','tinta',470,56.8,60.9],['250 MIL TORCEDORES','ouro',1000,64.64,68.0],
 ['50 MIL NAS RUAS DE BH','ouro',460,69.0,73.9],['CAMPEÃO DO GELO','ouro',600,74.3,76.0]];
const CEL=CARDS.map(c=>{const e=document.createElement('div');e.className='card '+c[1];e.style.top=c[2]+'px';e.textContent=c[0];$('stage').insertBefore(e,$('leg'));return e;});
CEL[CEL.length-1].style.fontSize='96px';
function janela(t,a,b,d){ return Math.min(ease((t-a)/d), ease((b-t)/d)); }
function hud(t){
  const P=$('placar'),s=PLAC.find(p=>t>=p[0]&&t<p[1]);
  if(s){ const k=janela(t,s[0],s[1],.25);P.style.opacity=k;P.style.transform=`translateX(-50%) translateY(${(1-k)*-30}px)`;
   const a=P.querySelector('.i');a.textContent=s[2];a.style.background=s[3];a.style.color=s[4];
   let u=null;s[5].forEach(g=>{if(t>=g[0])u=g;});const n=$('pn');n.textContent=u?u[1]:'0 x 0';
   const kb=u?clamp((t-u[0])/.45,0,1):1;n.style.transform=`scale(${1+.35*Math.sin(kb*Math.PI)})`;n.style.color=kb<1?'#e5b52f':'';
   if(u&&t-u[0]<.05)tremida=.7; } else P.style.opacity=0;
  [6.4,18.3,32.0,47.2,51.84,74.36].forEach(x=>{if(t>=x&&t-x<.05)tremida=1;});
  CARDS.forEach((c,i)=>{const k=janela(t,c[3],c[4],.22),e=CEL[i];e.style.opacity=k;e.style.transform=`translate(-50%,${(1-k)*24}px) rotate(${i%2?-2:2}deg) scale(${.82+.18*back(k)})`;});
  $('fim').style.opacity=clamp((t-FIM)/.35,0,1);
}
