import time, urllib.request, urllib.error
from pathlib import Path
refs="88001096 08001014 96000661 99000777 86000353 86003701 98001527 100008041 98001365 88001092 88001099 88001094 88001098 86000342 99000778 86003692 86000365 08000334 08000335 99000776".split()
cache=Path(__file__).parent/'cache'
for r in refs:
 for kind in ('Text','Photos'):
  out=cache/f'{r}-{kind}.pdf'
  if out.exists() and out.stat().st_size>1000: print('cache',out.name); continue
  url=f'https://npgallery.nps.gov/pdfhost/docs/NRHP/{kind}/{r}.pdf'
  try:
   req=urllib.request.Request(url,headers={'User-Agent':'NRHP-manual-models research'})
   with urllib.request.urlopen(req,timeout=60) as resp:
    data=resp.read(); print(r,kind,resp.status,len(data),flush=True)
   out.write_bytes(data)
  except urllib.error.HTTPError as e:
   print(r,kind,'HTTP',e.code,flush=True)
   if e.code==429: raise SystemExit('STOP 429')
  except Exception as e: print(r,kind,'ERR',e,flush=True)
  time.sleep(2)
