#!/usr/bin/env python3
"""Lote 15 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck.
BN: copiar cada permanente seu que passa no filtro (Second Harvest).
BO: cavar até não-terreno, exilar e suspender com N marcadores de tempo (Kang Prime).
BP: permanentes dos oponentes perdem palavras-chave até o fim do turno (Shadowspear).
BQ: ficha Mutagênico ({1},{T}, sacrifica: +1/+1 em criatura alvo, velocidade de feitiço) (Raphael, Shellshock).
BR: sacrificar até N do tipo; cada oponente sacrifica o mesmo tanto de criaturas (Ravenous Rotbelly).
BS: "pode conjurar criatura do cemitério neste turno" (Chainer): e.cemCri + botão no cemitério.
Reaplicável. Uso: python3 -I patch_x1_54.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_53.py."""
import sys
P = [
 ("/*BN1*/", "const df=d.Defined||'';if(!al&&!d.__m&&df!=='Self'&&!d.Choices&&", "{const mv=String(d.Defined||'').match(/^Valid (.+YouCtrl.*)$/);if(mv&&!al&&!d.Choices&&!d.AddKeywords&&!d.AtEOT&&d.SetPower==null&&!d.AddTypes&&!d.PumpKeywords&&!d.TokenTapped&&fgSpecOk(mv[1],ctx)/*BN1*/){const n=d.NumCopies?N('NumCopies'):1;if(typeof n==='number')return [{op:'copiaTodas',v:mv[1],n}];}}const df=d.Defined||'';if(!al&&!d.__m&&df!=='Self'&&!d.Choices&&"),
 ("/*BN2*/", "case 'copiaP':{if(s.imp&&!s.__e)", "case 'copiaTodas':{/*BN2*/const L=e.campo.filter(c=>{try{return fgValid(c,s.v,{eu:me,src:it.k||'',sv:{}});}catch(er){return false;}});for(const c of L)for(let i=0;i<Math.max(1,+n||1);i++)xCopiaF(c,{});feito.push(`criou ${L.length*Math.max(1,+n||1)} cópia(s)`);break;}\n      case 'copiaP':{if(s.imp&&!s.__e)"),
 ("/*BO1*/", "case 'DigUntil':{", "case 'DigUntil':{if(!al&&!d.Defined&&d.Valid==='Card.nonLand'&&d.FoundDestination==='Exile'&&d.RevealedDestination==='Exile'&&d.RememberFound&&d.SubAbility/*BO1*/){const sv=ctx.sv||{},a=fgPP(sv[d.SubAbility]||''),b=fgPP(sv[a.d.SubAbility]||'');if(a.api==='PutCounter'&&a.d.Defined==='Remembered'&&a.d.CounterType==='TIME'&&/^\\d+$/.test(a.d.CounterNum||'')&&b.api==='Pump'&&/^Remembered/.test(b.d.Defined||'')&&b.d.KW==='Suspend'&&b.d.PumpZone==='Exile'){ctx.pula=[...(Array.isArray(ctx.pula)?ctx.pula:ctx.pula?[ctx.pula]:[]),d.SubAbility,a.d.SubAbility];return [{op:'cavaSusp',n:+a.d.CounterNum}];}}"),
 ("/*BO2*/", "case 'copiaTodas':{", "case 'cavaSusp':{/*BO2*/let f=null,q=0;while(e.bib.length){const c=e.bib.shift();e.exi.push(c);q++;if(!xInfo(c).land){f=c;break;}}if(f){f.susp=1;f.tm=(f.tm||0)+(+n||0);}feito.push(f?`exilou ${q}, ${f.n} ficou suspensa com ${n} marcador(es) de tempo`:`exilou ${q}, nenhuma não-terreno`);break;}\n      case 'copiaTodas':{"),
 ("/*BP1*/", "if(!/YouCtrl/.test(v)||!fgSpecOk(v,ctx))return nao('quais permanentes');", "if(/*BP1*/(v==='Permanent.OppCtrl'||v==='Creature.OppCtrl')&&d.RemoveKeywords&&Object.keys(d).every(k=>/^(AB|DB|SP|Cost|ValidCards|RemoveKeywords|SubAbility|SpellDescription|StackDescription|AILogic|PrecostDesc)$/.test(k))){const kw=d.RemoveKeywords.split(' & ').map(k=>FGKW[k]);if(kw.every(Boolean))return [{op:'debuffOp',kw,cri:v[0]==='C'?1:0}];}if(!/YouCtrl/.test(v)||!fgSpecOk(v,ctx))return nao('quais permanentes');"),
 ("/*BP2*/", "case 'cavaSusp':{", "case 'debuffOp':{/*BP2*/let q=0;for(const [cp] of xOpCampos())for(const c of cp){if(s.cri&&!xCri(c))continue;xNoAlvo(c.k,'debuff',0,ev,{kw:s.kw});q++;}feito.push(`${q} permanente(s) dos oponentes perderam ${s.kw.join(', ')} até o fim do turno`);break;}\n      case 'cavaSusp':{"),
 ("/*BQ1*/", "c_a_map_sac_explore:['Mapa',0]/*BK1*/", "c_a_map_sac_explore:['Mapa',0]/*BK1*/,c_a_mutagen_sac:['Mutagênico',0]/*BQ1*/"),
 ("/*BQ2*/", "if(c.tok&&c.n==='Mapa'&&!c.tap/*BK2*/)", "if(c.tok&&c.n==='Mutagênico'&&!c.tap/*BQ2*/)o.push(['mutag','🧪 Pagar '+SV('1')+', virar e sacrificar: +1/+1 em criatura alvo']);if(c.tok&&c.n==='Mapa'&&!c.tap/*BK2*/)"),
 ("/*BQ3*/", "else if(op==='mapa'/*BK3*/){", "else if(op==='mutag'/*BQ3*/){const er=xPode({inst:0});if(er)return xAv(er);const l=[...e.campo.filter(q=>xCri(q)).map(q=>({c:q,lado:'Seu'})),...xOpCampos().flatMap(([cp,u])=>cp.filter(q=>xCri(q)).map(q=>({c:q,lado:xNomeU(u)})))];if(!l.length)return xAv('Mutagênico: precisa de uma criatura em campo.');const r=xPaga(e,xCusto('{1}'),0);if(!r.ok)return xAv('Falta mana: '+r.falta.join(', '));const ak=XBOT?l[0].c.k:await xEscolhe('Mutagênico: +1/+1 em qual criatura?',l);if(!ak||!e.campo.includes(c))return;const pg=xAplica(e,r);e.campo.splice(e.campo.indexOf(c),1);xLog(`sacrificou ${n} (Mutagênico) · ${pg||'pagou com a mana solta'}`);xFazDepois([{op:'cnt',n:1,fixT:ak}],{nm:'Mutagênico',k:''});}\n  else if(op==='mapa'/*BK3*/){"),
 ("/*BR1*/", "case 'Sacrifice':{", "case 'Sacrifice':{if(d.Optional==='True'&&(d.Defined||'You')==='You'&&('RememberSacrificed' in d)&&/^\\d+$/.test(d.Amount||'')&&d.SacValid&&d.SubAbility/*BR1*/){const sv=ctx.sv||{},vz=/^[A-Z][a-z]+$/.test(d.SacValid)&&!/^(Creature|Artifact|Enchantment|Land|Planeswalker|Permanent|Card)$/.test(d.SacValid)?'Permanent.'+d.SacValid:d.SacValid,i2=fgPP(sv[d.SubAbility]||''),ts=fgPP(sv[(i2.d||{}).Execute]||'');if(i2.api==='ImmediateTrigger'&&ts.api==='Sacrifice'&&ts.d.Defined==='Opponent'&&/^Creature$/.test(ts.d.SacValid||'')&&ts.d.Amount==='X'){ctx.pula=[...(Array.isArray(ctx.pula)?ctx.pula:ctx.pula?[ctx.pula]:[]),d.SubAbility];if(fgSpecOk(vz,ctx))return [{op:'sacOpc',n:+d.Amount,v:vz}];}}"),
 ("/*BR2*/", "case 'debuffOp':{", "case 'sacOpc':{/*BR2*/const L=e.campo.filter(c=>{try{return fgValid(c,s.v,{eu:me,src:it.k||'',sv:{}})&&!xNaoSac(c,'ef');}catch(er){return false;}});if(!L.length){feito.push('nada pra sacrificar');break;}setTimeout(async()=>{let ks=XBOT?L.slice(0,s.n).map(c=>c.k):await xMarca(`${it.nm}: sacrificar até ${s.n}`,L.map(q=>({k:q.k,c:q,rot:q.n})),0,s.n);ks=(ks||[]).filter(k=>e.campo.some(c=>c.k===k));for(const k of ks){const c=e.campo.find(q=>q.k===k);if(c)xSai(c,'cem');}xLog(`${it.nm}: sacrificou ${ks.length}`);if(ks.length)xFazDepois([{op:'sacr',n:ks.length,tipo:'creature',quem:'each opponent'}],it);xSobe();xPintaEu();},300);feito.push('escolhe o que sacrificar');break;}\n      case 'debuffOp':{"),
 ("/*BS1*/", "if(md==='Continuous'&&st.Affected==='You'&&st.SetMaxHandSize==='Unlimited'&&Object.keys(st).length<=4){o.push({op:'semMax'});continue;}", "if(md==='Continuous'&&st.Affected==='You'&&st.SetMaxHandSize==='Unlimited'&&Object.keys(st).length<=4){o.push({op:'semMax'});continue;}if(md==='Continuous'&&/^Creature(\\.nonLand)?\\+YouCtrl$/.test(st.Affected||'')&&st.MayPlay==='True'&&st.AffectedZone==='Graveyard'&&!du&&Object.keys(st).every(k=>/^(Mode|Affected|MayPlay|MayPlayLimit|AffectedZone|Description|EffectZone)$/.test(k))/*BS1*/){o.push({op:'cemCriT',n:+(st.MayPlayLimit||99)});continue;}"),
 ("/*BS2*/", "case 'sacOpc':{", "case 'cemCriT':{/*BS2*/e.cemCri={t:(X.sala||{}).turno||0,n:+n||1};feito.push('pode conjurar criatura do cemitério neste turno');break;}\n      case 'sacOpc':{"),
 ("/*BS3*/", "if((z==='cem'||z==='exi')&&c.cmd)o.push(['cmdz'", "if(z==='cem'&&e.cemCri&&e.cemCri.t===(s.turno||0)&&e.cemCri.n>0&&i.cri&&!i.land/*BS3*/)o.push(['cast',`▶ Conjurar do cemitério ${i.custo?xSym(h(i.custo)):''}`]);if((z==='cem'||z==='exi')&&c.cmd)o.push(['cmdz'"),
 ("/*BS4*/", "if(op==='cast')return xConjura(z,k);", "if(op==='cast'){if(z==='cem'&&e.cemCri/*BS4*/)return xConjura(z,k).finally(()=>{if(!e.cem.includes(c)&&e.cemCri)e.cemCri.n--;});return xConjura(z,k);}"),
]
def aplica(s):
    feitos, pulados, falhou = [], [], []
    for marca, anc, novo in P:
        if marca in s: pulados.append(marca); continue
        if s.count(anc) != 1: falhou.append((marca, s.count(anc))); continue
        s = s.replace(anc, novo); feitos.append(marca)
    return s, feitos, pulados, falhou
if __name__ == '__main__':
    f = sys.argv[1]; s = open(f, encoding='utf-8').read(); s, a, p, x = aplica(s)
    if x:
        for m, c in x: print('  FALHOU (âncora achada', c, 'vezes):', m)
        sys.exit(1)
    open(f, 'w', encoding='utf-8').write(s); print(f'aplicadas {len(a)}, já estavam {len(p)}, falharam 0')
