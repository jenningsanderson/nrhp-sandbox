#!/usr/bin/env python3
"""Cache-first sequential NPS nomination fetch, 2s pauses, stop on 429."""
import json, time, urllib.request, urllib.error
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
CACHE=Path(__file__).parent/'cache'; CACHE.mkdir(exist_ok=True)
refs=['93000450','88001312','91000137','89000084','91000145','91000148','07001261','90000839','90000287','87000886','07000842','02001484','07001377','05000574','78002312','100011447','89001970','80003359','00000801','86003175']
queue={q['ref']:q for q in json.load(open(ROOT/'conflation/oregon/queue.json'))['queue']}
for ref in refs:
    for kind,url in [('Text',queue[ref]['nominationTextUrl']),('Photos',queue[ref]['nominationPhotosUrl'])]:
        dest=CACHE/f'{ref}-{kind}.pdf'
        if dest.exists() and dest.stat().st_size>1000:
            print(ref,kind,'cached',dest.stat().st_size); continue
        print(ref,kind,url,flush=True)
        req=urllib.request.Request(url,headers={'User-Agent':'NRHP-manual-models/1.0 (research)'})
        try:
            with urllib.request.urlopen(req,timeout=60) as r:
                data=r.read()
        except urllib.error.HTTPError as e:
            print(ref,kind,'HTTP',e.code)
            if e.code==429: raise SystemExit('429 stop')
            continue
        dest.write_bytes(data); print(ref,kind,len(data),data[:5])
        time.sleep(2)
print('done')
