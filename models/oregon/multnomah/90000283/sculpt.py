#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 90000283 Kingsley, Edward D., House, Portland -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 2st+attic Colonial Revival main 30x50ft +20x22 kitchen wing, symmetrical Montgomery facade, Doric portico, boxed eaves low roof, shutters; photo front.
# Footprint-rooted on Overture GERS ee60d8bf-a57f-4752-9ca0-188e8f14e3e6 (queue area 227 m2, height 7.7, floors 2, score 78.5).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'ee60d8bf-a57f-4752-9ca0-188e8f14e3e6','version':1,
  'outline':[[-122.6996984,45.5118714],[-122.699593,45.5120607],[-122.6996932,45.5120861],[-122.6997203,45.5120337],[-122.6997595,45.5120425],[-122.6998224,45.5119087],[-122.6996984,45.5118714]]},
]
footprints.use(FOOTPRINTS, name='Kingsley, Edward D., House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='90000283'; AZ=30; EAVE=7.0; TOTAL=9.6; FLOORS=2
b=B(REF,wall=(0.9, 0.88, 0.82),roof=(0.38, 0.36, 0.34),trim=(0.94, 0.92, 0.88),accent=(0.2, 0.24, 0.28))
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
columns_front(b,FRONT,4,4.8,2.0,0.45)
pediment_front(b,FRONT,5.0,6.0,0.48,2.0)
dormers_front(b,FRONT,2,EAVE,TOTAL)
chimneys(b,2,TOTAL)
# independent review fix: Doric portico enlarged (4 columns, wider pediment) per facade photo
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer
finish(b,EAVE,TOTAL,evidence='2st+attic Colonial Revival main 30x50ft +20x22 kitchen wing, symmetrical Montgomery facade, Doric portico, boxed eaves low roof, shutters; photo front',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 7.7')
