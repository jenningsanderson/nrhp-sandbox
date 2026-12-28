#!/usr/bin/env python3
# 80003353 R. C. Geer Farmhouse, Salem -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/80003353-*.pdf).
# Federal 2st front wing 36ft + 1.5st back wing total 63ft, shiplap, gable roofs, 8ft embracing porch W/N, rock foundation; photos east front/south
# Match: REASSIGNED/LOBE 4d2556f2 contains exact 12390 Sunnyview 414m2 articulated farmstead mass vs farmhouse ~19m long; old 4979e1d9 68m2 fragment rejected, 8d01f4ba neighbour rejected. Lobe delineation judge fit
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
import sys,math
sys.path.insert(0,'conflation/oregon-jackson-marion/scripts'); sys.path.insert(0,'pipeline/manual')
from _builder import B,finish,ROOT,HERE
from _helpers import *
REF='80003353'; EAVE=5.8; TOTAL=9.2; AZ=265 # JUDGE r1: azimuth to west front
b=B(REF,wall=(0.86,0.82,0.74),roof=(0.38,0.35,0.32),trim=(0.94,0.92,0.86))
# farmhouse lobe: western/central portion of farmstead polygon
b.lobe(xmin=-20,xmax=2); volume(b,5.8,'gable',9.2); band(b,0,0.55,'stone',0.09)
# JUDGE r1: porch was on south long edge; west front edge (normal ~180) instead
fe=max(range(len(b.edges())),key=lambda i:(b.outward(*b.edges()[i])[0][0]<-0.8)*b.outward(*b.edges()[i])[1])
panels(b,fe,4,0.9,2.8,w=0.95,doors={1}); panels(b,fe,4,3.9,5.5,w=0.9)
porch_cols(b,fe,width_frac=0.9,h=3.0,depth=2.4,ncols=5)
se=b.longest_edge(); panels(b,se,5,0.9,2.8,w=0.95)
b.chimney(-8,0,h=9.8); b.chimney(0,0,h=9.8)
n=sys.argv[1] if len(sys.argv)>1 else '1'
county='jackson' if REF in ('86002921','96000172','90000280','82003727','80003319','88001115','91000043','92000664','92001328','98000626','82001506','80003318','96000629','91000168','92001331','81000492') else 'marion'
from _builder import CHOSEN
finish(b,ROOT/f'models/oregon/{county}/models-by-gers/{CHOSEN[REF][0]}.gltf',f'{REF}-render{n}.png',az=AZ)
