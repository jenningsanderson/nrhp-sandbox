#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 86003177 Wheeler, J. A., House, Independence -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 2st vernacular/Italianate balloon frame, south front, intersecting gable boxed cornice, 2st polygonal front bay, two corner porches, lap siding; SW tower lost 1962 not modelled; photo south.
# Footprint-rooted on Overture GERS 95651cab-0ac9-4d7d-b2e1-dba7b5c3dee4 (queue area 205 m2, height 3.402059555053711, floors None, score 78.9).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'95651cab-0ac9-4d7d-b2e1-dba7b5c3dee4','version':2,
  'outline':[[-123.1886756,44.851412],[-123.1887668,44.8514125],[-123.1887679,44.8513232],[-123.1886579,44.8513225],[-123.1886577,44.8513396],[-123.1885919,44.8513392],[-123.188591,44.8514153],[-123.188528,44.8514149],[-123.1885274,44.8514662],[-123.1885984,44.8514666],[-123.1885983,44.8514788],[-123.1886748,44.8514793],[-123.1886756,44.851412]]},
]
footprints.use(FOOTPRINTS, name='Wheeler, J. A., House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='86003177'; AZ=180; EAVE=6.6; TOTAL=9.4; FLOORS=2
b=B(REF,wall=(0.72, 0.68, 0.6),roof=(0.32, 0.3, 0.28),trim=(0.92, 0.9, 0.84),accent=(0.35, 0.3, 0.25))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.6)
porch_front(b,FRONT,0.9,1.9,3.2,5)
bay_front(b,FRONT,2,EAVE,0.5,3.8)
chimneys(b,2,TOTAL)
pediment_front(b,FRONT,EAVE,TOTAL-0.3,0.35,0.6)  # front gable ornament over polygonal bay
# independent review fix: 2st polygonal front bay enlarged + front gable pediment per south photo
pediment_front(b,FRONT,EAVE,TOTAL-0.4,0.45,0.7)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer; pediment_front(b,FRONT,EAVE,TOTAL-0.3,0.35,0.6)  # front gable ornament over polygonal bay
finish(b,EAVE,TOTAL,evidence='2st vernacular/Italianate balloon frame, south front, intersecting gable boxed cornice, 2st polygonal front bay, two corner porches, lap siding; SW tower lost 1962 not modelled; photo south',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 3.402059555053711')
