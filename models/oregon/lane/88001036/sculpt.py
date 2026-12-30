#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 88001036 Hall, Howard A., House, Eugene -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 1.5st English Cottage stucco/clinker brick, south front, steep jerkin-head cross gables, half-timber, casement banks, hip dormer, entrance porch; photo south.
# Footprint-rooted on Overture GERS 9de2e7df-6970-4521-acc1-0c7bb3c96ede (queue area 118 m2, height 7.372561454772949, floors None, score 78.5).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'9de2e7df-6970-4521-acc1-0c7bb3c96ede','version':2,
  'outline':[[-123.0626256,44.046549],[-123.0627071,44.0465825],[-123.0627464,44.0465333],[-123.0627331,44.0465278],[-123.0627766,44.0464734],[-123.0626604,44.0464255],[-123.0626232,44.0464723],[-123.0626711,44.046492],[-123.0626256,44.046549]]},
]
footprints.use(FOOTPRINTS, name='Hall, Howard A., House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='88001036'; AZ=180; EAVE=4.8; TOTAL=8.4; FLOORS=2
b=B(REF,wall=(0.86, 0.82, 0.74),roof=(0.38, 0.34, 0.3),trim=(0.5, 0.38, 0.3),accent=(0.32, 0.28, 0.24))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.0,w=1.05,arch=False,storefront=False,win_h=1.45)
porch_front(b,FRONT,0.45,1.7,2.9,3)
dormers_front(b,FRONT,1,EAVE,TOTAL)
chimneys(b,2,TOTAL)
# independent review fix: jerkin-head cross-gable pediment + half-timber trim band per south photo
pediment_front(b,FRONT,EAVE,TOTAL-0.3,0.55,0.8)
band(b,3.0,3.35,'trim',0.12)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer
finish(b,EAVE,TOTAL,evidence='1.5st English Cottage stucco/clinker brick, south front, steep jerkin-head cross gables, half-timber, casement banks, hip dormer, entrance porch; photo south',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 7.372561454772949')
