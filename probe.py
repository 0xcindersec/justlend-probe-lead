import json, urllib.request, urllib.error, time

ADDRS = {
 'USD1_deleg':('TRo2exz6ZHn6W3Ey3G93FnzhWvjLPUcR2B','USD1_delegate'),
 'sTRX_del':('TCyNbCipGbAybb8rG4aatEoEnfuYpVYCPP','sTRX_delegate'),
 'wstUSDT_del':('TUx4cV8FQNR5W4FhtF7mHZwaJMoco2464o','wstUSDT_delegate'),
 'WBTC_del':('TDwUJqxB1962DSfKHWMnEu1sWMGGRvHDB5','WBTC_delegate'),
 'BTT_del':('TH3x5EqLnPduHNX41MaCCb2UfnfFMLuYwe','BTT_delegate'),
 'USDD_del':('TLrEfG4QCbax8MTYgZzmjj4gE8RPVNvUn4','USDD_delegate'),
 'ETHB_del':('TS9fVh58y2RMDnpucGXkbfZhAJxmGafGqe','ETHB_delegate'),
 'USDT_del':('TLjn59xNM7VEK6VZ3VQ8Y1ipxsdsFka5wZ','USDT_delegate'),
 'jTRX_impl':('TE2RzoSV3wFK99w6J9UnnZ4vLfXYoxvRwP','jTRX CEther (in scope)'),
}
def get(url, data=None, timeout=25):
    req = urllib.request.Request(url, data=json.dumps(data).encode() if data is not None else None,
        headers={'Content-Type':'application/json','User-Agent':'curl/8'})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode('utf-8','replace')
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode('utf-8','replace')[:300]
    except Exception as e:
        return -1, str(e)

print("== tronscan api contract probes ==")
for k,(a,name) in ADDRS.items():
    for url in (f"https://apilist.tronscanapi.com/api/contract?contract={a}",
                f"https://apilist.tronscanapi.com/api/contracts/code?contract={a}"):
        st, body = get(url)
        print(k, a, url.split('/api/')[1][:40], st, len(body), body[:160].replace('\n',' '))
        if st==200 and len(body)>200:
            try:
                d=json.loads(body)
                keys=list(d.keys()) if isinstance(d,dict) else type(d).__name__
                if isinstance(d,dict):
                    src = d.get('source_code') or d.get('sourceCode') or d.get('verified_source_code') or (d.get('contract') or {}).get('source_code') if isinstance(d.get('contract'),dict) else None
                    print('   keys:', str(keys)[:400], '| has_source:', bool(src), 'len_src:', len(src or ''))
            except Exception as e:
                print('   parse err', e)
        break  # only first endpoint per addr for now
        time.sleep(0.3)
