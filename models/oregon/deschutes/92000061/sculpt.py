#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 92000061 Stover, B. A. and Ruth, House, Bend -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 2st Tudor/English Cottage stucco+weatherboard, steep front+perpendicular gables, half-timber gable, grouped dormers, massive brick chimney, lava foundation; photo front entry.
# Footprint-rooted on Overture GERS 535cef6c-b732-46cf-9438-710df56c7e3b (queue area 127 m2, height None, floors None, score 78.7).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'535cef6c-b732-46cf-9438-710df56c7e3b','version':1,
  'outline':[[-121.318502,44.06099],[-121.318553,44.060907],[-121.318409,44.060862],[-121.318358,44.060945],[-121.318502,44.06099]]},
]
footprints.use(FOOTPRINTS, name='Stover, B. A. and Ruth, House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='92000061'; AZ=25; EAVE=5.8; TOTAL=9.4; FLOORS=2
b=B(REF,wall=(0.86, 0.82, 0.74),roof=(0.34, 0.3, 0.27),trim=(0.45, 0.36, 0.28),accent=(0.3, 0.26, 0.22))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.0,w=1.0,arch=False,storefront=False,win_h=1.45)
porch_front(b,FRONT,0.45,1.7,2.9,3)
dormers_front(b,FRONT,3,EAVE,TOTAL)
chimneys(b,2,TOTAL)
# independent review fix: steep front gable pediment + lava-stone base band per photo/Sec7
pediment_front(b,FRONT,EAVE,TOTAL-0.3,0.55,0.8)
band(b,0,0.9,'stone',0.14)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer
finish(b,EAVE,TOTAL,evidence='2st Tudor/English Cottage stucco+weatherboard, steep front+perpendicular gables, half-timber gable, grouped dormers, massive brick chimney, lava foundation; photo front entry',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height None')
