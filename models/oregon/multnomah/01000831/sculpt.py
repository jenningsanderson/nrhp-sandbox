#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 01000831 Nelson, Otto W. and Ida L., House, Portland -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 1.5st Queen Anne 50x28ft hip volume cross gables dominant east front gable, partial wrap shed porch, cutaway bays, weatherboard+imbricated shingle; photo east.
# Footprint-rooted on Overture GERS d727fbda-5b65-4b43-b003-6a1842ac868d (queue area 133 m2, height 9.8, floors 2, score 78.0).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'d727fbda-5b65-4b43-b003-6a1842ac868d','version':1,
  'outline':[[-122.6507624,45.5212848],[-122.6507641,45.5213616],[-122.6509644,45.5213631],[-122.6509628,45.5212863],[-122.6507624,45.5212848]]},
]
footprints.use(FOOTPRINTS, name='Nelson, Otto W. and Ida L., House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='01000831'; AZ=90; EAVE=5.2; TOTAL=8.8; FLOORS=1
b=B(REF,wall=(0.86, 0.8, 0.7),roof=(0.38, 0.34, 0.3),trim=(0.93, 0.9, 0.84),accent=(0.45, 0.36, 0.28))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.0,w=1.05,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,0.98,2.5,3.1,6)
bay_front(b,FRONT,1,EAVE,0.72,2.7)
chimneys(b,1,TOTAL)
# independent review fix: dominant east front-gable pediment + wrap porch deepened per photo
pediment_front(b,FRONT,EAVE,TOTAL-0.3,0.68,0.9)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer
finish(b,EAVE,TOTAL,evidence='1.5st Queen Anne 50x28ft hip volume cross gables dominant east front gable, partial wrap shed porch, cutaway bays, weatherboard+imbricated shingle; photo east',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 9.8')
