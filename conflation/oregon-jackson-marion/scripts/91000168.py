#!/usr/bin/env python3
# 91000168 Old Star Ranger Station Building -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/91000168-*.pdf).
# 1st wood-frame ranger office shiplap medium wood-shingle gable, projecting centre gable porch timber posts, 6/1 sash; residence/garage in complex; photos office main/left/right
# Match: LOBE/complex: old 0cec70ea named Star Ranger Station contains exact 6941 Upper Applegate, 522m2 cross merges office+residence/other; a4ad1f95 long polygon rejected. Office lobe delineation uncertain - judge fit
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
import sys,math
sys.path.insert(0,'conflation/oregon-jackson-marion/scripts'); sys.path.insert(0,'pipeline/manual')
from _builder import B,finish,ROOT,HERE
from _helpers import *
REF='91000168'; EAVE=3.6; TOTAL=6.8; AZ=60
b=B(REF,wall=(0.42,0.34,0.26),roof=(0.30,0.26,0.22),trim=(0.78,0.72,0.62))
# full complex footprint at low volume, office lobe raised NE
volume(b,3.4,'gable',6.2)
b.lobe(xmin=-2,ymin=2); volume(b,3.6,'gable',6.8); panels(b,0,3,0.9,2.6,w=0.95,doors={1})
porch_cols(b,0,width_frac=0.6,h=2.8,depth=1.7,ncols=3); gablet(b,0,t=0.5,w=3.2,h0=3.2,h=6.6)
n=sys.argv[1] if len(sys.argv)>1 else '1'
county='jackson' if REF in ('86002921','96000172','90000280','82003727','80003319','88001115','91000043','92000664','92001328','98000626','82001506','80003318','96000629','91000168','92001331','81000492') else 'marion'
from _builder import CHOSEN
finish(b,ROOT/f'models/oregon/{county}/models-by-gers/{CHOSEN[REF][0]}.gltf',f'{REF}-render{n}.png',az=AZ)
