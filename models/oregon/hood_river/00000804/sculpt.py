#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 00000804 Colby, Ernest S. and Clara C., House, Hood River -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 2.5st vernacular Queen Anne, north front intersecting gables/hips pediment fishscale gables, wrap porch Tuscan posts, picture/leaded window; photo north.
# Footprint-rooted on Overture GERS bc8e69c8-d766-441f-b0ff-c6d38dfe957a (queue area 161 m2, height 5.773978233337402, floors None, score 78.4).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'bc8e69c8-d766-441f-b0ff-c6d38dfe957a','version':2,
  'outline':[[-121.524363,45.709895],[-121.524497,45.709892],[-121.52449,45.709753],[-121.524356,45.709757],[-121.524363,45.709895]]},
]
footprints.use(FOOTPRINTS, name='Colby, Ernest S. and Clara C., House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='00000804'; AZ=0; EAVE=6.8; TOTAL=9.8; FLOORS=2
b=B(REF,wall=(0.9, 0.88, 0.82),roof=(0.38, 0.35, 0.32),trim=(0.93, 0.9, 0.84),accent=(0.4, 0.36, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.1,w=1.05,arch=False,storefront=False,win_h=1.6)
porch_front(b,FRONT,0.98,2.6,3.3,7)
dormers_front(b,FRONT,1,EAVE,TOTAL)
chimneys(b,1,TOTAL)
# independent review fix: wrap porch deepened + front gable pediment per north photo
pediment_front(b,FRONT,EAVE,TOTAL-0.4,0.55,0.8)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer; axis=EDGE_DIR) -> axis=NORM)
finish(b,EAVE,TOTAL,evidence='2.5st vernacular Queen Anne, north front intersecting gables/hips pediment fishscale gables, wrap porch Tuscan posts, picture/leaded window; photo north',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 5.773978233337402')
