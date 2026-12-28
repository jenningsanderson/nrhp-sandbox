#!/usr/bin/env python3
# 92001331 Wagner Creek School, Talent -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/92001331-*.pdf).
# 90x26ft hipped stucco-concrete, dark shingles, gable porches E/W, arched portal keystone, paired pilasters, 5-window classroom bands E, six-sided louvered belfry steep lead roof ball/spire; photos portal/front
# Match: LOBE/merged: old d7349ea0 contains exact 8448 Wagner Creek, 367m2 articulated porches+NE addition vs 217m2 main; 6ace8f20 same-address fragment and 0998349e 8394 rejected
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
import sys,math
sys.path.insert(0,'conflation/oregon-jackson-marion/scripts'); sys.path.insert(0,'pipeline/manual')
from _builder import B,finish,ROOT,HERE
from _helpers import *
REF='92001331'; EAVE=4.8; TOTAL=11.5; AZ=75
b=B(REF,wall=(0.80,0.74,0.64),roof=(0.28,0.27,0.26),trim=(0.90,0.86,0.78))
volume(b,4.8,'hip',8.0); band(b,0,0.7,'stone',0.1); band(b,4.4,4.85,'trim',0.16)
panels(b,1,5,1.4,3.9,w=1.25); panels(b,16,3,1.4,3.9,w=1.1,doors={1})
arch_front(b,16,t=0.5,w=3.4,h0=0.2,h1=4.6)
# JUDGE r1: belfry enlarged
spire(b,b.cx,b.cy,6.8,9.8,r=1.7)
n=sys.argv[1] if len(sys.argv)>1 else '1'
county='jackson' if REF in ('86002921','96000172','90000280','82003727','80003319','88001115','91000043','92000664','92001328','98000626','82001506','80003318','96000629','91000168','92001331','81000492') else 'marion'
from _builder import CHOSEN
finish(b,ROOT/f'models/oregon/{county}/models-by-gers/{CHOSEN[REF][0]}.gltf',f'{REF}-render{n}.png',az=AZ)
