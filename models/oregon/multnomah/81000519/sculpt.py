#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 81000519 Smith, Mary J. G., House, Portland -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 2.5st Colonial Revival 35x68ft north front, bellcast hip, central 2st bow window, full veranda bowed Ionic portico, Palladian dormer; photo north.
# Footprint-rooted on Overture GERS cfa970b0-8249-40cb-96b1-5b19cfcf6755 (queue area 243 m2, height 4.919699668884277, floors 2, score 78.7).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'cfa970b0-8249-40cb-96b1-5b19cfcf6755','version':2,
  'outline':[[-122.6977103,45.5280387],[-122.6977123,45.5280825],[-122.6976668,45.5280835],[-122.6976729,45.5282189],[-122.6977315,45.5282176],[-122.6977375,45.5282221],[-122.6977454,45.5282256],[-122.6977528,45.5282275],[-122.6977607,45.5282277],[-122.6977696,45.5282264],[-122.6977763,45.5282237],[-122.6977808,45.5282201],[-122.6977845,45.5282166],[-122.6978425,45.5282154],[-122.6978365,45.5280829],[-122.6978186,45.5280833],[-122.6978165,45.5280364],[-122.6977103,45.5280387]]},
]
footprints.use(FOOTPRINTS, name='Smith, Mary J. G., House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='81000519'; AZ=0; EAVE=7.2; TOTAL=10.0; FLOORS=2
b=B(REF,wall=(0.82, 0.78, 0.7),roof=(0.38, 0.35, 0.32),trim=(0.93, 0.9, 0.85),accent=(0.35, 0.33, 0.3))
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
porch_front(b,FRONT,1.5,2.7,3.5,8)
bay_front(b,FRONT,2,EAVE,0.5,3.9)
dormers_front(b,FRONT,1,EAVE,TOTAL)
chimneys(b,1,TOTAL)
# independent review fix: bowed veranda deepened + 2st bow window enlarged per north photo
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer; porch_front(b,FRONT,0.95 -> porch_front(b,FRONT,1.5
finish(b,EAVE,TOTAL,evidence='2.5st Colonial Revival 35x68ft north front, bellcast hip, central 2st bow window, full veranda bowed Ionic portico, Palladian dormer; photo north',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 4.919699668884277')
