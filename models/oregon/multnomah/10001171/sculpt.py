#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 10001171 Jacobberger, Joseph, Country House, Portland -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 3st English Arts&Crafts L-plan wood shingle, south main facade 3 intersecting gables, stone foundation/pillars, cantilevered gable casements; EMBEDDED nomination photos in Text PDF viewed (Photos PDF not digitized).
# Footprint-rooted on Overture GERS 1f0ff02f-68a0-4917-a03e-ec5ca70c16d9 (queue area 167 m2, height 8.8, floors 3, score 78.5).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'1f0ff02f-68a0-4917-a03e-ec5ca70c16d9','version':1,
  'outline':[[-122.7344812,45.4988794],[-122.734475,45.4988982],[-122.7344917,45.4988998],[-122.7344758,45.4989539],[-122.734557,45.4989661],[-122.7345816,45.4988843],[-122.7345957,45.498887],[-122.7346079,45.4988437],[-122.7343712,45.4988081],[-122.7343552,45.4988603],[-122.7344812,45.4988794]]},
]
footprints.use(FOOTPRINTS, name='Jacobberger, Joseph, Country House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='10001171'; AZ=180; EAVE=8.0; TOTAL=11.0; FLOORS=3
b=B(REF,wall=(0.74, 0.72, 0.66),roof=(0.42, 0.42, 0.4),trim=(0.6, 0.55, 0.48),accent=(0.35, 0.32, 0.28))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.0,w=1.2,arch=False,storefront=False,win_h=1.6)
band(b,0,1.6,'stone',0.14)
bay_front(b,FRONT,2,EAVE,0.5,3.4)
dormers_front(b,FRONT,3,EAVE,TOTAL)
chimneys(b,2,TOTAL)
# independent review fix: south intersecting-gable pediment added per embedded nomination photos/Sec7
pediment_front(b,FRONT,EAVE,TOTAL-0.3,0.6,0.9)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer
finish(b,EAVE,TOTAL,evidence='3st English Arts&Crafts L-plan wood shingle, south main facade 3 intersecting gables, stone foundation/pillars, cantilevered gable casements; EMBEDDED nomination photos in Text PDF viewed (Photos PDF not digitized)',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch='embedded-photos',materials=[{'kind': 'nominationTextWithEmbeddedPhotos', 'label': 'Nomination photos EMBEDDED in Text PDF pp.36-44 viewed; separate Photos PDF not digitized', 'cache': 'conflation/oregon/cache/10001171-Text.pdf'}],az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 8.8')
