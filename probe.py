import json, urllib.request, urllib.error, time

def get(url, data=None, timeout=25, headers=None):
    h={'Content-Type':'application/json','User-Agent':'curl/8'}
    if headers: h.update(headers)
    req = urllib.request.Request(url, data=json.dumps(data).encode() if data is not None else None, headers=h)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode('utf-8','replace')
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode('utf-8','replace')[:400]
    except Exception as e:
        return -1, str(e)

TRON='https://api.trongrid.io'
def trig(addr, selector, params=None, visible=True):
    # triggerconstantcontract
    body={"owner_address": addr, "contract_address": addr, "function_selector": selector, "parameter": params or "", "visible": True}
    return get(TRON+'/wallet/triggerconstantcontract', body)

def sel(sig):
    # keccak256 not needed: hardcode selectors computed offline
    return sig

ADDRS = {
 'USD1_deleg':'TRo2exz6ZHn6W3Ey3G93FnzhWvjLPUcR2B','sTRX_del':'TCyNbCipGbAybb8rG4aatEoEnfuYpVYCPP',
 'wstUSDT_del':'TUx4cV8FQNR5W4FhtF7mHZwaJMoco2464o','WBTC_del':'TDwUJqxB1962DSfKHWMnEu1sWMGGRvHDB5',
 'BTT_del':'TH3x5EqLnPduHNX41MaCCb2UfnfFMLuYwe','USDD_del':'TLrEfG4QCbax8MTYgZzmjj4gE8RPVNvUn4',
 'ETHB_del':'TS9fVh58y2RMDnpucGXkbfZhAJxmGafGqe','USDT_del':'TLjn59xNM7VEK6VZ3VQ8Y1ipxsdsFka5wZ',
 'jBTT_dlg':'TUaUHU9Dy8x5yNi1pKnFYqHWojot61Jfto','jWBTC_dlg':'TVyvpmaVmz25z2GaXBDDjzLZi5iR5dBzGd',
 'jETHB_dlg':'TWBxQMb6RD3qmkXUXpNwVCYbL8SHNreru6','jETH_dlg':'TR7BUFRQeq1w5jAZf1FKx85SHuX6PfMqsV',
 'jUSDT_dlg':'TXJgMdjVX5dKiQaUi9QobwNxtSQaFqccvd','jsTRX_dlg':'TJQ9rbVe9ei3nNtyGgBL22Fuu2xYjZaLAQ',
 'jwstUSDT_dlg':'TD5SdLw5scR6mXgyMK2xKrFJpauDjpKqrW','jUSD1_dlg':'TBEKggwqFkrc4KckQVR9BLucAmQugafEZf',
 'jUSDD_dlg':'TKFRELGGoRgiayhwJTNNLqCNjFoLBh3Mnf',
}
IMPL_SEL='0x5c60da1b'   # implementation()
NAME_SEL='0x06fdde03'   # name()
SYM_SEL ='0x95d89b41'   # symbol()
UNDER_SEL='0x6f307dc3'  # underlying()
print("== delegator implementation() / delegate name() / underlying() ==")
for k,a in ADDRS.items():
    if not k.endswith('_dlg'):
        st, body = trig(a, IMPL_SEL)
        try:
            d=json.loads(body); cr=d.get('constant_result',[''])
            impl='0x'+cr[0][-40:] if cr else ''
            print(k, a, st, 'impl_word='+impl)
        except Exception as e:
            print(k, a, st, body[:200])
    time.sleep(0.4)
print("== delegate name()/symbol()/underlying() ==")
DELS = {'USD1_deleg':'TRo2exz6ZHn6W3Ey3G93FnzhWvjLPUcR2B','sTRX_del':'TCyNbCipGbAybb8rG4aatEoEnfuYpVYCPP',
 'wstUSDT_del':'TUx4cV8FQNR5W4FhtF7mHZwaJMoco2464o','WBTC_del':'TDwUJqxB1962DSfKHWMnEu1sWMGGRvHDB5',
 'BTT_del':'TH3x5EqLnPduHNX41MaCCb2UfnfFMLuYwe','USDD_del':'TLrEfG4QCbax8MTYgZzmjj4gE8RPVNvUn4',
 'ETHB_del':'TS9fVh58y2RMDnpucGXkbfZhAJxmGafGqe','USDT_del':'TLjn59xNM7VEK6VZ3VQ8Y1ipxsdsFka5wZ'}
def decode_str(hexstr):
    try:
        b=bytes.fromhex(hexstr)
        if len(b)>=64:
            off=int.from_bytes(b[0:32],'big'); ln=int.from_bytes(b[off:off+32],'big'); return b[off+32:off+32+ln].decode('utf-8','replace')
    except Exception: pass
    return ''
for k,a in DELS.items():
    st, body = trig(a, NAME_SEL)
    try: d=json.loads(body); nm=decode_str(d.get('constant_result',[''])[0])
    except Exception: nm='?'
    st2, body2 = trig(a, SYM_SEL)
    try: d2=json.loads(body2); sy=decode_str(d2.get('constant_result',[''])[0])
    except Exception: sy='?'
    print(k, 'name=',nm, 'symbol=',sy, 'http', st, st2)
    time.sleep(0.4)
