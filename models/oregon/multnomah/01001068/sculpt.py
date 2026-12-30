#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 01001068 Costello, James C. and Mary A., House, Portland -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 2.5st Arts&Crafts rough stone+stucco cross gables multiple dormers, gable ends E/W, south gables over bay/tripartite; photo front.
# Footprint-rooted on Overture GERS 46074345-551d-4911-b1f9-d6b23abe6b2d (queue area 248 m2, height 11.5, floors 3, score 78.5).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'46074345-551d-4911-b1f9-d6b23abe6b2d','version':1,
  'outline':[[-122.6447605,45.5377134],[-122.64477,45.5377133],[-122.644769,45.5376011],[-122.6447,45.5376014],[-122.6446998,45.5375864],[-122.6446517,45.5375866],[-122.6446519,45.5376093],[-122.6445854,45.5376096],[-122.6445868,45.5377718],[-122.6446845,45.5377714],[-122.6446842,45.5377423],[-122.6447607,45.5377419],[-122.6447605,45.5377134]]},
]
footprints.use(FOOTPRINTS, name='Costello, James C. and Mary A., House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='01001068'; AZ=180; EAVE=7.4; TOTAL=11.0; FLOORS=2
b=B(REF,wall=(0.72, 0.66, 0.58),roof=(0.36, 0.33, 0.3),trim=(0.88, 0.84, 0.76),accent=(0.4, 0.36, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.0,w=1.1,arch=False,storefront=False,win_h=1.6)
porch_front(b,FRONT,0.45,1.9,3.2,3)
bay_front(b,FRONT,2,EAVE,0.3,2.8)
dormers_front(b,FRONT,3,EAVE,TOTAL)
chimneys(b,2,TOTAL)
# independent review fix: rough-stone base band + cross-gable pediment per Sec7/photo
band(b,0,1.3,'stone',0.16)
pediment_front(b,FRONT,EAVE,TOTAL-0.4,0.5,0.8)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer; FLOORS=3 -> FLOORS=2
finish(b,EAVE,TOTAL,evidence='2.5st Arts&Crafts rough stone+stucco cross gables multiple dormers, gable ends E/W, south gables over bay/tripartite; photo front',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 11.5')
