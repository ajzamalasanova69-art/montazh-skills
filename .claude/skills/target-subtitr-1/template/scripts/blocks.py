import json,re
S=json.load(open('subs.json')); W=json.load(open('words.json'))
import sys
# толук сүйлөм бир экранда чыга турган сүйлөмдөрдүн номерлери: python3 scripts/blocks.py 0,3,4 124.7
HERO=set(int(x) for x in sys.argv[1].split(',')) if len(sys.argv)>1 and sys.argv[1] else set()
END=float(sys.argv[2]) if len(sys.argv)>2 else 9999
flat=[];k=0;cardof=[]
for ci,c in enumerate(S):
    for w in c['words']:
        f='n' if w['f']=='tallw' else w['f']
        flat.append(dict(w=w['w'],f=f,t=W[k]['t'],raw=W[k]['w'],line=W[k]['line'])); cardof.append(ci); k+=1
sents=[];cur=[]
for i,x in enumerate(flat):
    cur.append(i); nxt=flat[i+1] if i+1<len(flat) else None
    if not nxt or re.search(r'[.?!:—»]$',x['raw']) or nxt['line']!=x['line']: sents.append(cur);cur=[]
def wt(x): return len(x['w'])*(1.0 if x['f']=='n' else 1.45)
def lines_of(idx):
    L=[];line=[]
    for i in idx:
        x=flat[i]
        if line and (sum(wt(y) for y in line)+wt(x)>15 or len(line)>=3 or (x['f']!='n' and len(x['w'])>=8) or (line[-1]['f']!='n' and len(line[-1]['w'])>=8) or line[-1]['raw'].endswith(',')):
            L.append(line);line=[]
        line.append(x)
    if line:L.append(line)
    return L
blocks=[]
for si,idx in enumerate(sents):
    if si in HERO:
        parts=[idx]
        L=lines_of(idx)
        if len(L)>5:  # split at comma
            cm=[i for i in idx if flat[i]['raw'].endswith(',')]
            p=idx.index(cm[0])+1 if cm else len(idx)//2; parts=[idx[:p],idx[p:]]
        for part in parts:
            blocks.append(dict(hero=True,lines=[[dict(w=y['w'],f=y['f'],t=y['t']) for y in l] for l in lines_of(part)]))
    else:
        cards={}
        for i in idx: cards.setdefault(cardof[i],[]).append(i)
        for ci,ii in cards.items():
            if S[ci].get('hero'):
                blocks.append(dict(hero=True,lines=[[dict(w=y['w'],f=y['f'],t=y['t']) for y in l] for l in lines_of(ii)]))
            else:
                blocks.append(dict(hero=False,lines=[[dict(w=flat[i]['w'],f=flat[i]['f'],t=flat[i]['t']) for i in ii]]))
for i,b in enumerate(blocks):
    b['s']=b['lines'][0][0]['t']; last=b['lines'][-1][-1]['t']
    nxt=blocks[i+1]['lines'][0][0]['t'] if i+1<len(blocks) else END
    b['e']=round(nxt,2)
json.dump(blocks,open('blocks.json','w'),ensure_ascii=False,indent=1)
for b in blocks:
    if b['hero']: print(round(b['s'],1),' / '.join(' '.join(y['w'] for y in l) for l in b['lines']))
print(len(blocks),'blocks,',sum(b['hero'] for b in blocks),'hero')
