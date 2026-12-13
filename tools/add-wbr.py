# 日本語の文節ごとに <wbr> を入れる（BudouX）。CSS の word-break:keep-all と組み合わせて、単語の途中で改行されないようにする。
import re,sys,budoux
P=budoux.load_default_japanese_parser()
JA=re.compile(r'[぀-ヿ一-鿿]')
s=open(sys.argv[1],encoding='utf-8').read().replace('<wbr>','')
b0=s.index('<body'); head,body=s[:b0],s[b0:]
parts=re.split(r'(<[^>]+>)',body); out=[]; skip=None
for t in parts:
    if t.startswith('<'):
        m=re.match(r'<(/?)(script|style|textarea|option|title|select)\b',t,re.I)
        if m: skip=None if m.group(1) else m.group(2).lower()
        out.append(t); continue
    if skip or not JA.search(t): out.append(t); continue
    lead=re.match(r'\s*',t).group(); trail=re.search(r'\s*$',t).group(); core=t[len(lead):len(t)-len(trail)]
    out.append(lead+'<wbr>'.join(P.parse(core))+trail)
open(sys.argv[1],'w',encoding='utf-8').write(head+''.join(out))
