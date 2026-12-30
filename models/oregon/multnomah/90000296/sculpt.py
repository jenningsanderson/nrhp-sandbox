#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 90000296 Chown, Francis R., House, Portland -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: High Victorian Italianate weatherboard, north Main 2st polygonal bay pilaster surrounds, bracketed cornice, square hip porch fluted posts; photo north.
# Footprint-rooted on Overture GERS 7bf430a7-ab8e-48f4-b38f-8609f58f186f (queue area 216 m2, height 9.1, floors 3, score 78.2).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'7bf430a7-ab8e-48f4-b38f-8609f58f186f','version':1,
  'outline':[[-122.6946697,45.5199528],[-122.6946547,45.5199796],[-122.6947221,45.5199981],[-122.6947373,45.519971],[-122.6947441,45.5199729],[-122.6947791,45.5199104],[-122.6947718,45.5199084],[-122.6947897,45.5198763],[-122.6947664,45.5198699],[-122.694799,45.5198116],[-122.6946927,45.5197824],[-122.6946563,45.5198475],[-122.6946403,45.5198431],[-122.6946166,45.5198853],[-122.6946347,45.5198903],[-122.6946099,45.5199346],[-122.6946194,45.5199373],[-122.6946277,45.5199499],[-122.694651,45.5199568],[-122.6946697,45.5199528]]},
]
footprints.use(FOOTPRINTS, name='Chown, Francis R., House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='90000296'; AZ=0; EAVE=7.4; TOTAL=9.6; FLOORS=2
b=B(REF,wall=(0.82, 0.78, 0.7),roof=(0.38, 0.35, 0.32),trim=(0.92, 0.89, 0.82),accent=(0.4, 0.35, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.0,w=1.05,arch=False,storefront=False,win_h=1.65)
bay_front(b,FRONT,2,EAVE,0.35,3.7)
porch_front(b,FRONT,0.78,2.4,3.4,5)
band(b,EAVE-0.55,EAVE-0.1,'trim',0.16)
chimneys(b,1,TOTAL)
# independent review fix: 2st polygonal bay enlarged + square hip porch widened per north photo
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer
finish(b,EAVE,TOTAL,evidence='High Victorian Italianate weatherboard, north Main 2st polygonal bay pilaster surrounds, bracketed cornice, square hip porch fluted posts; photo north',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 9.1')
