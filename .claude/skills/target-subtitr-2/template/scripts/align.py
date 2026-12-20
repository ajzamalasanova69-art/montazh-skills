import json, re, difflib, sys
raw = json.load(open('media/words_raw.json'))
M = str.maketrans({'ә':'э','і':'и','ұ':'у','ү':'у','ө':'о','қ':'к','ғ':'г','ң':'н','һ':'х','ё':'е','й':'и','ч':'ш','ъ':'','ь':''})
def norm(s): return re.sub(r'[^a-zа-я0-9]','',s.lower().translate(M))
# whisper chars with times
wc=[];wt=[]
for a,b,t in raw:
    n=norm(t)
    for i,c in enumerate(n): wc.append(c); wt.append(a+(b-a)*i/max(len(n),1))
# user words (keep punctuation per line)
uw=[]
for li,line in enumerate(open('text.txt').read().strip().split('\n')):
    for tok in line.split():
        if norm(tok): uw.append([li,tok])
uc=[];owner=[]
for k,(li,tok) in enumerate(uw):
    n=norm(tok)
    # numbers spoken as words: treat digits loosely
    for c in n: uc.append(c); owner.append(k)
sm=difflib.SequenceMatcher(None,''.join(uc),''.join(wc),autojunk=False)
ut=[None]*len(uc)
for a,b,size in sm.get_matching_blocks():
    for i in range(size): ut[a+i]=wt[b+i]
starts=[None]*len(uw); hits=[0]*len(uw); lens=[0]*len(uw)
for i,k in enumerate(owner):
    lens[k]+=1
    if ut[i] is not None:
        hits[k]+=1
        if starts[k] is None: starts[k]=ut[i]- (i - owner.index(k))*0.06
# interpolate missing
known=[i for i,s in enumerate(starts) if s is not None]
for i in range(len(uw)):
    if starts[i] is None:
        p=max([j for j in known if j<i],default=None); n=min([j for j in known if j>i],default=None)
        if p is None: starts[i]=starts[n]
        elif n is None: starts[i]=starts[p]+0.3
        else: starts[i]=starts[p]+(starts[n]-starts[p])*(i-p)/(n-p)
# monotonic
for i in range(1,len(starts)):
    if starts[i]<starts[i-1]+0.05: starts[i]=starts[i-1]+0.05
out=[dict(t=round(starts[i],2),w=uw[i][1],line=uw[i][0],conf=round(hits[i]/lens[i],2)) for i in range(len(uw))]
json.dump(out,open('words.json','w'),ensure_ascii=False,indent=0)
for o in out:
    if o['conf']<0.5: print('LOW',o)
print(len(out),'words')
