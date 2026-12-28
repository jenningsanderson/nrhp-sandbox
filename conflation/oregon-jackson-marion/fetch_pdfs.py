import subprocess,time,sys
from pathlib import Path
refs=['86002921','96000172','90000280','82003727','80003319','88001115','91000043','92000664','92001328','98000626','82001506','80003318','96000629','91000168','92001331','81000492','82003737','96001050','81000509','79002122','80003353','82003736']
for ref in refs:
 for kind in ('Text','Photos'):
  out=Path(f'cache/{ref}-{kind}.pdf')
  if out.exists() and out.stat().st_size>1000: print('cache',out); continue
  url=f'https://npgallery.nps.gov/pdfhost/docs/NRHP/{kind}/{ref}.pdf'
  r=subprocess.run(['curl','-sL','-w','%{http_code}','-o',str(out),url],capture_output=True,text=True)
  print(ref,kind,r.stdout,out.stat().st_size if out.exists() else 0,flush=True)
  if r.stdout.strip()=='429': print('429 STOP'); sys.exit(2)
  time.sleep(2)
