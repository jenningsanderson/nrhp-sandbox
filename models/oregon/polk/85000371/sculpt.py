#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 85000371 Davidson, Dr. John E. and Mary D., House, Independence -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 1.5st Gothic Revival T-plan front 16x40ft parallel street sharp 45deg roof central gable 3 bays + west 1st bay, Eastlake front porch c1890 turned posts brackets wrapping NE, rear wing flanking porches south band additions, stove chimneys; photos north front, porch detail, NE corner, east, rear
# Footprint-rooted on Overture GERS ab928223-e816-4e30-b24b-285c6a102c2c (queue area 178 m2, height 4.810701847076416, floors None, score 77.5); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'ab928223-e816-4e30-b24b-285c6a102c2c','version':2,
  'outline':[[-123.1963063,44.8509472],[-123.1963096,44.8507866],[-123.1961836,44.8507853],[-123.1961802,44.8509458],[-123.1963063,44.8509472]]},
]
footprints.use(FOOTPRINTS, name='Davidson, Dr. John E. and Mary D., House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='85000371'; AZ=0; EAVE=4.4; TOTAL=8.2; FLOORS=1
b=B(REF,wall=(0.9, 0.87, 0.8),roof=(0.42, 0.39, 0.36),trim=(0.94, 0.92, 0.88),accent=(0.3, 0.3, 0.3))
FRONT=front_edge(b,AZ)
cands=[]
for i,(a,c) in enumerate(b.edges()):
 L=math.hypot(c[0]-a[0],c[1]-a[1]); n,_=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
 d=min(abs(eaz-AZ),360-abs(eaz-AZ))
 if d<60 and L>2.5: cands.append((L,i))
if cands: FRONT=max(cands)[1]  # longest segmented-facade edge facing AZ
a,c=b.edges()[FRONT]; NORM,_=b.outward(a,c); _L=math.hypot(c[0]-a[0],c[1]-a[1]); EDGE_DIR=[(c[0]-a[0])/_L,(c[1]-a[1])/_L]; PERP=[-EDGE_DIR[1],EDGE_DIR[0]]
b.walls(EAVE)
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR)  # side gable, ridge parallel to principal facade
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.6,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
pediment_front(b,FRONT,EAVE,TOTAL-0.2,width_frac=0.36,depth=1.15)  # central front gable
porch_front(b,FRONT,0.98,3.3,3.3,7)  # Eastlake wraparound front porch
chimneys(b,2,TOTAL+0.9)  # chimney count from photo/text, seated on roof
# render1 fix: render1 vs photo: Eastlake porch too shallow; deepened porch, raised chimneys
finish(b,EAVE,TOTAL,evidence='1.5st Gothic Revival T-plan front 16x40ft parallel street sharp 45deg roof central gable 3 bays + west 1st bay, Eastlake front porch c1890 turned posts brackets wrapping NE, rear wing flanking porches south band additions, stove chimneys; photos north front, porch detail, NE corner, east, rear',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=215,height_note='eave/total from nomination stories/form + photo, checked vs queue height 4.810701847076416')

# independent review (separate agent, did not sculpt tranche 16): central front gable punctuating the long front under-read; narrowed/deepened it to the photo proportion over the Eastlake wraparound porch.
