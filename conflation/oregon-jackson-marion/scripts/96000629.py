#!/usr/bin/env python3
# 96000629 Medford Southern Pacific Depot -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/96000629-*.pdf).
# 1910 1st depot central 48x64ft8 + N baggage/S boiler wings 34ft4 wide, 48x126ft, 6/12 red terra-cotta S-tile hip, 7ft eaves outriggers, buff pebble-dash stucco rusticated red brick; photos trackside
# Match: LOBE/merged: old 3c575643 contains exact 147 N Front, named Old Spaghetti Factory, 903m2 17.5x54.5m vs 14.6x38.4m walls/42.7 eaves, central length oversize; c1c10941 142 rejected
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
import sys,math
sys.path.insert(0,'conflation/oregon-jackson-marion/scripts'); sys.path.insert(0,'pipeline/manual')
from _builder import B,finish,ROOT,HERE
from _helpers import *
REF='96000629'; EAVE=4.6; TOTAL=8.2; AZ=35
b=B(REF,wall=(0.78,0.68,0.54),roof=(0.55,0.30,0.22),trim=(0.52,0.28,0.22))
volume(b,4.6,'hip',8.2); band(b,0,1.0,'brick',0.12); band(b,4.3,4.75,'trim',0.3)
panels(b,10,9,1.3,3.6,w=1.15,doors={4}); panels(b,4,9,1.3,3.6,w=1.15)
porch_cols(b,10,width_frac=0.94,h=4.3,depth=2.2,ncols=9)  # platform eave
b.chimney(8,-8,h=9.0)
n=sys.argv[1] if len(sys.argv)>1 else '1'
county='jackson' if REF in ('86002921','96000172','90000280','82003727','80003319','88001115','91000043','92000664','92001328','98000626','82001506','80003318','96000629','91000168','92001331','81000492') else 'marion'
from _builder import CHOSEN
finish(b,ROOT/f'models/oregon/{county}/models-by-gers/{CHOSEN[REF][0]}.gltf',f'{REF}-render{n}.png',az=AZ)
