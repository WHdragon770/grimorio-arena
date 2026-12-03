#!/usr/bin/env python3
"""Acha as chamadas confirm()/prompt()/alert() nos <script> de um HTML e a função em volta de cada uma
(sem parser de fora: tokenizador próprio, simples, feito pro index.html do grimório).
Uso: python3 -I jsdlg.py index.html  -> imprime JSON com cada chamada e a função que a contém."""
import sys, re, json

KW_BLOCO = {'if', 'for', 'while', 'switch', 'catch', 'with'}
KW_ANTES_REGEX = {'return', 'typeof', 'case', 'in', 'of', 'else', 'do', 'void', 'delete', 'throw', 'new', 'instanceof', 'await', 'yield'}
ID = re.compile(r'[A-Za-z_$À-￿][\w$À-￿]*')
NUM = re.compile(r'\d[\w.]*|\.\d[\w]*')
PUN = ['>>>=', '...', '===', '!==', '**=', '<<=', '>>=', '>>>', '&&=', '||=', '??=', '=>', '==', '!=', '<=', '>=', '&&', '||', '??', '?.', '++', '--',
       '+=', '-=', '*=', '/=', '%=', '&=', '|=', '^=', '<<', '>>', '**']


def pula_str(s, i):
    q = s[i]; i += 1
    while s[i] != q:
        i += 2 if s[i] == '\\' else 1
    return i + 1


def pula_tpl(s, i):
    i += 1
    while s[i] != '`':
        if s[i] == '\\': i += 2; continue
        if s.startswith('${', i):
            i = pula_expr(s, i + 2)
            continue
        i += 1
    return i + 1


def pula_expr(s, i):
    """pula código até o } que fecha o ${ (devolve índice depois dele)"""
    d = 0
    toks = tokeniza(s, i, para_em_chave=True)
    return toks


def tokeniza(s, i=0, para_em_chave=False, fim=None):
    out = []; d = 0; n = len(s) if fim is None else fim
    while i < n:
        ch = s[i]
        if ch in ' \t\r\n': i += 1; continue
        if s.startswith('//', i):
            j = s.find('\n', i); i = n if j < 0 else j; continue
        if s.startswith('/*', i):
            i = s.index('*/', i + 2) + 2; continue
        if ch in '"\'':
            j = pula_str(s, i); out.append(('str', s[i:j], i, j)); i = j; continue
        if ch == '`':
            j = pula_tpl(s, i); out.append(('tpl', s[i:j], i, j)); i = j; continue
        m = ID.match(s, i)
        if m:
            out.append(('id', m.group(), i, m.end())); i = m.end(); continue
        m = NUM.match(s, i)
        if m:
            out.append(('num', m.group(), i, m.end())); i = m.end(); continue
        if ch == '/':
            p = out[-1] if out else None
            rx = p is None or (p[0] == 'pun' and p[1] not in (')', ']', '}')) or (p[0] == 'id' and p[1] in KW_ANTES_REGEX)
            if rx:
                j = i + 1; cls = False
                while True:
                    c = s[j]
                    if c == '\\': j += 2; continue
                    if c == '[': cls = True
                    elif c == ']': cls = False
                    elif c == '/' and not cls: break
                    j += 1
                j += 1
                while j < n and (s[j].isalnum()): j += 1
                out.append(('rx', s[i:j], i, j)); i = j; continue
        if para_em_chave:
            if ch == '{': d += 1
            elif ch == '}':
                if d == 0: return i + 1
                d -= 1
        for p in PUN:
            if s.startswith(p, i):
                out.append(('pun', p, i, i + len(p))); i += len(p); break
        else:
            out.append(('pun', ch, i, i + 1)); i += 1
    if para_em_chave: raise ValueError('template sem fim')
    return out


