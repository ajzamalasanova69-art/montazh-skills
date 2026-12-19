import json, numpy as np, soundfile as sf
x,sr=sf.read('media/voice16.wav'); hop=int(sr*0.01)
n=len(x)//hop; db=20*np.log10(np.sqrt((x[:n*hop].reshape(n,hop)**2).mean(1))+1e-9)
thr=np.percentile(db,75)-27
W=json.load(open('words.json'))
T=[w['t'] for w in W]   # original whisper-aligned
new=T[:]
moved=[]
for i in range(len(W)):
    a=int(new[i]*100); b=int((T[i+1] if i+1<len(W) else T[i]+1.5)*100)
    b=min(b,a+150,n)
    q=db[a:b]<thr
    # find silence run >=20 frames
    j=0;run=0;start=None
    while j<len(q):
        if q[j]:
            run+=1
            if run>=20 and start is None: start=j-run+1
        else:
            if start is not None: break
            run=0
        j+=1
    if start is not None and j<len(q):
        speech_before=(~q[:start]).sum()
        if speech_before<=15:
            nt=(a+j)/100
            moved.append((W[i]['w'],T[i],nt)); new[i]=nt
            # push following words that would now be earlier
            k=i+1
            while k<len(W) and new[k]<new[k-1]+0.08: new[k]=new[k-1]+0.08; k+=1
for w,t in zip(W,new): w['t0']=w['t']; w['t']=round(t,2)
json.dump(W,open('words.json','w'),ensure_ascii=False,indent=0)
print(len(moved),'moved, mean',round(np.mean([m[2]-m[1] for m in moved]),2))
for m in moved: print(f'{m[0]:>14} {m[1]:7.2f} -> {m[2]:7.2f}')
