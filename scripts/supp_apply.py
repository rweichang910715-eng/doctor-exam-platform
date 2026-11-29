import json,sys
# usage: supp_apply.py supp.json out_batch.json  -> appends **補充** section to current site explanation
s=json.load(open(sys.argv[1],encoding='utf8'))
q=json.load(open('src/data/questions.json',encoding='utf8'));m={x['id']:x for x in (q if isinstance(q,list) else q['questions'])}
out={}
for i,t in s.items():
    e=m[i]['explanation']
    if '**補充**' in e: e=e.split('\n\n**補充**')[0]
    out[i]=e.rstrip()+'\n\n**補充**\n\n'+t.strip()
json.dump(out,open(sys.argv[2],'w',encoding='utf8'),ensure_ascii=False,indent=2)
print(len(out))
