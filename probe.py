import json, urllib.request, urllib.error, time, os, hashlib
def post(url, data, timeout=30):
    req = urllib.request.Request(url, data=json.dumps(data).encode(), headers={'Content-Type':'application/json','User-Agent':'curl/8'})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r: return r.status, r.read().decode('utf-8','replace')
    except urllib.error.HTTPError as e: return e.code, e.read().decode('utf-8','replace')[:400]
    except Exception as e: return -1, str(e)
os.makedirs('code3', exist_ok=True)
for name,a in {'gov_live':'TUeNh9BsYK44XePmFAuKZWg2rJuU7bSt5u','gov_scope':'TCiQTkxhzwSeXhRsNdHCvrxHRAvpjQn5Dt','wjst':'TXk9LnTnLN7oH96H3sKxJayMxLxR9M4ZD6'}.items():
    st, body = post('https://apilist.tronscanapi.com/api/solidity/contract/info', {'contractAddress': a})
    open(f'code3/{name}.json','w').write(body)
    try:
        d=json.loads(body); dd=d.get('data') or {}
        print('info', name, a[:6], st, 'status',dd.get('status'), 'name',dd.get('contract_name'))
    except Exception as e: print('info', name, st, body[:120])
    time.sleep(1.1)
for name,a in {'gov_live':'TUeNh9BsYK44XePmFAuKZWg2rJuU7bSt5u','gov_scope':'TCiQTkxhzwSeXhRsNdHCvrHRAvpjQn5Dt'}.items():
    st, body = post('https://api.trongrid.io/wallet/getcontract', {'value': a, 'visible': True})
    try:
        d=json.loads(body); bc=d.get('bytecode','')
        print('gc', name, st, 'name',d.get('name'), 'bclen', len(bc), 'sha', hashlib.sha256(bc.encode()).hexdigest()[:16], 'nfns', len((d.get('abi') or {}).get('entrys',[])))
    except Exception as e: print('gc', name, st, body[:120])
    time.sleep(1.0)
