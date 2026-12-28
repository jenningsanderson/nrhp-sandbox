#!/usr/bin/env python3
# 91000043 Corning Court Ensemble, Medford -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/91000043-*.pdf).
# Planned residential ensemble, 8 lots, Colonial Revival/Bungalow/English Cottage/Mission, weatherboard/shingle/stucco, matching setbacks; photos court views
# Match: ENSEMBLE attempt: old 24cb05d4 articulated (5/11 Corning+820 E Main) + 11/6/15/16 Corning polygons; 8-lot identity vs 5 polygons, old merges several houses - judge fit
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
import sys,math
sys.path.insert(0,'conflation/oregon-jackson-marion/scripts'); sys.path.insert(0,'pipeline/manual')
from _builder import B,finish,ROOT,HERE
from _helpers import *
REF='91000043'; EAVE=5.6; TOTAL=8.8; AZ=0
b=B(REF,wall=(0.80,0.74,0.64),roof=(0.38,0.34,0.30),trim=(0.92,0.89,0.82))
styles=[('gable',5.6,8.6),('hip',5.2,7.8),('gable',5.8,8.8),('hip',5.0,7.4),('gable',5.4,8.2)]
for i,(rk,ev,tot) in enumerate(styles):
 b.set_poly(i); volume(b,ev,rk,tot); band(b,0,0.45,'stone',0.07)
 fe=b.longest_edge(); panels(b,fe,4,0.9,2.6,w=0.95,doors={1}); panels(b,fe,3,3.6,5.0,w=0.9)
 porch_cols(b,fe,width_frac=0.55,h=2.9,depth=1.7,ncols=3)
n=sys.argv[1] if len(sys.argv)>1 else '1'
county='jackson' if REF in ('86002921','96000172','90000280','82003727','80003319','88001115','91000043','92000664','92001328','98000626','82001506','80003318','96000629','91000168','92001331','81000492') else 'marion'
from _builder import CHOSEN
finish(b,ROOT/f'models/oregon/{county}/models-by-gers/{CHOSEN[REF][0]}.gltf',f'{REF}-render{n}.png',az=AZ)
