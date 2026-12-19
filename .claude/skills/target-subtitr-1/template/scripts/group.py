import json,re
W=json.load(open('words.json'))
import sys
ACC=set(open('acc.txt').read().lower().split())  # маанилүү сөздөр (бир файлда)
END=float(sys.argv[1])  # видеонун узундугу, сек
def clean(w): return re.sub(r'[«»"“”]','',w)
def key(w): return re.sub(r'[^\w-]','',clean(w)).lower()
cards=[];cur=[]
for i,w in enumerate(W):
    cur.append(i)
    txt=' '.join(clean(W[j]['w']) for j in cur)
    end_punct=bool(re.search(r'[.,!?:—»]$',W[i]['w']))
    nxt=W[i+1] if i+1<len(W) else None
    gap= (nxt['t']-w['t']) if nxt else 9
    longw=len(key(w['w']))>=9
    if len(cur)==2 or end_punct or gap>0.9 or longw or (nxt and len(key(nxt['w']))>=9) or (nxt and nxt['line']!=w['line']) or (nxt and len(txt)+len(key(nxt['w']))>13):
        cards.append(cur);cur=[]
if cur:cards.append(cur)
out=[]
for k,c in enumerate(cards):
    s=W[c[0]]['t']; nxt=W[cards[k+1][0]]['t'] if k+1<len(cards) else END
    est=W[c[-1]]['t']+0.25+0.07*len(key(W[c[-1]]['w']))
    e=min(nxt,max(est,s+0.35))
    words=[dict(w=clean(W[j]['w']).rstrip('.,:—!?') if not clean(W[j]['w']).endswith('?') else clean(W[j]['w']),acc=key(W[j]['w']) in ACC, end=bool(re.search(r'[.,!?:—»]$',W[j]['w'])) or (j+1<len(W) and W[j+1]['line']!=W[j]['line'])) for j in c]
    out.append(dict(s=round(s,2),e=round(e,2),words=words))
json.dump(out,open('subs.json','w'),ensure_ascii=False,indent=1)
def fmt(t): return f"{int(t//60)}:{t%60:05.2f}"
lines=["| # | Убакыт | Экранда |","|---|---|---|"]
for k,o in enumerate(out):
    txt=' '.join(('**'+w['w'].upper()+'**') if w['acc'] else w['w'].upper() for w in o['words'])
    lines.append(f"| {k+1} | {fmt(o['s'])}–{fmt(o['e'])} | {txt} |")
open('plan_subs.md','w').write('\n'.join(lines))
print(len(out))
