#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 97000583 Spies--Robinson House, Portland -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 2st Prairie brick, east front 3 bays ribbon casements, low hip broad eaves, 1st side wings/porch bays, string courses; photo east.
# Footprint-rooted on Overture GERS 59532f9a-1176-46b1-9dd7-368ce535484b (queue area 227 m2, height 7.9, floors 2, score 78.8).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'59532f9a-1176-46b1-9dd7-368ce535484b','version':1,
  'outline':[[-122.648147,45.5401388],[-122.6481465,45.5400104],[-122.6481303,45.5400104],[-122.6481303,45.5399968],[-122.6480458,45.539997],[-122.6480458,45.540012],[-122.6480247,45.5400121],[-122.6479603,45.5400121],[-122.6479606,45.5400787],[-122.6479329,45.5400788],[-122.647933,45.5401225],[-122.647961,45.5401225],[-122.6479611,45.5401391],[-122.648147,45.5401388]]},
]
footprints.use(FOOTPRINTS, name='Spies--Robinson House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='97000583'; AZ=90; EAVE=6.8; TOTAL=8.2; FLOORS=2
b=B(REF,wall=(0.62, 0.42, 0.34),roof=(0.34, 0.3, 0.27),trim=(0.88, 0.84, 0.76),accent=(0.3, 0.32, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=2.8,w=1.4,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.7,2.0,3.0,4)
band(b,EAVE-0.5,EAVE-0.15,'trim',0.14)
chimneys(b,1,TOTAL)
# independent review fix: Prairie string-course band + wider porch per east photo
band(b,3.3,3.65,'trim',0.16)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer
finish(b,EAVE,TOTAL,evidence='2st Prairie brick, east front 3 bays ribbon casements, low hip broad eaves, 1st side wings/porch bays, string courses; photo east',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 7.9')
