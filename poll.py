import json,os,urllib.request
D=os.path.dirname(os.path.abspath(__file__));R=os.path.join(D,'resultados.jsonl');S=os.path.join(D,'.vistos')
seen=set(open(S).read().split()) if os.path.exists(S) else set()
data=urllib.request.urlopen('https://ntfy.sh/yb-c717606f98fcf0cf/json?poll=1&since=all',timeout=20).read().decode()
new=0
with open(R,'a') as f:
  for line in data.splitlines():
    m=json.loads(line)
    if m.get('event')!='message' or m['id'] in seen: continue
    try: d=json.loads(m['message'])
    except Exception: continue
    if 'test' in d: seen.add(m['id']); continue
    d['recibido']=m['time']; f.write(json.dumps(d,ensure_ascii=False)+'\n'); seen.add(m['id']); new+=1
open(S,'w').write('\n'.join(seen))
print(new)
