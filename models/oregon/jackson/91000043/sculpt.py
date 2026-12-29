#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91000043 Corning Court Ensemble, Medford -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: Corning Court ensemble 5 houses 1906-26 Colonial/Mission; modelled one gabled house with dormers/porch from photos.
# Footprint-rooted on Overture GERS 24cb05d4-1b20-43ef-9039-c8deaad4fa8d (queue area 486 m2, height None, floors None, score 78.5).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_builder import B
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='91000043'; AZ=180; EAVE=5.2; TOTAL=8.2; FLOORS=2
b=B(REF,wall=(0.8, 0.76, 0.68),roof=(0.36, 0.33, 0.3),trim=(0.92, 0.9, 0.84),accent=(0.36, 0.32, 0.28))
FRONT=front_edge(b,AZ)
# longest edge facing within 60deg of AZ (segmented facade fix)
cands=[]
for i,(a,c) in enumerate(b.edges()):
 L=math.hypot(c[0]-a[0],c[1]-a[1]); n,_=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
 d=min(abs(eaz-AZ),360-abs(eaz-AZ))
 if d<60 and L>2.5: cands.append((L,i))
if cands: FRONT=max(cands)[1]
a,c=b.edges()[FRONT]; NORM,_=b.outward(a,c); _L=math.hypot(c[0]-a[0],c[1]-a[1]); EDGE_DIR=[(c[0]-a[0])/_L,(c[1]-a[1])/_L]
b.walls(EAVE)
band(b,0,0.45,'stone',0.1)
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.05,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,0.8,2.0,3.2,5)
dormers_front(b,FRONT,2,EAVE,TOTAL)
chimneys(b,1,TOTAL)
# independent review fix: held confirmed (5-house ensemble merged footprint); gable pediment added to held model
pediment_front(b,FRONT,EAVE,TOTAL-0.5,0.5,0.7)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer
finish(b,EAVE,TOTAL,evidence='Corning Court ensemble 5 houses 1906-26 Colonial/Mission; modelled one gabled house with dormers/porch from photos',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=True,held_reason='HELD ensemble footprint 486m2/20x36m merges multiple of 5 houses; one volume cannot represent ensemble, needs split/rematch',mismatch='ensemble-merged-houses',materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height None')
