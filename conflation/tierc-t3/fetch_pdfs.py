import time, urllib.request, pathlib, shutil, glob
refs='80002425 96000546 80002426 100002041 70000362 70000363 100002298 90000990 74001096 97000253 85000994 84002452 01001014'.split()
cache=pathlib.Path('conflation/tierc-t3/cache'); cache.mkdir(parents=True,exist_ok=True)
for ref in refs:
    for kind in ('Text','Photos'):
        dest=cache/f'{ref}-{kind}.pdf'
        if dest.exists() and dest.stat().st_size>1000:
            print(ref,kind,'cached',dest.stat().st_size); continue
        # cache-first elsewhere
        hits=[h for h in glob.glob(f'conflation/**/cache/{ref}-{kind}.pdf',recursive=True) if 'tierc-t3' not in h]
        if hits:
            shutil.copy(hits[0],dest); print(ref,kind,'copied cache',hits[0],dest.stat().st_size); continue
        url=f'https://npgallery.nps.gov/pdfhost/docs/NRHP/{kind}/{ref}.pdf'
        print(ref,kind,'GET',url,flush=True)
        req=urllib.request.Request(url,headers={'User-Agent':'nrhp-manual-model-research/1.0'})
        try:
            with urllib.request.urlopen(req,timeout=60) as r:
                data=r.read(); print(' status',r.status,len(data),r.headers.get_content_type())
                if r.status==429: raise SystemExit('429 STOP')
                dest.write_bytes(data)
        except urllib.error.HTTPError as e:
            print(' HTTPError',e.code)
            if e.code==429: raise SystemExit('429 STOP')
            dest.write_bytes(b'')
        time.sleep(2)
