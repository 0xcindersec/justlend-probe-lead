import json, urllib.request, urllib.error, time, os, re

def get(url, timeout=30):
    req = urllib.request.Request(url, headers={'Content-Type':'application/json','User-Agent':'curl/8','Accept':'*/*'})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode('utf-8','replace')
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode('utf-8','replace')[:400]
    except Exception as e:
        return -1, str(e)

TARGETS = {
 'del_USD1':'TRo2exz6ZHn6W3Ey3G93FnzhWvjLPUcR2B','del_sTRX':'TCyNbCipGbAybb8rG4aatEoEnfuYpVYCPP',
 'del_wstUSDT':'TUx4cV8FQNR5W4FhtF7mHZwaJMoco2464o','del_WBTC':'TDwUJqxB1962DSfKHWMnEu1sWMGGRvHDB5',
 'del_BTT':'TH3x5EqLnPduHNX41MaCCb2UfnfFMLuYwe','del_USDD':'TLrEfG4QCbax8MTYgZzmjj4gE8RPVNvUn4',
 'del_ETHB':'TS9fVh58y2RMDnpucgXkbfZhAJxmGafGqe','del_USDT':'TLjn59xNM7VEK6VZ3VQ8Y1ipxsdsFka5wZ',
 'del_ETH':'TQBvTVisiceDvsQVbLbcYyWQGWP7wtaQnc','del_BTC':'TVsKSRgRoMcCp798qqRGesXRfzy2MzRjkR',
 'deleg_USDT':'TXJgMdjVX5dKiQaUi9QobwNxtSQaFqccvd','ce_sTRX_del':'TJQ9rbVe9ei3nNtyGgBL22Fuu2xYjZaLAQ',
 'comptroller_TETm1bMH':'TETm1bMHUm9135d5NmUgfkvqZQ4bk6DgWs','unitroller':'TGjYzgCyPobsNS9n6WcbdLVR9dH7mWqFx7',
 'oracle_proxy':'TGnYnSn4G9PgWFj7QQemh4YMZKp3fkympJ','oracle_impl':'TMiNCmvD3zdsv6mk7niBU6NPBzVNjYMQTV',
 'gov_impl':'TUeNh9BsYK44XePmAKZWg2rJuU7bSt5u','governor_old_impl':'TCiQTkxhzwSeXhRsNdHCvrxHRAvpjQn5Dt',
 'jTRX_ce':'TE2RzoSV3wFK99w6J9UnnZ4vLfXYoxvRwP',
}
os.makedirs('code', exist_ok=True)
for name,a in TARGETS.items():
    st, body = get(f"https://apilist.tronscanapi.com/api/contracts/code?contract={a}")
    open(f'code/{name}.json','w').write(body)
    try:
        d=json.loads(body); dd=d.get('data') or {}
        keys=list(dd.keys()) if isinstance(dd,dict) else str(type(dd))
        src = dd.get('source_code') or dd.get('sourceCode') or dd.get('code') or dd.get('source') if isinstance(dd,dict) else None
        print(name, a, st, len(body), 'keys=', str(keys)[:300], 'srclen=', len(src) if isinstance(src,str) else src)
    except Exception as e:
        print(name, st, len(body), body[:120], e)
    time.sleep(1.15)
