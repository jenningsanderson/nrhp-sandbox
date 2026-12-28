#!/usr/bin/env python3
# 82003737 Farrar Building, Salem -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/82003737-*.pdf).
# 1st brick ~82x80ft square, 4 shop bays plate glass tile bulkheads recessed entries leaded transoms flat canopy, 5 pilasters, galvanized cornice arcade/frieze/cartouches, skylights; photos State/Liberty corner
# Match: REASSIGNED 35870537 648m2 25.4x25.7m contains 363-367 State (351-373 range) vs 25.0x24.4m; old 37a3cab8 named Gray Building contains 393 rejected, 2088d0ba 381 rejected
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
import sys,math
sys.path.insert(0,'conflation/oregon-jackson-marion/scripts'); sys.path.insert(0,'pipeline/manual')
from _builder import B,finish,ROOT,HERE
from _helpers import *
REF='82003737'; EAVE=5.6; TOTAL=6.9; AZ=290
b=B(REF,wall=(0.74,0.62,0.50),roof=(0.34,0.32,0.30),trim=(0.86,0.80,0.70))
volume(b,5.6,'flat'); band(b,4.6,5.75,'trim',0.3)
storefront(b,0,4,h=4.2,w=2.6); storefront(b,3,4,h=4.2,w=2.6)
panels(b,1,5,1.2,4.0,w=1.4); panels(b,2,5,1.2,4.0,w=1.4)
# JUDGE r1: monitor rendered as V; skylight slab instead
b.box('glass',b.cx,b.cy,5.7,6.15,9,9,yaw=-0.35)
n=sys.argv[1] if len(sys.argv)>1 else '1'
county='jackson' if REF in ('86002921','96000172','90000280','82003727','80003319','88001115','91000043','92000664','92001328','98000626','82001506','80003318','96000629','91000168','92001331','81000492') else 'marion'
from _builder import CHOSEN
finish(b,ROOT/f'models/oregon/{county}/models-by-gers/{CHOSEN[REF][0]}.gltf',f'{REF}-render{n}.png',az=AZ)
