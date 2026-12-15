#!/usr/bin/env python3
"""Lote 131 (15/12/2026, áudio do Edigar sobre o deck da Magda, que é COMBO: precisa virar anão pra fazer Tesouro).
- V131a: Springleaf Drum e afins ("{T}, Tap an untapped creature you control: Add ...") davam mana sem virar criatura
  nenhuma (xManaTx lia como fonte de mana comum). Agora saem da mana automática e ganham botão no menu
  "💧 Virar + virar uma criatura sua" que pede a criatura (pode ser com enjoo), vira as duas e põe a mana.
  Virar o anão assim dispara a Magda (lote 130).
- V131b: Station não existia. Carta com Station ganha "⚡ Station" no menu: só como feitiço, vira OUTRA criatura sua
  desvirada e põe marcadores de carga = poder dela. A habilidade "N+ | ..." (Forge: S Continuous Station$ N
  AddAbility) entra nas habilidades e só ativa com N marcadores de carga (Kavaron, Memorial World 12+).
Reaplicável (marca V131a/V131b)."""
import sys

AJ = r"""/*V131a mana que vira criatura (Springleaf Drum)*/
function xDrumCores(c){const m=xNorm(xInfo(c).tx||'',c.n).match(/^\{T\}, Tap an untapped creature you control: Add ([^\n]+)$/im);if(!m)return null;if(/any (one )?colou?r/i.test(m[1]))return ['W','U','B','R','G'];const L=(m[1].match(/\{[WUBRGC]\}/g)||[]).map(x=>x[1]);return L.length?L:null;}
async function xDrumUsa(c,y){const e=X.eu;if(c.tap)return;const L=e.campo.filter(q=>q!==c&&!q.tap&&xCri(q));if(!L.length)return xAv(`${c.n}: você precisa de uma criatura desvirada pra virar.`);
  let q=null;if(XBOT||L.length===1)q=L.slice().sort((a,b)=>(/Dwarf/.test(xInfo(b).tipo)-/Dwarf/.test(xInfo(a).tipo))||(xPT(a).p-xPT(b).p))[0];else{const k=await xEscolhe(`${c.n}: qual criatura sua você vira pra pagar?`,L.map(x=>({c:x,lado:'Seu'})));q=L.find(x=>x.k===k)||null;}
  if(!q||c.tap||q.tap)return;c.tap=1;q.tap=1;e.pool[y]=(e.pool[y]||0)+1;xLog(`virou ${c.n} e ${q.n}: +{${y}}`);xSobe();xPintaEu();}
/*V131b Station*/
function xStation(c){return /^Station$/m.test(String(xInfo(c).tx||''))||((fgDe(c)||{}).K||[]).some(k=>/^Station\b/.test(k));}
async function xStationUsa(c){const e=X.eu;const er=xPode({inst:0});if(er)return xAv(er);const L=e.campo.filter(q=>q!==c&&!q.tap&&xCri(q));if(!L.length)return xAv(`${c.n}: Station precisa de outra criatura sua desvirada.`);
  let q=null;if(XBOT||L.length===1)q=L.slice().sort((a,b)=>xPT(b).p-xPT(a).p)[0];else{const k=await xEscolhe(`${c.n}: Station: qual criatura você vira? (marcadores de carga = poder dela)`,L.map(x=>({c:x,lado:'Seu'})));q=L.find(x=>x.k===k)||null;}
  if(!q||q.tap)return;const n=Math.max(0,xPT(q).p||0);q.tap=1;c.mk=Object.assign({},c.mk||{});c.mk.charge=(c.mk.charge||0)+n;xLog(`${c.n}: Station virando ${q.n}, +${n} marcador(es) de carga (total ${c.mk.charge})`);xSobe();xPintaEu();}
"""

