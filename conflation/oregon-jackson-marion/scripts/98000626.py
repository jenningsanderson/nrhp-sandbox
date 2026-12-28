#!/usr/bin/env python3
# 98000626 Whited House, Ashland -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/98000626-*.pdf).
# Queen Anne cottage 1.5st L 30x32ft, front-gable+jerkin wing, shiplap, north front, veranda octagonal tent belvedere, cutaway bay, eyebrow dormer; photos front/gable
# Match: LOBE/merged: old ebb37530 contains exact 321 N Main, 134m2 10.1x13.3m vs 89m2+veranda/bay, rear ell/shed merged; f96fea71 325, ef1efe4d 317 rejected by address sequence
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
import sys,math
sys.path.insert(0,'conflation/oregon-jackson-marion/scripts'); sys.path.insert(0,'pipeline/manual')
from _builder import B,finish,ROOT,HERE
from _helpers import *
REF='98000626'; EAVE=4.6; TOTAL=8.6; AZ=260
b=B(REF,wall=(0.84,0.80,0.72),roof=(0.37,0.34,0.31),trim=(0.94,0.92,0.86))
volume(b,4.6,'gable',8.6); band(b,0,0.45,'stone',0.07)
panels(b,3,3,0.9,2.7,w=0.95,doors={1}); panels(b,3,2,3.6,5.2,w=0.9)
porch_cols(b,3,width_frac=0.8,h=2.9,depth=1.9,ncols=4)
gablet(b,3,t=0.5,w=3.4,h0=4.2,h=8.4); bay(b,0,t=0.45,w=2.6,depth=0.9,h0=0.3,h1=4.2)
# JUDGE r1: belvedere box overscaled; small octagonal tent only
cone(b,b.cx-3,b.cy+3,1.6,6.8,8.6,mat='roof',n=8)
n=sys.argv[1] if len(sys.argv)>1 else '1'
county='jackson' if REF in ('86002921','96000172','90000280','82003727','80003319','88001115','91000043','92000664','92001328','98000626','82001506','80003318','96000629','91000168','92001331','81000492') else 'marion'
from _builder import CHOSEN
finish(b,ROOT/f'models/oregon/{county}/models-by-gers/{CHOSEN[REF][0]}.gltf',f'{REF}-render{n}.png',az=AZ)
