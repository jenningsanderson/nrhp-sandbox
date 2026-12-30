#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91000068 Sprouse, John A., Jr., House, Portland -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 2st Colonial wood shingle eaveless gable, west front projecting garage+maid wings, horizontal multi-pane windows, wide brick chimneys, belt course; photo west/rear.
# Footprint-rooted on Overture GERS d8966e4c-0b61-4875-9a05-0626923061e0 (queue area 246 m2, height 5.8, floors 2, score 78.0).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'d8966e4c-0b61-4875-9a05-0626923061e0','version':1,
  'outline':[[-122.708785,45.5294402],[-122.708793,45.5294495],[-122.7088894,45.5294113],[-122.7088571,45.5293701],[-122.7088098,45.5293872],[-122.7087997,45.5293752],[-122.7088412,45.5293582],[-122.7088352,45.5293516],[-122.7089127,45.5293204],[-122.7088683,45.5292646],[-122.7087889,45.5292945],[-122.7087827,45.5292838],[-122.7087448,45.5292953],[-122.7087285,45.5292714],[-122.7086513,45.5293106],[-122.7086914,45.5293544],[-122.7086632,45.5293697],[-122.7086954,45.5294069],[-122.7087199,45.529397],[-122.7087241,45.529405],[-122.7087623,45.5294488],[-122.708785,45.5294402]]},
]
footprints.use(FOOTPRINTS, name='Sprouse, John A., Jr., House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='91000068'; AZ=270; EAVE=6.4; TOTAL=8.8; FLOORS=2
b=B(REF,wall=(0.86, 0.82, 0.74),roof=(0.4, 0.36, 0.32),trim=(0.93, 0.9, 0.84),accent=(0.3, 0.3, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.25,arch=False,storefront=False,win_h=1.5)
bay_front(b,FRONT,1,EAVE,0.28,3.2)
porch_front(b,FRONT,0.4,1.8,3.0,3)
chimneys(b,2,TOTAL)
# independent review fix: belt course band + eaveless front-gable pediment per west photo
band(b,3.2,3.55,'trim',0.14)
pediment_front(b,FRONT,EAVE,TOTAL-0.4,0.55,0.7)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer
finish(b,EAVE,TOTAL,evidence='2st Colonial wood shingle eaveless gable, west front projecting garage+maid wings, horizontal multi-pane windows, wide brick chimneys, belt course; photo west/rear',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 5.8')
