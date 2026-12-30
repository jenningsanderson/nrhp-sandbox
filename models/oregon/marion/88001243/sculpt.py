#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 88001243 Marion County Housing Committee Demonstration House, Salem -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 1.5st Cape Cod Colonial weatherboard, central block N-S gables + front wing east gable (cross-gable read), facade bay 3 centre +2 side 8-light windows, 6/6 sash louvered shutters, recessed formal wing entrance Tuscan architrave, asphalt shingle roof, interior chimney at gable junction, rear studio additions; photos historic completed north front + earlier cottage
# Footprint-rooted on Overture GERS 16fcb5b9-3ffb-4944-848a-cb32a88f3808 (queue area 91 m2, height 5.028465270996094, floors None, score 77.9); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'16fcb5b9-3ffb-4944-848a-cb32a88f3808','version':2,
  'outline':[[-123.0447456,44.9281039],[-123.0449042,44.9281084],[-123.044908,44.9280427],[-123.0447494,44.9280382],[-123.0447456,44.9281039]]},
]
footprints.use(FOOTPRINTS, name='Marion County Housing Committee Demonstration House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='88001243'; AZ=0; EAVE=3.4; TOTAL=6.2; FLOORS=1
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.36, 0.34, 0.32),trim=(0.94, 0.92, 0.88),accent=(0.3, 0.3, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=0.9,arch=False,storefront=False,win_h=1.5,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
pediment_front(b,FRONT,EAVE,TOTAL-0.1,width_frac=0.72,depth=0.9)  # front cross-gable over facade bay
bay_front(b,FRONT,1,EAVE,side=0.5,size=3.2)  # facade window bay
columns_front(b,FRONT,2,2.9,depth=0.6,width_frac=0.2,r=0.2)  # recessed formal entrance architrave cue
chimneys(b,1,TOTAL+0.9)  # chimney count/placement from photo/text, seated on roof
# render1 fix: render1 vs photo: cross-gable + facade bay under-read; enlarged pediment gable + bay, raised chimney
finish(b,EAVE,TOTAL,evidence='1.5st Cape Cod Colonial weatherboard, central block N-S gables + front wing east gable (cross-gable read), facade bay 3 centre +2 side 8-light windows, 6/6 sash louvered shutters, recessed formal wing entrance Tuscan architrave, asphalt shingle roof, interior chimney at gable junction, rear studio additions; photos historic completed north front + earlier cottage',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=215,height_note='eave/total from nomination stories/form + photo, checked vs queue height 5.028465270996094')

# independent review (separate agent, did not sculpt tranche 16): facade window bay was an oversize dark block swallowing the recessed formal entrance; narrowed the bay and pulled the entrance architrave columns in to the facade.
