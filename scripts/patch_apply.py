# usage: python patch_apply.py patches.json out_batch.json
# patches: {id: {"replace": "full new text (optional)", "ops": [[old,new],...], "append": "text for 補充 (optional)", "category": "..."}}
import json,sys
P=json.load(open(sys.argv[1],encoding='utf8'))
q=json.load(open('src/data/questions.json',encoding='utf8'));m={x['id']:x for x in q}
out={};cats={}
for k,v in P.items():
    e=v.get('replace',m[k]['explanation'])
    for old,new in v.get('ops',[]):
        if old not in e: sys.exit(f'NOT FOUND in {k}: {old[:40]}')
        e=e.replace(old,new,1)
    if v.get('append'):
        if '\n\n**補充**\n\n' in e: e=e.rstrip()+'\n'+v['append'].strip()
        else: e=e.rstrip()+'\n\n**補充**\n\n'+v['append'].strip()
    if e!=m[k]['explanation']: out[k]=e
    if v.get('category'): cats[k]=v['category']
json.dump(out,open(sys.argv[2],'w',encoding='utf8'),ensure_ascii=False,indent=1)
json.dump(cats,open(sys.argv[2].replace('.json','_cats.json'),'w',encoding='utf8'),ensure_ascii=False,indent=1)
print('explanations',len(out),'categories',len(cats))