def analisa(code):
    T = tokeniza(code)
    # pares de parênteses/chaves/colchetes
    par = {}; st = []
    for k, t in enumerate(T):
        if t[0] == 'pun' and t[1] in '([{': st.append(k)
        elif t[0] == 'pun' and t[1] in ')]}':
            a = st.pop(); par[a] = k; par[k] = a
    if st: raise ValueError('chaves sem par')
    frames = []  # (tipo, async, ponto_de_inserir_async, tok_ini, tok_fim, nome)
    sites = []

    def cabeca_arrow(k):  # k = índice do '=>'
        p = k - 1
        if T[p][1] == ')': a = par[p]
        else: a = p
        asy = a > 0 and T[a - 1][1] == 'async'
        return a, asy

    for k, t in enumerate(T):
        if t[1] == '=>' and t[0] == 'pun':
            a, asy = cabeca_arrow(k)
            if T[k + 1][1] == '{':
                frames.append(('arrow', asy, T[a][2], k + 1, par[k + 1], ''))
            else:  # corpo conciso: vai até , ; ou fecho no mesmo nível
                j = k + 1; d = 0
                while j < len(T):
                    v = T[j][1] if T[j][0] == 'pun' else None
                    if v in ('(', '[', '{'): j = par[j] + 1; continue
                    if v in (')', ']', '}', ',', ';'): break
                    j += 1
                frames.append(('carrow', asy, T[a][2], k, j, ''))
        elif t[0] == 'pun' and t[1] == '{' and k > 0 and T[k - 1][1] == ')' and T[k - 1][0] == 'pun':
            a = par[k - 1]; b = T[a - 1] if a > 0 else None
            if b and b[0] == 'id' and b[1] in KW_BLOCO: continue
            if b and b[1] == 'function':
                asy = a > 1 and T[a - 2][1] == 'async'; ins = T[a - 1][2]
                frames.append(('func', asy, ins, k, par[k], ''))
            elif b and b[0] == 'id' and a > 1 and T[a - 2][1] == 'function':
                asy = a > 2 and T[a - 3][1] == 'async'; ins = T[a - 2][2]
                frames.append(('func', asy, ins, k, par[k], b[1]))
            elif b and b[0] == 'id':
                asy = a > 1 and T[a - 2][1] == 'async'; ins = b[2]
                frames.append(('metodo', asy, ins, k, par[k], b[1]))
        if t[0] == 'id' and t[1] in ('confirm', 'prompt', 'alert') and k + 1 < len(T) and T[k + 1][1] == '(':
            ini = k; nm = t[1]
            if k > 0 and T[k - 1][1] in ('.', '?.'):
                if T[k - 2][1] == 'window' and not (k > 2 and T[k - 3][1] in ('.', '?.')): ini = k - 2; nm = 'window.' + nm
                else: continue
            elif k > 0 and T[k - 1][1] == 'function': continue
            fimc = par[k + 1]
            dentro = [f for f in frames if f[3] < k < f[4]]
            f = max(dentro, key=lambda f: f[3]) if dentro else None
            sites.append({'nm': nm, 's': T[ini][2], 'e': T[fimc][3], 'cs': T[ini][2], 'ce': T[k][3],
                          'f': None if not f else {'t': f[0], 'a': f[1], 'ins': f[2], 'id': f[5], 'fs': T[f[3]][2], 'fe': T[f[4]][3]}})
    return sites


def scripts(html):
    for m in re.finditer(r'<script\b([^>]*)>(.*?)</script>', html, re.S):
        if 'src=' in m.group(1): continue
        if re.search(r'type="(?!module|text/javascript)', m.group(1)): continue
        yield m.start(2), m.group(2)


def tudo(html):
    out = []
    for off, code in scripts(html):
        for s in analisa(code):
            for k in ('s', 'e', 'cs', 'ce'): s[k] += off
            if s['f']:
                for k in ('ins', 'fs', 'fe'): s['f'][k] += off
            out.append(s)
    return out


if __name__ == '__main__':
    h = open(sys.argv[1], encoding='utf-8').read()
    r = tudo(h)
    print(json.dumps(r, ensure_ascii=False))
