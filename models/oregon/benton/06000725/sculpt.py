#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 06000725 Poultry Building and Incubator House, Corvallis -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 2st+daylight basement square wood Poultry Building, elevated entry porch, aligned tall windows transoms, entablature belt, low hip; Incubator House separate not in footprint; historic photos.
# Footprint-rooted on Overture GERS ee743d54-9307-442a-a089-d68c6e41a02c (queue area 136 m2, height None, floors None, score 78.5).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'ee743d54-9307-442a-a089-d68c6e41a02c','version':1,
  'outline':[[-123.2681849,44.5616762],[-123.2683365,44.5617154],[-123.2683824,44.5616255],[-123.2682308,44.5615862],[-123.2681849,44.5616762]]},
]
footprints.use(FOOTPRINTS, name='Poultry Building and Incubator House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='06000725'; AZ=180; EAVE=7.6; TOTAL=9.2; FLOORS=2
b=B(REF,wall=(0.76, 0.7, 0.6),roof=(0.38, 0.35, 0.32),trim=(0.9, 0.86, 0.78),accent=(0.38, 0.34, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.7)
porch_front(b,FRONT,0.5,2.5,3.8,4)
band(b,3.6,3.95,'trim',0.14)
chimneys(b,1,TOTAL)
# independent review fix: elevated entry porch deepened/raised + entablature band per historic photos
band(b,EAVE-0.65,EAVE-0.15,'trim',0.18)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer; spacing=2.7,w=1.3 -> spacing=3.2,w=1.0
finish(b,EAVE,TOTAL,evidence='2st+daylight basement square wood Poultry Building, elevated entry porch, aligned tall windows transoms, entablature belt, low hip; Incubator House separate not in footprint; historic photos',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height None')
