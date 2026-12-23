/* HUD do episódio 4: placar, cartões, painéis ANTES / DEPOIS e o resumo final */
const GOLS=[[G1,'1 x 0','★ AMAURI HORTA 42\'','ouro'],[G2,'1 x 1','PELÉ 50\'','tinta'],[G3,'2 x 1','★ DARIO 65\'','ouro']];
/* cartões: [texto, classe, topo, início, fim] */
const CARDS=[['TRICAMPEÃ DO MUNDO','ouro',470,0.9,2.45],['PERDEU PARA O GALO','tinta',470,2.6,3.95],
 ['AGOSTO DE 1969','ouro',470,4.1,6.9],['TÉCNICO: JOÃO SALDANHA','tinta',470,7.2,9.4],
 ['PELÉ','ouro',520,15.84,16.4],['TOSTÃO','ouro',520,16.44,17.08],['GÉRSON','ouro',520,17.12,17.68],['JAIRZINHO','ouro',520,17.72,18.7],['NINGUÉM SEGURAVA','tinta',520,18.77,20.0],
 ['3 DIAS DEPOIS','ouro',470,20.2,22.9],['03/09/1969: GALO 2 x 1 BRASIL','ouro',640,32.2,34.1],
 ['O QUE VEIO DEPOIS','tinta',470,34.3,37.2],['9 MESES DEPOIS','ouro',470,37.36,38.85],['MÉXICO, 1970','ouro',470,38.92,40.4],
 ['TRICAMPEÃ DO MUNDO','ouro',470,45.85,47.0],['A MAIOR DE TODOS OS TEMPOS?','tinta',470,47.0,49.85]];
const CEL=CARDS.map(c=>{const e=document.createElement('div');e.className='card '+c[1];e.style.top=c[2]+'px';e.textContent=c[0];$('stage').insertBefore(e,$('leg'));return e;});
{const st=document.createElement('style');st.textContent=`
.painel{position:absolute;left:50%;top:400px;width:800px;transform:translate(-50%,30px);opacity:0;z-index:7;background:var(--tinta);border:5px solid var(--ouro);border-radius:18px;box-shadow:10px 10px 0 #1b1714;color:var(--papel);padding:22px 34px;box-sizing:border-box}
.painel .ph{font-size:40px;letter-spacing:4px;color:var(--ouro);text-align:center;border-bottom:4px solid var(--ouro);padding-bottom:10px;margin-bottom:10px}
.painel .pr{display:flex;justify-content:space-between;font-size:50px;line-height:1.18;letter-spacing:1px;opacity:0}
.painel .pr b{color:var(--ouro2);font-weight:700}
.painel .pt{margin-top:12px;background:var(--ouro);color:#1b1714;text-align:center;font-size:44px;white-space:nowrap;letter-spacing:2px;border-radius:10px;padding:6px 0;opacity:0}
.painel .selo{position:absolute;right:-30px;top:-44px;background:#c9372c;color:#fbf6ea;border:5px solid #1b1714;font-size:58px;letter-spacing:3px;padding:6px 22px;transform:rotate(-8deg);opacity:0}
.resumo{position:absolute;left:50%;width:940px;transform:translate(-50%,30px);opacity:0;z-index:7;border:5px solid #1b1714;border-radius:18px;box-shadow:10px 10px 0 #000;padding:16px 30px;box-sizing:border-box;text-align:center}
.resumo .k{font-size:36px;letter-spacing:8px}
.resumo .v{font-size:50px;white-space:nowrap;letter-spacing:1px;line-height:1.1}
.resumo.cinza{background:#efe2bd;color:#1b1714}
.resumo.ouro{background:var(--ouro2);color:#1b1714;border-color:#1b1714}
#placar .g{background:#fbf6ea!important}
`;document.head.appendChild(st);}
const ELIM=[['2 x 0','COLÔMBIA'],['5 x 0','VENEZUELA'],['3 x 0','PARAGUAI'],['6 x 2','COLÔMBIA'],['6 x 0','VENEZUELA'],['1 x 0','PARAGUAI']];
const COPA=[['4 x 1','TCHECOSLOVÁQUIA'],['1 x 0','INGLATERRA'],['3 x 2','ROMÊNIA'],['4 x 2','PERU'],['3 x 1','URUGUAI'],['4 x 1','ITÁLIA']];
function painel(id,tit,linhas,tot,selo){const e=document.createElement('div');e.className='painel';e.id=id;
 e.innerHTML=`<div class="ph">${tit}</div>${linhas.map(([p,a])=>`<div class="pr"><span>BRASIL <b>${p}</b></span><span>${a}</span></div>`).join('')}<div class="pt">${tot}</div>${selo?`<div class="selo">${selo}</div>`:''}`;
 $('stage').insertBefore(e,$('leg'));return e;}
