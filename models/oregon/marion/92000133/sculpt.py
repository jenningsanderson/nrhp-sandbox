#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 92000133 Paulus, Christopher, Building, Salem -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 2st brick/stucco Commercial 50x85ft 31ft south Court St facade, storefront leaded transoms awning, arched 2nd windows, parapet; historic photos.
# Footprint-rooted on Overture GERS 22b756f9-32eb-47cf-90a4-254a03b80063 (queue area 464 m2, height None, floors 3, score 78.4).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'22b756f9-32eb-47cf-90a4-254a03b80063','version':1,
  'outline':[[-123.0388883,44.9416816],[-123.0390173,44.9414244],[-123.0388342,44.9413785],[-123.0388293,44.9413895],[-123.0387053,44.9416356],[-123.0388883,44.9416816]]},
]
footprints.use(FOOTPRINTS, name='Paulus, Christopher, Building')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='92000133'; AZ=180; EAVE=9.4; TOTAL=10.2; FLOORS=2
b=B(REF,wall=(0.74, 0.66, 0.56),roof=(0.4, 0.38, 0.36),trim=(0.9, 0.86, 0.78),accent=(0.38, 0.34, 0.3))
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
flat_roof2(b,EAVE)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.1,arch=True,storefront=True,win_h=1.9)
awning_front(b,FRONT,4.4,0.96,2.3)
crests(b,FRONT,EAVE,7)
band(b,5.2,5.55,'trim',0.14)
# independent review fix: parapet band + deeper storefront awning per Court St photo/Sec7
band(b,EAVE-0.6,EAVE-0.05,'trim',0.2)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer
finish(b,EAVE,TOTAL,evidence='2st brick/stucco Commercial 50x85ft 31ft south Court St facade, storefront leaded transoms awning, arched 2nd windows, parapet; historic photos',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height None')
