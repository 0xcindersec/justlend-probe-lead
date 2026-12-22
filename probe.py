import json, urllib.request, urllib.error, time

def get(url, data=None, timeout=25):
    req = urllib.request.Request(url, data=json.dumps(data).encode() if data is not None else None,
        headers={'Content-Type':'application/json','User-Agent':'curl/8','Accept':'*/*'})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode('utf-8','replace')
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode('utf-8','replace')[:300]
    except Exception as e:
        return -1, str(e)

TRON='https://api.trongrid.io'
A='TRo2exz6ZHn6W3Ey3G93FnzhWvjLPUcR2B'; IMPL='T9yD14Nj9j7xAB4dbGeiX9h8unkKHxuWwb'
# A. Tronscan metadata for proxy impl
st, body = get(f"https://apilist.tronscanapi.com/api/contract?contract={IMPL}")
print("META_IMPL", st, body[:1500])
time.sleep(1.2)
# B. getcontract for delegate and impl: print top-level keys + abi function names
for name,addr in (('DELEG',A),('IMPL',IMPL)):
    st, body = get(TRON+'/wallet/getcontract', {"value":addr,"visible":True})
    print("GC", name, st, len(body))
    try:
        d=json.loads(body); print("  keys:", list(d.keys())[:30])
        abi=d.get('abi') or {}
        ents=abi.get('entrys',[]) if isinstance(abi,dict) else []
        fns=[e.get('name') for e in ents if e.get('type')=='Function']
        print("  nfns:", len(fns), sorted(fns)[:80])
        print("  has bytecode key:", [k for k in d if 'code' in k.lower()], "len", {k:len(str(d[k])) for k in d if 'code' in k.lower()})
    except Exception as e: print('  err', e, body[:200])
    time.sleep(1.0)
# C. candidate source endpoints
cands = [
 f"https://apilist.tronscanapi.com/api/contract/source-code?contract={A}",
 f"https://apilist.tronscanapi.com/api/contract/sourceCode?contract={A}",
 f"https://apilist.tronscanapi.com/api/contract/source_code?contract={A}",
 f"https://apilist.tronscanapi.com/api/contract?contract={A}&source=true",
 f"https://apilist.tronscanapi.com/api/contract?contract={A}&type=source",
 f"https://apilist.tronscanapi.com/api/contracts/code?contract={A}",
 f"https://apilist.tronscanapi.com/api/contract/verify?contract={A}",
]
for u in cands:
    st, body = get(u)
    print("SRC?", st, len(body), u.split('?')[0].split('/api/')[1], body[:120].replace('\n',' '))
    time.sleep(1.0)
