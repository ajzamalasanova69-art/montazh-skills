# subs.json ичиндеги ар бир сөзгө стиль берет (f):
#   n    — кадимки ак сөз (Montserrat)
#   tall — сары узун капс (Oswald, кыйшык)  ← маанилүү сөздөрдүн көбү
#   hand — кызыл Lobster + асты сызылат     ← hand.txt ичиндеги сөздөр (сезимдүү, жеке сөздөр)
#   big  — сары, андан да чоң
# python3 scripts/style.py
import json,re,os
S=json.load(open('subs.json'))
HAND=set(open('hand.txt').read().lower().split()) if os.path.exists('hand.txt') else set()
BIG=set(open('big.txt').read().lower().split()) if os.path.exists('big.txt') else set()
k=lambda w: re.sub(r'[^\w-]','',w).lower()
for c in S:
    for w in c['words']:
        w['f']='n'
        if k(w['w']) in HAND: w['f']='hand'
        elif k(w['w']) in BIG: w['f']='big'
        elif w['acc']: w['f']='tall'
json.dump(S,open('subs.json','w'),ensure_ascii=False,indent=1)
print('ok',sum(1 for c in S for w in c['words'] if w['f']!='n'),'маанилүү')
