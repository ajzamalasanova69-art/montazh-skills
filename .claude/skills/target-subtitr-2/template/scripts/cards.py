# words.json + style.json -> blocks.json  (python3 scripts/cards.py)
# style.json мисалы:
# {"end":55.5, "delay":0.12,
#  "hook_big":"жаман",                 0-сүйлөм хук, ушул сөз чоң көк (тамгалары түшөт)
#  "full":[3,6,10,16,20],              бул сүйлөмдөр толугу менен бир кадрда
#  "split":{"1":[2,2],"2":[1,2]},      калган сүйлөмдөрдү кантип бөлүү (сөз саны); жок болсо экиден
#  "blue":{"1":["чындыкты"]},          сейрек көк сөздөр (сүйлөм номери -> сөздөр)
#  "num":["6:00","2027-"]}             сандар — түз жоон көк шрифт
# Акыркы сүйлөм = финал: биринчи сөзү (ИНТЕНСИВ) абдан чоң көк.
import json,re
W=json.load(open('words.json')); C=json.load(open('style.json'))
D=C.get('delay',0.12); k=lambda w: re.sub(r'[«»"“”.,!?…]','',w).lower()
lines=sorted(set(w['line'] for w in W)); last=lines[-1]; out=[]
for li in lines:
    ws=[dict(w=re.sub(r'[«»"“”]','',w['w']),f='n',t=round(w['t']+D,3)) for w in W if w['line']==li]
    for x in ws:
        if k(x['w']) in C.get('blue',{}).get(str(li),[]): x['f']='b'
        if x['w'] in C.get('num',[]): x['f']='num'
    if li==lines[0]:
        for x in ws:
            if k(x['w'])==C.get('hook_big','').lower(): x['f']='soft'
        out.append(dict(kind='hook',s=ws[0]['t'],words=ws)); continue
    if li==last:
        ws[0]['f']='b'; out.append(dict(kind='para',big=True,s=ws[0]['t'],words=ws)); continue
    full=li in C.get('full',[])
    n=[len(ws)] if full else C.get('split',{}).get(str(li)) or [2]*(len(ws)//2)+([1] if len(ws)%2 else [])
    assert sum(n)==len(ws),(li,n,[x['w'] for x in ws])
    i=0
    for c in n: out.append(dict(kind='card',full=full,s=ws[i]['t'],words=ws[i:i+c])); i+=c
for i,b in enumerate(out): b['e']=out[i+1]['s'] if i+1<len(out) else C['end']
json.dump(out,open('blocks.json','w'),ensure_ascii=False,indent=1)
for b in out: print(f"{b['s']:6.2f}  "+' '.join(x['w'].upper() if x['f']!='n' else x['w'] for x in b['words']))
