import json, urllib.request, urllib.error, os
def post(url, data, timeout=30):
    req = urllib.request.Request(url, data=json.dumps(data).encode(), headers={'Content-Type':'application/json','User-Agent':'curl/8'})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r: return r.status, r.read().decode('utf-8','replace')
    except urllib.error.HTTPError as e: return e.code, e.read().decode('utf-8','replace')[:400]
    except Exception as e: return -1, str(e)
os.makedirs('code4', exist_ok=True)
st, body = post('https://api.trongrid.io/wallet/getcontract', {'value':'TUeNh9BsYK44XePmFAuKZWg2rJuU7bSt5u','visible':True})
open('code4/gov_live_getcontract.json','w').write(body)
d=json.loads(body)
fns=sorted(e.get('name') for e in (d.get('abi') or {}).get('entrys',[]) if e.get('type')=='Function')
print('gov_live nfns', len(fns)); print(','.join(fns))
print('has cancel:', 'cancel' in fns, 'castVote sigs:', [e.get('name') for e in (d.get('abi') or {}).get('entrys',[]) if e.get('name')=='castVote'])
