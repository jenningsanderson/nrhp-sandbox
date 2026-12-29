#!/usr/bin/env python3
# 80003319 First National Bank, Vaupel Store and Oregon Hotel, Ashland -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/80003319-*.pdf).
# 1909 bank 60x30ft buff brick granite base pilasters deep cornice + 1910 Vaupel/Oregon Hotel 56x100ft plate-glass store, casements, 5 pilasters, common wall, E front; photos S/E historic
# Match: PAIR: old 599c8ac6 named First National Bank 290m2 + 4a1e24e5 named Vaupel Store/Oregon Hotel 510m2 16.7x30.5m=56x100ft; both modelled, GERS=bank polygon, Vaupel GERS recorded
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
import sys,math
sys.path.insert(0,'conflation/oregon-jackson-marion/scripts'); sys.path.insert(0,'pipeline/manual')
from _builder import B,finish,ROOT,HERE
from _helpers import *
REF='80003319'; EAVE=9.6; TOTAL=11.6; AZ=55
b=B(REF,wall=(0.76,0.66,0.50),roof=(0.34,0.32,0.30),trim=(0.88,0.84,0.76))
# bank (poly0)
volume(b,9.6,'flat'); band(b,0,0.9,'stone',0.12); band(b,8.9,9.75,'trim',0.28)
storefront(b,1,3,h=3.8,w=1.9); panels(b,1,4,5.2,8.4,w=1.1); panels(b,0,7,5.2,8.4,w=1.1)
# Vaupel/Oregon Hotel (poly1), taller
b.set_poly(1); volume(b,11.4,'flat'); band(b,4.2,4.55,'trim',0.16); band(b,10.7,11.55,'trim',0.28)
storefront(b,1,5,h=3.9,w=2.2); panels(b,1,5,5.4,7.6,w=1.2); panels(b,1,5,8.2,10.4,w=1.2); panels(b,0,7,5.4,10.4,w=1.1)
n=sys.argv[1] if len(sys.argv)>1 else '1'
county='jackson' if REF in ('86002921','96000172','90000280','82003727','80003319','88001115','91000043','92000664','92001328','98000626','82001506','80003318','96000629','91000168','92001331','81000492') else 'marion'
from _builder import CHOSEN
finish(b,ROOT/f'models/oregon/{county}/models-by-gers/{CHOSEN[REF][0]}.gltf',f'{REF}-render{n}.png',az=AZ)
