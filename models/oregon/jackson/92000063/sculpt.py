#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 92000063 Pedigrift, S. and Sarah J., House, Ashland -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 1.5st Queen Anne/Eastlake double-bay front, east paired gabled bay windows, truncated hip 5 dormers, porch spindlework, 32x40ft; photo east.
# Footprint-rooted on Overture GERS c1afa764-37b2-4b2b-a5c0-98cec0005557 (queue area 166 m2, height 6.307669639587402, floors None, score 78.2).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'c1afa764-37b2-4b2b-a5c0-98cec0005557','version':3,
  'outline':[[-122.7232097,42.2036928],[-122.7232112,42.2037961],[-122.7233865,42.2037947],[-122.723385,42.2036914],[-122.7232097,42.2036928]]},
]
footprints.use(FOOTPRINTS, name='Pedigrift, S. and Sarah J., House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='92000063'; AZ=90; EAVE=5.0; TOTAL=8.2; FLOORS=1
b=B(REF,wall=(0.88, 0.84, 0.76),roof=(0.38, 0.34, 0.3),trim=(0.93, 0.9, 0.84),accent=(0.45, 0.36, 0.28))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.0,w=1.05,arch=False,storefront=False,win_h=1.6)
bay_front(b,FRONT,1,EAVE,0.28,3.3)
bay_front(b,FRONT,1,EAVE,0.72,3.3)
porch_front(b,FRONT,0.7,2.3,3.1,5)
dormers_front(b,FRONT,3,EAVE,TOTAL)
chimneys(b,2,TOTAL)
# independent review fix: paired gabled bays enlarged + porch widened per east photo
pediment_front(b,FRONT,EAVE,TOTAL-0.5,0.5,0.7)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer
finish(b,EAVE,TOTAL,evidence='1.5st Queen Anne/Eastlake double-bay front, east paired gabled bay windows, truncated hip 5 dormers, porch spindlework, 32x40ft; photo east',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 6.307669639587402')
