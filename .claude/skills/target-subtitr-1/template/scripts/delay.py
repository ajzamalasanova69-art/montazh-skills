# Бардык убакыттарды +0.12 с кечиктирет (сөз эрте чыкпасын). python3 scripts/delay.py blocks.json 0.12
import json,sys
f=sys.argv[1]; D=float(sys.argv[2]) if len(sys.argv)>2 else 0.12
B=json.load(open(f))
def sh(o):
    if isinstance(o,dict):
        for k,v in o.items():
            if k in('t','t2','s','e') and isinstance(v,(int,float)): o[k]=round(v+D,3)
            else: sh(v)
    elif isinstance(o,list):
        for x in o: sh(x)
sh(B); json.dump(B,open(f,'w'),ensure_ascii=False,indent=1); print('ok',len(B))
