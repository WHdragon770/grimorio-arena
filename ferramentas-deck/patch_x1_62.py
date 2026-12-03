#!/usr/bin/env python3
"""Lote 62 de 03/12/2026 do Claude do PC (Edigar) no X1, LACUNAS.md do Deck.
MF1-MF2: ExchangeLifeVariant Mode$ Toughness (sua vida ou do oponente alvo troca com a resistência da carta): op trocaVT, resistência via pT (Tree of Redemption/Perdition).
MF3-MF6: CastWithFlash ValidCard$ Sorcery com ForgetOnCast: lampejo só pra feitiçaria e só a próxima (flV/flU, limpa no xCastou) (Quicken).
Reaplicável. Uso: python3 -I patch_x1_62.py ARQUIVO.html. Aplicar DEPOIS do patch_x1_61.py."""
import sys
P = [
 ("/*MF1*/", "case 'RevealHand':{", "case 'ExchangeLifeVariant':{if(d.Mode==='Toughness'&&!d.SubAbility){if(d.Defined==='You'&&!al)return [{op:'trocaVT'}];if(al==='target opponent'||al==='target player')return put({op:'trocaVT',al},[]);}return nao('ação ExchangeLifeVariant');}/*MF1*/case 'RevealHand':{"),
 ("/*MF2*/", "case 'exiAnx':{", "case 'trocaVT':{const c=e.campo.find(q=>q.k===it.k);if(!c){feito.push('a carta não está mais no campo');break;}const u=s.al?(String(t).startsWith('P:')?String(t).slice(2):xOutro()):me,L=u===me?e.vida:((X.ops||{})[u]||{}).vida;if(L==null){feito.push('sem vida pra trocar');break;}const T=xPT(c).t;c.pT=(c.pT||0)+(L-T);if(u===me)e.vida=T;else ev({op:'vidaFixa',n:T},u);feito.push(`${c.n} trocou: vida ${L}→${T}, resistência ${T}→${L}`);break;}/*MF2*/case 'exiAnx':{"),
 ("/*MF3*/", "if(md==='CastWithFlash'&&(st.Caster||'You')==='You'&&(st.ValidCard||'Card')==='Card'){o.push({op:'lampejo'});continue;}", "if(md==='CastWithFlash'&&(st.Caster||'You')==='You'&&(st.ValidCard||'Card')==='Card'){o.push({op:'lampejo'});continue;}if(md==='CastWithFlash'&&(st.Caster||'You')==='You'&&/^(Sorcery|Instant|Creature|Artifact|Enchantment)$/.test(st.ValidCard||'')&&(st.ValidSA||'Spell')==='Spell'&&Object.keys(st).every(k=>/^(Mode|ValidCard|ValidSA|Caster|Description|EffectZone|AffectedZone)$/.test(k))){o.push({op:'lampejo',vt:st.ValidCard,um:d.ForgetOnCast?1:0});continue;}/*MF3*/"),
 ("/*MF4*/", "case 'lampejo':e.flT=(X.sala||{}).turno;feito.push('neste turno você conjura com lampejo');break;", "case 'lampejo':e.flT=(X.sala||{}).turno;e.flV=s.vt||'';e.flU=s.um||0;feito.push(s.vt?`${s.um?'a próxima':'toda'} ${({Sorcery:'feitiçaria',Instant:'mágica instantânea',Creature:'criatura',Artifact:'artefato',Enchantment:'encantamento'})[s.vt]||s.vt} deste turno pode ser conjurada com lampejo`:'neste turno você conjura com lampejo');break;/*MF4*/"),
 ("/*MF5*/", "if(X.eu&&X.eu.flT===s.turno&&i.tipo!=null&&!i.land)", "if(X.eu&&X.eu.flT===s.turno&&i.tipo!=null&&!i.land&&(!X.eu.flV||String(i.tipo||'').includes(X.eu.flV))/*MF5*/)"),
 ("/*MF6*/", "function xCastou(c){", "function xCastou(c){if(X.eu&&X.eu.flU&&X.eu.flV&&String(xInfo(c).tipo||'').includes(X.eu.flV)){X.eu.flT=null;X.eu.flU=0;}/*MF6*/"),
]
def aplica(s):
    feitos, pulados, falhou = [], [], []
    for marca, anc, novo in P:
        if marca in s: pulados.append(marca); continue
        if s.count(anc) != 1: falhou.append(f"{marca} (âncora {s.count(anc)}x)"); continue
        s = s.replace(anc, novo); feitos.append(marca)
    return s, feitos, pulados, falhou
if __name__ == '__main__':
    f = sys.argv[1]; s = open(f, encoding='utf-8').read()
    s, a, b, c = aplica(s)
    if c: print('FALHOU:', c); sys.exit(1)
    open(f, 'w', encoding='utf-8').write(s); print('aplicados', a, 'já estavam', b)
