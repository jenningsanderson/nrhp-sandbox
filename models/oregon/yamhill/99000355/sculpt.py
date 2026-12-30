#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 99000355 Paulson--Gregory House, Newberg -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 2st American Foursquare/Prairie yellow brick hollow tile, east front, hip roof boxed overhang eaves, off-centre hip porch brick columns; photo east/side.
# Footprint-rooted on Overture GERS aa88fbf7-d740-4d79-bd84-ee123ea6a34c (queue area 143 m2, height None, floors None, score 78.6).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'aa88fbf7-d740-4d79-bd84-ee123ea6a34c','version':2,
  'outline':[[-122.973254,45.296441],[-122.973254,45.296347],[-122.973079,45.296347],[-122.973079,45.296441],[-122.973254,45.296441]]},
]
footprints.use(FOOTPRINTS, name='Paulson--Gregory House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='99000355'; AZ=90; EAVE=7.0; TOTAL=9.4; FLOORS=2
b=B(REF,wall=(0.78, 0.64, 0.42),roof=(0.38, 0.35, 0.32),trim=(0.88, 0.82, 0.7),accent=(0.45, 0.34, 0.26))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.1,arch=False,storefront=False,win_h=1.6)
porch_front(b,FRONT,0.68,2.5,3.2,4)
dormers_front(b,FRONT,1,EAVE,TOTAL)
chimneys(b,1,TOTAL)
# independent review fix: off-centre hip porch enlarged + boxed-eave trim band per east photo
band(b,EAVE-0.5,EAVE-0.05,'trim',0.18)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer
finish(b,EAVE,TOTAL,evidence='2st American Foursquare/Prairie yellow brick hollow tile, east front, hip roof boxed overhang eaves, off-centre hip porch brick columns; photo east/side',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height None')
