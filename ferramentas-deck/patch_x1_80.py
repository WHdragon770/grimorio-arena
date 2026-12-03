#!/usr/bin/env python3
"""Lote 80 de 03/12/2026 do Claude do PC (Edigar) no X1, a partir do report R0004 (Felipe).
MW1: partida acabou (só um vivo) = botão passar turno bloqueado (antes seguia passando turno e comprando com o bot morto).
MW2: alvo dentro de pagaK (custo opcional "you may discard... when you do") é pedido quando o gatilho vai pra pilha (Inti, Seneschal of the Sun dava "o alvo saiu").
MW3: Stangg, Echo Warrior cria o Stangg Twin 3/4 virado e atacando + cópia de cada Aura/Equipamento anexado nele, tudo sacrificado no fim do turno.\nMW4: bot, ao escolher alvo de efeito bom (aura/equip/pump), prefere o comandante.\nReaplicável, depois do patch_x1_79.py."""
import sys
P = [
 ("/*MW1*/", "if(a==='auto'){X.auto=X.auto?0:1;",
  "/*MW1*/if(a==='passa'&&(s.jog||[]).length>1&&s.turno&&(()=>{try{return xVivos().length<=1;}catch(er){return false;}})()){xAv('A partida acabou. Pra jogar de novo: Sair da sala.');return;}if(a==='auto'){X.auto=X.auto?0:1;"),
 ("/*MW2*/", "{const fl=s=>(s.op==='pagaOu'||s.op==='sacOu'||s.op==='se')&&Array.isArray(s.st)",
  "{const fl=s=>(s.op==='pagaOu'||s.op==='sacOu'||s.op==='se'||s.op==='pagaK'/*MW2*/)&&Array.isArray(s.st)"),
 ("/*MW3*/", "case 'Token':{",
  "case 'Token':{/*MW3*/if(d.TokenScript==='stangg_twin'&&d.TokenAttacking){ctx.pula=[...(Array.isArray(ctx.pula)?ctx.pula:ctx.pula?[ctx.pula]:[]),'CreateCopy','ExileTokens','DBCleanup'];return [{op:'stanggT'}];}"),
 ("/*MW3b*/", "case 'ficha':if(n===0&&s.n!==1)",
  "case 'stanggT':/*MW3b*/{const src=e.campo.find(c=>c.k===it.k),k0=new Set(e.campo.map(c=>c.k));xFicha('Stangg Twin',3,4,[],0,0,1,1,{fim:'sac',tkD:'Human,Warrior'});const tw=e.campo.find(c=>!k0.has(c.k));let nA=0;if(tw){tw.tap=1;tw.atk=2;tw.alv=(src&&src.alv)||('P:'+xOutro());if(src)for(const a of e.campo.filter(c=>c.an===src.k&&c!==tw)){xCopiaF(a,{an:tw.k,sacF:1});nA++;}}feito.push(`criou Stangg Twin 3/4 virada e atacando${nA?' + '+nA+' cópia(s) de aura/equipamento nela':''} (sacrifica tudo no fim do turno)`);break;}case 'ficha':if(n===0&&s.n!==1)"),
 ("/*MW4*/", "const val=x=>x.c?Math.max(0,pt(x.c).p)+pt(x.c).t+(xInfo(x.c).pw?4:0):0;",
  "const val=x=>x.c?Math.max(0,pt(x.c).p)+pt(x.c).t+(xInfo(x.c).pw?4:0)+(x.c.cmd&&!mal?6:0)/*MW4*/:0;"),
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
