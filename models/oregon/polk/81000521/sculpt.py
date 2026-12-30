#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 81000521 Wells, George A., Jr., House, Independence -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 2.5st Queen Anne farmhouse T-plan 29x58ft +1.5st rear wing, gold body white trim shiplap, cross-axial gables pedimented ends, polygonal north wing, Eastlake veranda east+north turned posts spindle cornice/jigsaw railing, 1/1 elongated sash, central brick stove chimney flared top, asbestos shingle roof; photos east front, north wing, veranda
# Footprint-rooted on Overture GERS 6a039e47-1c6b-473a-a1e0-d61a45e56251 (queue area 233 m2, height 4.449817180633545, floors None, score 77.6); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'6a039e47-1c6b-473a-a1e0-d61a45e56251','version':4,
  'outline':[[-123.1525076,44.779828],[-123.1526858,44.7798264],[-123.1526841,44.7797341],[-123.1525956,44.7797349],[-123.1525961,44.7797616],[-123.152352,44.7797638],[-123.1523534,44.7798362],[-123.1524139,44.7798356],[-123.1524142,44.7798498],[-123.152508,44.779849],[-123.1525076,44.779828]]},
]
footprints.use(FOOTPRINTS, name='Wells, George A., Jr., House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='81000521'; AZ=90; EAVE=6.8; TOTAL=10.0; FLOORS=2
b=B(REF,wall=(0.82, 0.68, 0.42),roof=(0.42, 0.4, 0.38),trim=(0.94, 0.92, 0.88),accent=(0.3, 0.3, 0.3))
FRONT=front_edge(b,AZ)
cands=[]
for i,(a,c) in enumerate(b.edges()):
 L=math.hypot(c[0]-a[0],c[1]-a[1]); n,_=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
 d=min(abs(eaz-AZ),360-abs(eaz-AZ))
 if d<60 and L>2.5: cands.append((L,i))
if cands: FRONT=max(cands)[1]  # longest segmented-facade edge facing AZ
a,c=b.edges()[FRONT]; NORM,_=b.outward(a,c); _L=math.hypot(c[0]-a[0],c[1]-a[1]); EDGE_DIR=[(c[0]-a[0])/_L,(c[1]-a[1])/_L]; PERP=[-EDGE_DIR[1],EDGE_DIR[0]]
b.walls(EAVE)
b.gable_roof(EAVE,TOTAL,axis=PERP)  # front-facing gable per nomination/photo
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.8,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
porch_front(b,FRONT,0.95,3.6,3.4,8)  # Eastlake veranda front run
pediment_front(b,FRONT,EAVE,TOTAL-0.2,width_frac=0.58,depth=0.8)  # pedimented front gable end
bay_front(b,FRONT,2,EAVE,side=0.24,size=3.4)  # polygonal wing bay read
chimneys(b,1,TOTAL+1.0)  # chimney count from photo/text, seated on roof
# render1 fix: render1 vs photo: Eastlake veranda too shallow; deepened veranda, raised central chimney
finish(b,EAVE,TOTAL,evidence='2.5st Queen Anne farmhouse T-plan 29x58ft +1.5st rear wing, gold body white trim shiplap, cross-axial gables pedimented ends, polygonal north wing, Eastlake veranda east+north turned posts spindle cornice/jigsaw railing, 1/1 elongated sash, central brick stove chimney flared top, asbestos shingle roof; photos east front, north wing, veranda',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=True,held_reason='HELD footprint 233m2/26.4x12.8m (87x42ft) vs 29x58ft (156m2) ground plan in Section 7; polygon merges detached well-house/adjacent mass, needs rematch/split',mismatch='footprint-oversize-merged',materials=None,az=125,height_note='eave/total from nomination stories/form + photo, checked vs queue height 4.449817180633545')

# independent review (separate agent, did not sculpt tranche 16): DEMOTED to held: Section 7 ground plan is 29x58ft (156m2) T-plan plus veranda/rear wing, but the footprint is 233m2 spanning 26.4x12.8m (87x42ft), merging the detached well-house/adjacent mass; render2 is an elongated two-storey bar. Needs rematch/split.