const PA=painel('pAntes','ANTES · ELIMINATÓRIAS 1969',ELIM,'6 JOGOS · 6 VITÓRIAS · 23 x 2');
const PD=painel('pDepois','DEPOIS · COPA DO MUNDO 1970',COPA,'6 JOGOS · 6 VITÓRIAS · 19 GOLS','TRICAMPEÃ');
function resumo(cls,k,v,top){const e=document.createElement('div');e.className='resumo '+cls;e.style.top=top+'px';e.innerHTML=`<div class="k">${k}</div><div class="v">${v}</div>`;$('stage').insertBefore(e,$('leg'));return e;}
const RA=resumo('cinza','ANTES','ELIMINATÓRIAS 69 · 6 EM 6 · 23 x 2',420), RM=resumo('ouro','NO CAMINHO','03/09/1969 · GALO 2 x 1 BRASIL',650), RD=resumo('cinza','DEPOIS','COPA 70 · 6 EM 6 · TRICAMPEÃ',880);
function janela(t,a,b,d){ return Math.min(ease((t-a)/d), ease((b-t)/d)); }
function mostraPainel(P,t,a,b,r0,dr,tt,ts){const k=janela(t,a,b,.3);P.style.opacity=k;P.style.transform=`translate(-50%,${(1-k)*30}px) rotate(${lerp(3,-1.5,ease(k))}deg)`;
 P.querySelectorAll('.pr').forEach((e,i)=>{const kk=clamp((t-r0-i*dr)/.22,0,1);e.style.opacity=kk;e.style.transform=`translateX(${(1-easeOut(kk))*-60}px)`;});
 const kt=clamp((t-tt)/.3,0,1),T=P.querySelector('.pt');T.style.opacity=kt;T.style.transform=`scale(${1+.25*Math.sin(kt*Math.PI)})`;
 const S=P.querySelector('.selo'); if(S){const ks=clamp((t-ts)/.25,0,1);S.style.opacity=ks;S.style.transform=`rotate(-8deg) scale(${lerp(2.2,1,easeOut(ks))})`;}}
function hud(t){
  const kp=janela(t,27.3,34.15,.3), P=$('placar'); P.style.opacity=kp; P.style.transform=`translateX(-50%) translateY(${(1-kp)*-30}px)`;
  const ti=P.querySelector('.i'); ti.style.background='#f1c40f';
  let txt='0 x 0', ult=null; GOLS.forEach(g=>{ if(t>=g[0]){ txt=g[1]; ult=g; } });
  const n=$('pn'); if(n.textContent!==txt) n.textContent=txt;
  const kb=ult? clamp((t-ult[0])/.7,0,1):1; n.style.transform=`scale(${1+.35*Math.sin(kb*Math.PI)})`; n.style.color=kb<1?'#e5b52f':'';
  if(ult&&t-ult[0]<.05) tremida=1;
  [2.48,12.76,44.4,55.32].forEach(x=>{if(t>=x&&t-x<.05)tremida=.8;});
  const card=(el,a,b,rot)=>{ const k=janela(t,a,b,.22); el.style.opacity=k; el.style.transform=`translate(-50%,${(1-k)*24}px) rotate(${rot}deg) scale(${.82+.18*back(k)})`; };
  const g=GOLS.find(g=>t>=g[0]&&t<g[0]+1.4), c=$('cGol');
  if(g&&t<FESTA){ if(c.textContent!==g[2]) c.textContent=g[2]; c.className='card '+g[3]; card(c,g[0],Math.min(g[0]+1.4,FESTA),-2.5); } else c.style.opacity=0;
  CARDS.forEach((cc,i)=>card(CEL[i],cc[3],cc[4],i%2?-2:2));
  card($('cPub'),25.1,27.1,-2.5);
  const ki=janela(t,22.95,25.0,.35), I=$('ingresso'); I.style.opacity=ki; I.style.transform=`translate(-50%,${(1-ki)*40}px) rotate(${lerp(4,-3,ease(ki))}deg)`;
  mostraPainel(PA,t,9.55,15.7,10.72,.25,12.76,99);
  mostraPainel(PD,t,40.5,45.8,41.12,.22,42.48,44.4);
  const rs=(el,a,dim)=>{const k=clamp((t-a)/.35,0,1);el.style.opacity=k*(dim?lerp(1,.55,clamp((t-55.32)/.4,0,1)):1);el.style.transform=`translate(-50%,${(1-easeOut(k))*30}px) scale(${dim?1:.85+.15*back(k)+.06*Math.sin(clamp((t-a)/.6,0,1)*Math.PI)})`;};
  if(t>=49.9&&t<FIM){rs(RA,49.92,true);rs(RD,52.16,true);rs(RM,55.32,false);} else [RA,RD,RM].forEach(e=>e.style.opacity=0);
  const kf=clamp((t-FIM)/.45,0,1); $('fim').style.opacity=kf;
}
