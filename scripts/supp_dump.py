import json,sys
F='C:/Users/yuwei/AppData/Local/Temp/claude/eaf56eeb44fab2e3/f797b91e-f5c3-45d0-a3c9-c65a50325f96/scratchpad/flag.json'
pre,off,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
f=[x[0] for x in json.load(open(F,encoding='utf8')) if x[0].startswith(pre)]
q=json.load(open('src/data/questions.json',encoding='utf8'));m={x['id']:x for x in (q if isinstance(q,list) else q['questions'])}
print('total',len(f))
for i in f[off:off+n]:
    x=m[i]; print(f"## {i} ans={x['answer']}\n{x['text']}\n"+' | '.join(f"{k}:{v}" for k,v in x['options'].items())+f"\n{x["explanation"].split(chr(10),1)[-1].strip()[:600]}\n")
