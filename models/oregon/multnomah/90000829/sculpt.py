#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 90000829 Nichols, Dr. Herbert S., House, Portland -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 2.5st Colonial Revival L-plan weatherboard, north facade central Tuscan portico, Palladian window, 3 dormers centre arched, boxed eaves returns, shutters; photo north.
# Footprint-rooted on Overture GERS 34d3113f-cc00-40c8-a431-d2887cf8b4bd (queue area 275 m2, height 6.5, floors 2, score 78.7).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'34d3113f-cc00-40c8-a431-d2887cf8b4bd','version':1,
  'outline':[[-122.6973413,45.5134831],[-122.6974246,45.5135034],[-122.6974585,45.5134589],[-122.6974888,45.5133784],[-122.6974458,45.513362],[-122.6973876,45.5133553],[-122.6973686,45.5133807],[-122.6972717,45.5133544],[-122.6972655,45.5133655],[-122.6972271,45.5133521],[-122.6971791,45.5134376],[-122.6972873,45.51347],[-122.6972769,45.5134874],[-122.6973243,45.5135038],[-122.6973413,45.5134831]]},
]
footprints.use(FOOTPRINTS, name='Nichols, Dr. Herbert S., House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='90000829'; AZ=0; EAVE=7.0; TOTAL=10.0; FLOORS=2
b=B(REF,wall=(0.9, 0.88, 0.82),roof=(0.36, 0.34, 0.32),trim=(0.94, 0.92, 0.88),accent=(0.22, 0.26, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.05,arch=False,storefront=False,win_h=1.6)
columns_front(b,FRONT,6,5.4,2.2,0.5)
pediment_front(b,FRONT,5.6,6.8,0.52,2.2)
dormers_front(b,FRONT,3,EAVE,TOTAL)
chimneys(b,2,TOTAL)
# independent review fix: central Tuscan portico enlarged (columns/pediment) per Sec7 north facade
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer
finish(b,EAVE,TOTAL,evidence='2.5st Colonial Revival L-plan weatherboard, north facade central Tuscan portico, Palladian window, 3 dormers centre arched, boxed eaves returns, shutters; photo north',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 6.5')
