#!/usr/bin/env python3
"""Lote 14 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck.
BH: condição "conjurada da sua mão" (Transpose) e "não fugiu" = não veio do cemitério (Kroxa).
BI: "cada jogador pode comprar, quem comprou ganha N" = todos compram e ganham (Kwain; todo mundo aceita).
BJ: Animate até o fim do turno com "durante o seu turno tem <palavra-chave>" = ganha a palavra só se resolveu no seu turno (Restless Spire).
BK: ficha Mapa ({1},{T}, sacrifica: criatura sua explora, velocidade de feitiço).
BL: pôr marcador de outro tipo (carga etc.) em permanente alvo (Coretapper).
BM: destruir o alvo e todas as permanentes com o mesmo nome (Maelstrom Pulse).
Reaplicável. Uso: python3 -I patch_x1_53.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_52.py."""
import sys
P = [
 ("/*BH1*/", "if(p==='Card.wasCastFromGraveyard')ok=c.orig==='cem';", "if(p==='Card.wasCastFromGraveyard')ok=c.orig==='cem';else if(p==='Card.wasCastFromYourHand'/*BH1*/)ok=c.orig==='mao';"),
 ("/*BH2*/", "function fgCond(d,ctx,pre){pre=pre||'';", "function fgCond(d,ctx,pre){pre=pre||'';if(pre==='Condition'&&d.ConditionNotPresent==='Card.Self+escaped'&&!d.ConditionDefined/*BH2*/){const c=fgSrc(ctx)||{};if(c.orig==='cem')return false;d=Object.assign({},d);delete d.ConditionNotPresent;}"),
 ("/*BI1*/", "if(df==='Player')return [{op:'compra',n,quem:'todos'}];", "if(df==='Player'&&d.SubAbility&&!al){/*BI1*/const g=fgPP((ctx.sv||{})[d.SubAbility]||'');if(g.api==='GainLife'&&g.d.Defined==='RememberedController'&&/^\\d+$/.test(g.d.LifeAmount||'')){ctx.pula=[...(Array.isArray(ctx.pula)?ctx.pula:ctx.pula?[ctx.pula]:[]),d.SubAbility];return [{op:'compra',n,quem:'todos'},{op:'ganhaJ',n:+g.d.LifeAmount,todos:1}];}}if(df==='Player')return [{op:'compra',n,quem:'todos'}];"),
 ("/*BJ1*/", "for(const k of ['Triggers','Abilities','staticAbilities','sVars','RemoveAllAbilities','Replacements'])if(d[k])return nao('habilidade dada');", "/*BJ1*/if(d.staticAbilities&&!d.Duration&&!d.Triggers&&!d.Abilities&&!/,/.test(d.staticAbilities)){const l=String((ctx.sv||{})[d.staticAbilities]||''),m=l.match(/^Mode\\$ Continuous \\| AffectedDefined\\$ Self \\| AddKeyword\\$ ([A-Za-z ]+) \\| Condition\\$ PlayerTurn \\| Description\\$/);if(m){const d1=Object.assign({},d),d0=Object.assign({},d);delete d1.staticAbilities;delete d0.staticAbilities;d1.Keywords=(d.Keywords?d.Keywords+' & ':'')+m[1];const r1=fgPasso(d1,'Animate',ctx),r0=fgPasso(d0,'Animate',ctx),Q={q:'cnd',ms:'',ph:null,vz:1};if(![...r1,...r0].some(o=>o.op==='nao'))return [{op:'se',d:'n',q:Q,cmp:'GE1',st:r1},{op:'se',d:'n',q:Q,cmp:'LT1',st:r0}];}}for(const k of ['Triggers','Abilities','staticAbilities','sVars','RemoveAllAbilities','Replacements'])if(d[k])return nao('habilidade dada');"),
 ("/*BK1*/", "c_a_gold_sac:['Ouro',1]};", "c_a_gold_sac:['Ouro',1],c_a_map_sac_explore:['Mapa',0]/*BK1*/};"),
 ("/*BK2*/", "if(c.tok&&c.n==='Pista')o.push(", "if(c.tok&&c.n==='Mapa'&&!c.tap/*BK2*/)o.push(['mapa','🗺 Pagar '+SV('1')+', virar e sacrificar: criatura sua explora']);if(c.tok&&c.n==='Pista')o.push("),
 ("/*BK3*/", "else if(op==='pista'||op==='comida'){", "else if(op==='mapa'/*BK3*/){const er=xPode({inst:0});if(er)return xAv(er);const l=e.campo.filter(q=>xCri(q)).map(q=>({c:q,lado:'Campo'}));if(!l.length)return xAv('Mapa: precisa de uma criatura sua.');const r=xPaga(e,xCusto('{1}'),0);if(!r.ok)return xAv('Falta mana: '+r.falta.join(', '));const ak=XBOT?l[0].c.k:await xEscolhe('Mapa: qual criatura explora?',l);if(!ak||!e.campo.includes(c))return;const pg=xAplica(e,r);e.campo.splice(e.campo.indexOf(c),1);xLog(`sacrificou ${n} (Mapa) · ${pg||'pagou com a mana solta'}`);xFazDepois([{op:'explora',n:1,fixT:ak}],{nm:'Mapa',k:''});}\n  else if(op==='pista'||op==='comida'){"),
 ("/*BL1*/", "if(!al)return [{op:'mk',n,t:ty==='LOYALTY'?'lealdade':ty.toLowerCase()}];return nao('marcador '+ty);}", "if(!al)return [{op:'mk',n,t:ty==='LOYALTY'?'lealdade':ty.toLowerCase()}];if(typeof n==='number'&&n>0&&/^[A-Z0-9]+$/.test(ty)/*BL1*/)return put({op:'mkA',n,t:ty==='LOYALTY'?'lealdade':ty.toLowerCase(),al},[]);return nao('marcador '+ty);}"),
 ("/*BL2*/", "case 'mk':{const c=e.campo.find(q=>q.k===it.k);", "case 'mkA'/*BL2*/:{if(!t){feito.push('sem alvo');break;}xNoAlvo(t,'mkA',n,ev,{t:s.t});feito.push(`+${n} marcador ${s.t}`);break;}\n      case 'mk':{const c=e.campo.find(q=>q.k===it.k);"),
 ("/*BL3*/", "function xEfCarta(c,op,n,x){const i=xInfo(c);", "function xEfCarta(c,op,n,x){const i=xInfo(c);if(op==='mkA'/*BL3*/){const y=(x||{}).t;if(y)c.mk=Object.assign({},c.mk,{[y]:Math.max(0,((c.mk||{})[y]||0)+(+n||0))});return;}"),
 ("/*BM1*/", "case 'DestroyAll':{const t={'Creature'", "case 'DestroyAll':{if(d.ValidCards==='TargetedCard.Self,Permanent.NotDefinedTargeted+sharesNameWith Targeted'/*BM1*/)return [{op:'mataNome',mesmo:1}];const t={'Creature'"),
 ("/*BM2*/", "      case 'mesmoNome':{", "      case 'mataNome':{/*BM2*/const c0=t&&xAchaK(t);if(!c0){feito.push('o alvo saiu');break;}const ks=[...e.campo,...xOpCampos().flatMap(([cp])=>cp)].filter(c=>c.n===c0.n).map(c=>c.k);ks.forEach(k=>xNoAlvo(k,'destroi',0,ev));feito.push(`destruiu ${ks.length}x ${c0.n}`);break;}\n      case 'mesmoNome':{"),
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
