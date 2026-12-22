import json, urllib.request, urllib.error, time

def get(url, data=None, timeout=25):
    req = urllib.request.Request(url, data=json.dumps(data).encode() if data is not None else None,
        headers={'Content-Type':'application/json','User-Agent':'curl/8'})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode('utf-8','replace')
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode('utf-8','replace')[:400]
    except Exception as e:
        return -1, str(e)

TRON='https://api.trongrid.io'
def trig(addr, sig, owner='TLntW9Z59LYY5KEi9cmwk3PKjQga828ird'):
    body={"owner_address": owner, "contract_address": addr, "function_selector": sig, "parameter": "", "visible": True}
    return get(TRON+'/wallet/triggerconstantcontract', body)

# 1. Tronscan full JSON for USD1 delegate
st, body = get("https://apilist.tronscanapi.com/api/contract?contract=TRo2exz6ZHn6W3Ey3G93FnzhWvjLPUcR2B")
print("TRONSCAN FULL", st, len(body)); print(body[:3000])
time.sleep(1.5)
# 2. getcontract raw
st, body = get(TRON+'/wallet/getcontract', {"value":"TRo2exz6ZHn6W3Ey3G93FnzhWvjLPUcR2B","visible":True})
print("GETCONTRACT", st, len(body)); print(body[:1200])
time.sleep(1.0)
# 3. delegators implementation()
DLGS = {'USD1':'TBEKggwqFkrc4KckQVR9BLucAmQugafEZf','sTRX':'TJQ9rbVe9ei3nNtyGgBL22Fuu2xYjZaLAQ',
 'wstUSDT':'TD5SdLw5scR6mXgyMK2xKrFJpauDjpKqrW','WBTC':'TVyvpmaVmz25z2GaXBDDjzLZi5iR5dBzGd',
 'BTT':'TUaUHU9Dy8x5yNi1pKnFYqHWojot61Jfto','USDD':'TKFRELGGoRgiayhwJTNNLqCNjFoLBh3Mnf',
 'ETHB':'TWBxQMb6RD3qmkXUXpNwVCYbL8SHNreru6','USDT':'TXJgMdjVX5dKiQaUi9QobwNxtSQaFqccvd'}
for k,a in DLGS.items():
    st, body = trig(a, "implementation()")
    try:
        d=json.loads(body); cr=d.get('constant_result') or []
        print(k, st, 'impl=0x'+cr[0][-40:] if cr else 'no-cr '+body[:200])
    except Exception as e: print(k, st, body[:200])
    time.sleep(0.5)
for k,a in DLGS.items():
    st, body = trig(a, "symbol()")
    try:
        d=json.loads(body); cr=d.get('constant_result') or ['']
        b=bytes.fromhex(cr[0]); off=int.from_bytes(b[0:32],'big'); ln=int.from_bytes(b[off:off+32],'big'); print(k,'symbol=',b[off+32:off+32+ln].decode())
    except Exception as e: print(k,'sym err', body[:200])
    time.sleep(0.5)
