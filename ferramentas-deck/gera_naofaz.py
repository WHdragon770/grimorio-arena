#!/usr/bin/env python3
"""gera_naofaz.py RES.json [RES2.json ...] SAIDA.json
Transforma o resultado do teste carta a carta (anexos/gen.sh) no naofaz.json do site:
{"Nome da carta": [["onde", "o que não faz"], ...]}. O X1 e a lista do deck pintam essas cartas com borda vermelha.
Ignora falso positivo: mágica sem alvo na mesa de teste (anular sem pilha, "atacando ou bloqueando"),
restrição de conjurar, carta que volta pra mão sozinha, e o VAZIO heurístico (nada mudou na foto da mesa)."""
import json, re, sys

def limpa(t):
    t = re.sub(r'^(AVISO\s+)?', '', t)
    m = re.search(r'ainda não faz(?: esse efeito)?: (.+)', t)
    if m: t = m.group(1)
    else:
        m = re.search(r'(custo|condição(?: de ativação)?|conta do Forge) ainda não lid[oa][^:]*: (.+)', t)
        if m: t = {'custo': 'custo não lido: ', 'conta do Forge': 'conta não lida: '}.get(m.group(1), 'condição não lida: ') + m.group(2)
        else:
            m = re.search(r'trecho sem script, lido pelo texto: (.+)', t)
            if m: t = 'sem script: ' + m.group(1)
    t = re.sub(r'\s*·\s*⚠.*$', '', t)
    fm = re.match(r'Token \(ficha ([a-z0-9_]+)\)', t)
    if fm: return 'criar a ficha ' + fm.group(1).replace('_', ' ').title()
    t = re.sub(r'\s*\((?:ação|quem|efeito com|ficha|custo do|descarte|condição|duração|provocar|quais|número|Graveyard|Battlefield|Library|Hand|Exile)[^)]*\)?', '', t)
    t = re.sub(r'\s+', ' ', t).strip(' )·/')
    PT = {'Clash': 'duelo (clash)', 'Goad': 'provocar', 'RepeatEach': 'repetir pra cada um', 'Token': 'criar a ficha', 'ChoosePlayer': 'escolher jogador',
          'VillainousChoice': 'escolha vilanesca', 'Clone': 'virar cópia', 'GainControl': 'ganhar o controle', 'Play': 'jogar a carta',
          'SacrificeAll': 'sacrificar tudo', 'MoveCounter': 'mover marcador', 'Phases': 'sair de fase', 'ExchangeControl': 'trocar controle'}
    t = PT.get(t, t)
    if t.count('(') > t.count(')'): t = t[:t.rfind('(')].strip()
    t = PT.get(t, t)
    return t[:150]

def onde(k, inst):
    m = re.match(r'MOTOR hab (\d+)', k)
    if m: return 'habilidade ' + m.group(1)
    m = re.match(r'MOTOR cap (\d+)|SAGA cap (\d+)', k)
    if m: return 'capítulo ' + (m.group(1) or m.group(2))
    if k.startswith('MOTOR combate'): return 'em combate'
    if k.startswith('MOTOR'): return 'efeito' if inst else 'ao conjurar/entrar'
    if k.startswith('ETB'): return 'ao entrar'
    if k.startswith('ANEXO P/R'): return 'anexado (P/R)'
    if k.startswith('ANEXO'): return 'anexado'
    if k.startswith('EQUIPAR'): return 'equipar'
    if k.startswith('TRAVOU'): return 'trava'
    if k.startswith('ERRO'): return 'erro'
    return 'efeito'

def falso(f):
    return bool(re.search(r'sem alvo válido|Não dá pra conjurar|foi pra mão|^VAZIO|^NÃO ENTROU', f))

def main():
    *ins, out = sys.argv[1:]
    R = {}
    C = {}
    for p in ins:
        d = json.load(open(p)); d = json.loads(d) if isinstance(d, str) else d
        for n, v in d.items():
            if isinstance(v, list): C.setdefault(n, []).extend(v)   # comp.js: [[onde, texto]]
            else: R[n] = v                                          # gen.js: {st, f, i}
    o = {}
    for n, L in C.items():
        for w, t in L:
            t = limpa(t)
            if t and [w, t] not in o.setdefault(n, []): o[n].append([w, t])
    for n, v in sorted(R.items()):
        if v.get('st') == 'ok': continue
        inst = False
        L = []
        for f in v.get('f', []):
            if falso(f) or not re.search(r'ainda não|sem script|ERRO|TRAVOU|errado|sem palavra|não deu|não disparou|não resolveu', f): continue
            k = f.split(':')[0]
            inst = inst or 'resolveu' in f and 'hab' not in k
            w = onde(k, 'hab' not in k and 'cap' not in k and 'combate' not in k and not k.startswith('ANEXO'))
            t = limpa(f[len(k) + 1:].strip() if ':' in f else f)
            if t and [w, t] not in L: L.append([w, t])
        if L:
            for x in L:
                if x not in o.setdefault(n, []): o[n].append(x)
    def pri(w): return 0 if re.match(r'habilidade \d|capítulo', w) else 1 if w == 'gatilho' else 2
    for n, L in o.items():
        by = {}
        for w, t in L:
            if t not in by or pri(w) < pri(by[t]): by[t] = w
        o[n] = [[w, t] for t, w in by.items()]
    o = {n: L[:4] for n, L in o.items() if L}
    json.dump(o, open(out, 'w'), ensure_ascii=False, separators=(',', ':'), sort_keys=True)
    print(len(o), 'cartas marcadas de', len(set(R) | set(C)))

if __name__ == '__main__':
    main()
