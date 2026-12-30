#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80003331 Heryford, William P., House, Lakeview -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 1st+attic brick Craftsman/Classical, east front massive gable portico balcony, wrap porch classical columns solid rail, modillions, intersecting gables; photo NE.
# Footprint-rooted on Overture GERS 21bd66a3-072c-495c-912e-121731861e03 (queue area 201 m2, height 5.739013195037842, floors None, score 78.6).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'21bd66a3-072c-495c-912e-121731861e03','version':4,
  'outline':[[-120.3462989,42.1885149],[-120.3464249,42.1885132],[-120.3464223,42.1884079],[-120.3462266,42.1884105],[-120.3462281,42.1884721],[-120.3462308,42.1884721],[-120.3462324,42.1885368],[-120.3462994,42.1885359],[-120.3462989,42.1885149]]},
]
footprints.use(FOOTPRINTS, name='Heryford, William P., House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='80003331'; AZ=90; EAVE=4.2; TOTAL=7.4; FLOORS=1
b=B(REF,wall=(0.6, 0.42, 0.34),roof=(0.36, 0.33, 0.3),trim=(0.9, 0.86, 0.78),accent=(0.35, 0.3, 0.26))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.0,w=1.05,arch=False,storefront=False,win_h=1.6)
porch_front(b,FRONT,0.98,2.6,3.1,7)
pediment_front(b,FRONT,EAVE,TOTAL-0.3,0.6,1.0)
chimneys(b,1,TOTAL)
# independent review fix: wrap porch widened/deepened + gable portico pediment enlarged per NE photo
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer
finish(b,EAVE,TOTAL,evidence='1st+attic brick Craftsman/Classical, east front massive gable portico balcony, wrap porch classical columns solid rail, modillions, intersecting gables; photo NE',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 5.739013195037842')
