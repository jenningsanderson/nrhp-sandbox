#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91000806 Lamport, Frederick S., House, Salem -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 2st English Cottage asymmetrical multi-gable wood shingle, half-timber/bay, hip dormers, 3 chimneys, integrated garage west; photo gateway/front.
# Footprint-rooted on Overture GERS 8d85147f-b28b-42e1-bb57-eb55180228fb (queue area 377 m2, height 6.943459987640381, floors None, score 78.0).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'8d85147f-b28b-42e1-bb57-eb55180228fb','version':2,
  'outline':[[-123.040881,44.916934],[-123.040864,44.916863],[-123.040691,44.916884],[-123.040685,44.916861],[-123.040619,44.916869],[-123.04063,44.916917],[-123.04038,44.916947],[-123.040399,44.917025],[-123.040591,44.917001],[-123.040595,44.91702],[-123.040671,44.917011],[-123.040666,44.91699],[-123.040731,44.916982],[-123.040724,44.916953],[-123.040881,44.916934]]},
]
footprints.use(FOOTPRINTS, name='Lamport, Frederick S., House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='91000806'; AZ=180; EAVE=6.6; TOTAL=10.6; FLOORS=2
b=B(REF,wall=(0.8, 0.74, 0.64),roof=(0.4, 0.36, 0.32),trim=(0.55, 0.44, 0.34),accent=(0.35, 0.3, 0.25))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.1,w=1.1,arch=False,storefront=False,win_h=1.55)
bay_front(b,FRONT,2,EAVE,0.6,3.0)
dormers_front(b,FRONT,4,EAVE,TOTAL)
porch_front(b,FRONT,0.4,1.9,3.2,3)
chimneys(b,3,TOTAL)
# independent review fix: multi-gable pediment + extra hip dormer per Sec7 (elongated telescoping wings)
pediment_front(b,FRONT,EAVE,TOTAL-0.4,0.5,0.8)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer; TOTAL=10.0 -> TOTAL=10.6
finish(b,EAVE,TOTAL,evidence='2st English Cottage asymmetrical multi-gable wood shingle, half-timber/bay, hip dormers, 3 chimneys, integrated garage west; photo gateway/front',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 6.943459987640381')
