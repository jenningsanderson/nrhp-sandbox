#!/usr/bin/env python3
# 82003736 Queen of Angels Priory, Mount Angel -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/82003736-*.pdf).
# 4st brick convent main 37x120ft high stuccoed basement, Mansard attic dormers, west front 5 bays each side central hip pavilion, segmental/round-arch sash, porch deck, square louvered belfry spire cross, 1902/1913 U wings; photos west/north/south
# Match: LOBE/complex: old 19541ce6 contains exact 840 S Main 2311m2 articulated main+U wings; main lobe west delineated in polygon, wings modelled lower. 3afd75ad fragment rejected
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
import sys,math
sys.path.insert(0,'conflation/oregon-jackson-marion/scripts'); sys.path.insert(0,'pipeline/manual')
from _builder import B,finish,ROOT,HERE
from _helpers import *
REF='82003736'; EAVE=13.2; TOTAL=21.7; AZ=265 # JUDGE r1: azimuth to west front
b=B(REF,wall=(0.58,0.36,0.28),roof=(0.30,0.28,0.27),trim=(0.84,0.78,0.68))
# wings/complex lower volume on full articulated footprint
volume(b,9.0,'flat')
# main block lobe: text-dimension 37x120ft prism rooted on west lobe of polygon
# JUDGE r2: clipped-lobe panels clustered/mansard flat; main prism + west bays instead
_mp=rect(2,12,11.3,36.6); b.set_pts(_mp); volume(b,13.2,'mansard',16.8); band(b,0,1.4,'stone',0.12)
for h0 in (2.0,5.4,8.8,12.0): panels(b,3,11,h0,h0+2.2,w=1.0,arch=(h0>8))
spire(b,2,12,14.5,19.0,r=2.0)
dormer(b,-2,0,14.2,w=1.2,d=1.3,h=1.1,yaw=3.14); dormer(b,-2,24,14.2,w=1.2,d=1.3,h=1.1,yaw=3.14)
n=sys.argv[1] if len(sys.argv)>1 else '1'
county='jackson' if REF in ('86002921','96000172','90000280','82003727','80003319','88001115','91000043','92000664','92001328','98000626','82001506','80003318','96000629','91000168','92001331','81000492') else 'marion'
from _builder import CHOSEN
finish(b,ROOT/f'models/oregon/{county}/models-by-gers/{CHOSEN[REF][0]}.gltf',f'{REF}-render{n}.png',az=AZ)
