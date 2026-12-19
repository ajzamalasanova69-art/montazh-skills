import json, numpy as np, soundfile as sf
x,sr=sf.read('media/voice16.wav'); hop=int(sr*0.01)
n=len(x)//hop; db=20*np.log10(np.sqrt((x[:n*hop].reshape(n,hop)**2).mean(1))+1e-9)
thr=np.percentile(db,75)-19   # ~ -27 dB: real speech
W=json.load(open('words.json'))
moved=[]
for i,w in enumerate(W):
    t=w['t']; a=int(t*100)
    if db[a:a+8].mean()<thr:
        j=a
        while j<min(n,a+120) and not (db[j:j+4]>thr).all(): j+=1
        if j<a+120:
            nt=j/100; moved.append((w['w'],t,nt)); w['t']=nt
    if i>0 and w['t']<W[i-1]['t']+0.08: w['t']=round(W[i-1]['t']+0.08,2)
json.dump(W,open('words.json','w'),ensure_ascii=False,indent=0)
print(len(moved),'moved')
for m in moved: print(f'{m[0]:>14} {m[1]:7.2f} -> {m[2]:7.2f}')
