import json, urllib.request, urllib.error, time, os
def post(url, data, timeout=30):
    req = urllib.request.Request(url, data=json.dumps(data).encode(), headers={'Content-Type':'application/json','User-Agent':'curl/8'})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r: return r.status, r.read().decode('utf-8','replace')
    except urllib.error.HTTPError as e: return e.code, e.read().decode('utf-8','replace')[:400]
    except Exception as e: return -1, str(e)
T = {
 'dlg_USDT':'TXJgMdjVX5dKiQaUi9QobwNxtSQaFqccvd','dlg_wBTC':'TVyvpmaVmz25z2GaXBDDjzLZi5iR5dBzGd','dlg_sTRX':'TJQ9rbVe9ei3nNtyGgBL22Fuu2xYjZaLAQ',
 'del_USDT':'TLjn59xNM7VEK6VZ3VQ8Y1ipxsdsFka5wZ','del_ETH':'TQBvTVisiceDvsQVbLbcYyWQGWP7wtaQnc','del_BTC':'TVsKSRgRoMcCp798qqRGesXRfzy2MzRjkR',
 'del_JST':'TQ2sbnmxtR7jrNk4nxz2A8f9sneCqmk6SB','del_SUN':'TM82erAZJSP7NKc17JdTnzVC8WKJHismWB',
 'del_USD1':'TRo2exz6ZHn6W3Ey3G93FnzhWvjLPUcR2B','del_sTRX':'TCyNbCipGbAybb8rG4aatEoEnfuYpVYCPP','del_wstUSDT':'TUx4cV8FQNR5W4FhtF7mHZwaJMoco2464o',
 'del_WBTC':'TDwUJqxB1962DSfKHWMnEu1sWMGGRvHDB5','del_BTT':'TH3x5EqLnPduHNX41MaCCb2UfnfFMLuYwe','del_USDD':'TLrEfG4QCbax8MTYgZzmjj4gE8RPVNvUn4',
 'del_ETHB':'TS9fVh58y2RMDnpucgXkbfZhAJxmGafGqe',
 'comptroller_live':'TETm1bMHUm9135d5NmUgfkvqZQ4bk6DgWs','comptroller_docsold':'TB23wYojvAsSx6gR8ebHiBqwSeABiBMPAr','comptroller_scope':'TCtzg2CQsAuLkSxrGjFGbHVwKvv95W9C8e',
 'govimpl_live':'TUeNh9BsYK44XePmFAuKZWg2rJuU7bSt5u','govimpl_scope':'TCiQTkxhzwSeXhRsNdHCvrxHRAvpjQn5Dt',
 'oracle_proxy_live':'TGnYnSn4G9PgWFj7QQemh4YMZKp3fkympJ','oracle_impl_live':'TMiNCmvD3zdsv6mk7niBU6NPBzVNjYMQTV',
 'oracle_proxy_scope':'TCKp2AzuhzV4B4Ahx1ej4mvQgHZ1kH7F7k','oracle_impl_scope':'TD8bq1aFY8yc9nsD2rfqqJGDtkh7aPpEpr',
 'ce_jTRX':'TE2RzoSV3wFK99w6J9UnnZ4vLfXYoxvRwP','unitroller':'TGjYzgCyPobsNS9n6WcbdLVR9dH7mWfx7'.replace('mWfx7','mWqFx7'),
}
os.makedirs('code2', exist_ok=True)
for name,a in T.items():
    st, body = post('https://apilist.tronscanapi.com/api/solidity/contract/info', {'contractAddress': a})
    open(f'code2/{name}.json','w').write(body)
    try:
        d=json.loads(body); dd=d.get('data') or {}
        cc=dd.get('contract_code') if isinstance(dd,dict) else None
        # contract_code may be list of {name, code} or string
        if isinstance(cc, list):
            print(name, a, st, len(body), 'status',dd.get('status'),'cc_list',len(cc), [ (x.get('name'), len(x.get('code','')) if isinstance(x,dict) else 0) for x in cc][:5])
        elif isinstance(cc,str):
            print(name, a, st, len(body), 'status',dd.get('status'),'cc_str_len',len(cc))
        else:
            print(name, a, st, len(body), 'keys', list(dd.keys())[:12] if isinstance(dd,dict) else d)
    except Exception as e: print(name, st, body[:150], e)
    time.sleep(1.1)