R = [
 # Drum fora da mana automática
 ("/* E22 aspas */if(cu.includes('\"'))continue;", "/* E22 aspas */if(cu.includes('\"'))continue;/*V131a*/if(/tap an untapped creature/i.test(cu))continue;"),
 # botões no menu
 ("{const fl=!c.tap&&!xManaC(c)&&xFontF(c);if(fl)o.push(['flt',",
  "/*V131a*/if(z==='campo'&&!c.tap&&e.campo.includes(c)){const dc=xDrumCores(c);if(dc)dc.forEach(y=>o.push(['drum:'+y,'💧 Virar + virar uma criatura sua: '+xSym('{'+y+'}')]));if(xStation(c))o.push(['stn','⚡ Station: virar outra criatura (carga = poder)']);}"
  "{const fl=!c.tap&&!xManaC(c)&&xFontF(c);if(fl)o.push(['flt',"),
 ("  if(op.startsWith('mn:')){/* F19 F20 virando na mão */",
  "  /*V131a*/if(op.startsWith('drum:'))return xDrumUsa(c,op.slice(5));/*V131b*/if(op==='stn')return xStationUsa(c);\n  if(op.startsWith('mn:')){/* F19 F20 virando na mão */"),
 # habilidade N+ do Station
 ("  return l;}\nfunction fgHabsCem(",
  "  /*V131b*/if(s0)for(const st of s0.S||[]){const p=fgPP(st).d;if(p.Mode!=='Continuous'||!p.Station||!p.AddAbility)continue;for(const ab of String(p.AddAbility).split(/[&,]/).map(x=>x.trim())){const q=fgPP((s0.sv||{})[ab]||'');if(q.k!=='AB'||q.api==='Mana')continue;const cu=fgCusto(q.d.Cost);l.push({cu:cu.rot,tx:`${p.Station}+ (Station): `+fgDescr(q.d,s0.sv).replace(/CARDNAME|NICKNAME/g,nm),t:cu.t,sac:cu.sac,mana:cu.mana,stn:+p.Station,fg:{j:1000+l.length,d:q.d,cu,sv:s0.sv||{}}});}}\n  return l;}\nfunction fgHabsCem("),
 ("function fgPodeHab(c,hb){const g=hb.fg;if(!g)return '';",
  "function fgPodeHab(c,hb){const g=hb.fg;if(!g)return '';/*V131b*/if(hb.stn&&(((c.mk||{}).charge)||0)<hb.stn)return `Precisa de ${hb.stn} marcadores de carga (Station: tem ${((c.mk||{}).charge)||0}).`;"),
 ("async function xAcao(z,k,op){", AJ + "async function xAcao(z,k,op){"),
 # V131c análise (mesa-js): mulligan London de verdade
 ("    let mao=lib.slice(0,7);\n    if(nL(mao)<2||nL(mao)>5){lib=D.base.slice();emb(lib,R);mao=lib.slice(0,7);}\n    lib=lib.slice(7);",
  "    let mao=lib.slice(0,7);\n    /*V131c mulligan London: até 2 trocas (1ª grátis com 3+ jogadores); guarda 2-5 terrenos com jogada barata*/\n"
  "    const barM=v=>v.filter(i=>!M[i].land&&((M[i].g||0)+(M[i].c||0)<=3||M[i].mana||M[i].ramp)).length;\n"
  "    const ruimM=(v,u)=>{const n=nL(v);if(n<2||n>5)return true;if(u)return false;return barM(v)===0||(n===2&&barM(v)<2);};\n"
  "    let mu=0;while(mu<2&&ruimM(mao,mu)){mu++;lib=D.base.slice();emb(lib,R);mao=lib.slice(0,7);}\n    lib=lib.slice(7);\n"
  "    {const q=Math.max(0,Ds.length>2?mu-1:mu);for(let j=0;j<q;j++){const mt=nL(mao)>3;let b=-1,bv=-1;mao.forEach((i,ix)=>{if(!!M[i].land!==mt)return;const v=mt?1:(M[i].g||0)+(M[i].c||0);if(v>bv){bv=v;b=ix;}});if(b<0)b=mao.length-1;lib.unshift(mao.splice(b,1)[0]);}\n"
  "     if(mu)diz(k,'compra',`${NOM[k]} fez mulligan${mu>1?' 2 vezes':''}${q?` e pôs ${q} no fundo`:''}`);}"),
 # V131d simulação curta (engine jogo)
 ("  if(nL()<2||nL()>5){d=base.slice();emb(d,R);h=d.slice(0,7);d=d.slice(7);}",
  "  /*V131d*/{const bar=()=>h.filter(x=>!L(x)&&(M[x].g+M[x].c<=3||M[x].mana||M[x].ramp)).length,ruim=u=>{const n=nL();if(n<2||n>5)return true;if(u)return false;return bar()===0||(n===2&&bar()<2);};\n"
  "   let mu=0;while(mu<2&&ruim(mu)){mu++;d=base.slice();emb(d,R);h=d.slice(0,7);d=d.slice(7);}\n"
  "   for(let j=0;j<mu-1;j++){const mt=nL()>3;let b=-1,bv=-1;h.forEach((x,ix)=>{if(!!L(x)!==mt)return;const v=mt?1:M[x].g+M[x].c;if(v>bv){bv=v;b=ix;}});if(b<0)b=h.length-1;d.unshift(h.splice(b,1)[0]);}}"),
 # V131e bot do X1
 ("for(let i=0;i<2&&(nt()<2||nt()>5);i++)xBotao('mull');",
  "/*V131e*/const brt=()=>e.mao.filter(c=>!xInfo(c).land&&xMVc(c)<=3).length;for(let i=0;i<2&&(nt()<2||nt()>5||(i===0&&(brt()===0||(nt()===2&&brt()<2))));i++)xBotao('mull');"),
 # V131f análise: "Sacrifice five Treasures: search your library for an artifact or Dragon card, put it onto the battlefield" (Magda)
 ("{const g=low.match(/whenever an? ([a-z]+) you control becomes tapped, create a treasure/);if(g)m.tapTes=g[1];}",
  "{const g=low.match(/whenever an? ([a-z]+) you control becomes tapped, create a treasure/);if(g)m.tapTes=g[1];}"
  "/*V131f*/{const g=low.match(/sacrifice (\\w+) treasures: search your library for an? ([a-z ]+?) card, put (?:that card|it) onto the battlefield/);if(g){const w=g[2];m.sacTes={n:n_(g[1]),t:((/artifact/.test(w)?'a':'')+(/dragon/.test(w)?'d':'')+(/creature/.test(w)?'c':''))||'*'};}}"),
 ("[/search your library/i,m=>m.ramp||m.tut],", "[/search your library/i,m=>m.ramp||m.tut||m.sacTes],"),
 # V131g tema Combo no conceito do deck (Trocas): peça de combo conhecido (COMBOS) ou carta que desvira (fecha laço)
 (" ['Tesouros','t',/tesouro|treasure/i,m=>/treasure/i.test(m.txt||'')],\n];",
  " ['Tesouros','t',/tesouro|treasure/i,m=>/treasure/i.test(m.txt||'')],\n /*V131g*/['Combo','t',/\\bcombos?\\b|infinit|la[cç]o/i,m=>(typeof COMBOS!=='undefined'&&COMBOS.some(c=>c.includes(m.nome)||c.includes(m.frente)))||/\\buntap (?:target|another|up to|all|each|two|it)\\b/i.test(m.txt||'')],\n];"),
 ("const CLAUSULAS=[\n", "const CLAUSULAS=[\n /*V131f*/[/whenever an? \\w+ you control becomes tapped, create a treasure/i,m=>m.tapTes],[/^other \\w+ you control get \\+\\d+\\/\\+\\d+\\.?$/i,m=>m.anthT],\n"),
 ("const t=tt.t;if(t!=='*'&&!((t.includes('a')&&c.a)||(t.includes('c')&&c.cri)||(t.includes('e')&&c.ench)||(t.includes('i')&&c.sp)))continue;",
  "const t=tt.t;if(t!=='*'&&!((t.includes('a')&&c.a)||(t.includes('c')&&c.cri)||(t.includes('e')&&c.ench)||(t.includes('i')&&c.sp)||(t.includes('d')&&/Dragon/.test(c.tl||''))))continue;/*V131f*/if(tt.campo&&c.sp)continue;"),
 ("    if(!p.vivo)return;\n    /* terreno: o que da a cor que falta na mao */",
  "    if(!p.vivo)return;\n    /*V131f*/for(const x of p.perm.slice()){if(x.tok)continue;const st=p.M[x.i].sacTes;if(!st)continue;let g=3;while(g-->0&&p.tes>=st.n){const n0=p.perm.length;p.tes-=st.n;diz(p.k,'tutor',`${nomeC(p,x.i)}: sacrifica ${st.n} Tesouros`);tutor(p,{t:st.t,campo:true});if(p.perm.length===n0){p.tes+=st.n;break;}}}\n    /* terreno: o que da a cor que falta na mao */"),
 ("  for(const p of o.slice())for(const ab of String((p.d||{}).Abilities||'')",
  "  /*V131b*/for(const st of s.S||[]){const p=fgPP(st).d;if(p.Mode!=='Continuous'||!p.Station||!p.AddAbility)continue;for(const ab of String(p.AddAbility).split(/[&,]/).map(x=>x.trim())){const q=fgPP((s.sv||{})[ab]||'');if(q.k==='AB'&&q.api&&q.api!=='Mana')o.push({tipo:'AB',d:q.d,api:q.api,desc:fgDescr(q.d,s.sv)});}}\n  for(const p of o.slice())for(const ab of String((p.d||{}).Abilities||'')"),
]

def aplica(s):
    if '/*V131a*/' in s: return s, 'já estava'
    for a, b in R:
        assert s.count(a) == 1, (s.count(a), a[:90])
        s = s.replace(a, b)
    return s, 'ok'

if __name__ == '__main__':
    p = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
    s = open(p, encoding='utf-8').read(); s, r = aplica(s)
    open(p, 'w', encoding='utf-8').write(s); print('131', r)
