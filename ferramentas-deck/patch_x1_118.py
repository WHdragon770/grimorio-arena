# patch_x1_118: Forge DealDamage Defined$ Enchanted/Equipped (dano na criatura anexada, Fatal Attraction),
# CopyPermanent DefinedName$ (ficha cópia de uma carta pelo nome, Generated Horizons) e ficha nomeada doombot (Doctor Doom).
import sys
p=sys.argv[1] if len(sys.argv)>1 else 'index.html';s=open(p).read()
R=[("if(!al&&!d.DamageSource&&/^(Self|TriggeredTarget|EnchantedController|EquippedController)$/.test(d.Defined||'')",
    "if(!al&&!d.DamageSource&&/^(Self|TriggeredTarget|EnchantedController|EquippedController|Enchanted|Equipped)$/.test(d.Defined||'')"),
   ("return [d.Defined==='Self'?{op:'dano',n,al:'',si:1}:d.Defined==='TriggeredTarget'?{op:'dano',n,al:'',td:1}:{op:'danoCtl',n}];}",
    "return [d.Defined==='Self'?{op:'dano',n,al:'',si:1}:d.Defined==='TriggeredTarget'?{op:'dano',n,al:'',td:1}:/^(Enchanted|Equipped)$/.test(d.Defined)?{op:'dano',n,al:'',anx:1}:{op:'danoCtl',n}];}"),
   ("case 'dano':X.__dsn=it.nm||'';","case 'dano':if(s.anx&&!t){feito.push('sem criatura anexada');break;}X.__dsn=it.nm||'';"),
   # CopyPermanent DefinedName
   ("|Choices|ChoiceTitle|SetColor|SetCreatureTypes)$/.test(k))return nao(k);",
    "|Choices|ChoiceTitle|SetColor|SetCreatureTypes|DefinedName)$/.test(k))return nao(k);if(d.DefinedName&&!d.Defined&&!al&&!d.Choices){const n=d.NumCopies?N('NumCopies'):1;if(typeof n!=='number')return nao('número');return [{op:'copiaP',al:'',n,kws:[],eot:'',tap:d.TokenTapped?1:0,atk:0,pkw:[],pt:null,cri:0,esc:'',lemb:0,nome:d.DefinedName}];}"),
   ("const k=s.lemb?((it.lemb||[])[0]||{}).k:t||it.k,c0=s.lemb?(it.lemb||[])[0]:X.eu.campo.find(q=>q.k===k)||xAchaK(k);",
    "const k=s.lemb?((it.lemb||[])[0]||{}).k:t||it.k,c0=s.nome?xCarta(s.nome):s.lemb?(it.lemb||[])[0]:X.eu.campo.find(q=>q.k===k)||xAchaK(k);"),
   # ficha doombot
   ("kobolds_of_kher_keep:['Kobolds of Kher Keep',0,1,'R',[]]/*KK4*/};","kobolds_of_kher_keep:['Kobolds of Kher Keep',0,1,'R',[]]/*KK4*/,doombot:['Doombot',3,3,'',[],1]/*R118*/};"),
   ("if(e2){o.push({op:'ficha',n,p:e2[1],t:e2[2],nome:e2[0],kw:e2[4].slice(),art:0,cor:e2[3]});continue;}",
    "if(e2){o.push(Object.assign({op:'ficha',n,p:e2[1],t:e2[2],nome:e2[0],kw:e2[4].slice(),art:e2[5]?1:0,cor:e2[3]}));continue;}"),
]
for a,b in R:
  assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
open(p,'w').write(s);print('ok 118')
