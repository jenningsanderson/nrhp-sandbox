#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 79002041 Anthony, Herman, Farm, Canby -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 2st T-plan Queen Anne farmhouse, east entrance wrap veranda Tuscan columns, north polygonal bay, hip stem truncated corners, ell porch; farm outbuildings not modelled; photos house/outbuilding.
# Footprint-rooted on Overture GERS ad81339c-34e1-45a8-98f7-c5174ff41f29 (queue area 108 m2, height 6.2, floors None, score 78.0).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'ad81339c-34e1-45a8-98f7-c5174ff41f29','version':1,
  'outline':[[-122.6555804,45.2955793],[-122.6555894,45.2956117],[-122.6556821,45.2955989],[-122.6556583,45.2955131],[-122.6554906,45.2955363],[-122.6555054,45.2955896],[-122.6555804,45.2955793]]},
]
footprints.use(FOOTPRINTS, name='Anthony, Herman, Farm')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='79002041'; AZ=90; EAVE=6.4; TOTAL=9.0; FLOORS=2
b=B(REF,wall=(0.86, 0.82, 0.74),roof=(0.4, 0.37, 0.33),trim=(0.92, 0.89, 0.82),accent=(0.4, 0.35, 0.3))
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
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR,hip=True)
openings(b,FRONT,FLOORS,EAVE,spacing=3.1,w=1.05,arch=False,storefront=False,win_h=1.6)
porch_front(b,FRONT,0.98,2.6,3.3,7)
bay_front(b,FRONT,1,EAVE,0.25,3.3)
chimneys(b,2,TOTAL)
# independent review fix: wrap veranda deepened + polygonal bay enlarged per photos/Sec7
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer
finish(b,EAVE,TOTAL,evidence='2st T-plan Queen Anne farmhouse, east entrance wrap veranda Tuscan columns, north polygonal bay, hip stem truncated corners, ell porch; farm outbuildings not modelled; photos house/outbuilding',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 6.2')
