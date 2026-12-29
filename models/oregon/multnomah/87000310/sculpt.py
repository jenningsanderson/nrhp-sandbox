#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 87000310 Pipes, Martin Luther, House, Portland -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 1.5st English Cottage rough stucco steep bellcast gables weatherboard gable ends, east central gable recessed entry cross beams, T-plan living wing west bay; photo entrance/front.
# Footprint-rooted on Overture GERS fecfeef3-1e1b-41db-9e7b-b6aeb734b557 (queue area 187 m2, height 5.6, floors 2, score 78.0).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_builder import B
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='87000310'; AZ=90; EAVE=5.0; TOTAL=8.8; FLOORS=1
b=B(REF,wall=(0.88, 0.84, 0.76),roof=(0.36, 0.32, 0.28),trim=(0.7, 0.62, 0.52),accent=(0.4, 0.34, 0.28))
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
b.gable_roof(EAVE,TOTAL,axis=NORM)
openings(b,FRONT,FLOORS,EAVE,spacing=3.0,w=1.05,arch=False,storefront=False,win_h=1.45)
porch_front(b,FRONT,0.45,1.9,3.0,3)
dormers_front(b,FRONT,1,EAVE,TOTAL)
chimneys(b,1,TOTAL)
# independent review fix: east central-gable pediment + entry porch deepened per photo/Sec7
pediment_front(b,FRONT,EAVE,TOTAL-0.3,0.6,0.9)
porch_front(b,FRONT,0.5,2.4,3.0,3)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer; dormers_front(b,FRONT,2 -> dormers_front(b,FRONT,1
finish(b,EAVE,TOTAL,evidence='1.5st English Cottage rough stucco steep bellcast gables weatherboard gable ends, east central gable recessed entry cross beams, T-plan living wing west bay; photo entrance/front',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 5.6')
