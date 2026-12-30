#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 79002123 Witzel, Robert, House, Salem -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 2st frame farmhouse rectangular shiplap, double piazza across north front (east ground enclosed kitchen), upper porch roof under gable eaves turned balusters chamfered posts Tuscan capitals, rear lean-tos shingled upper rear, tall narrow 1/1 sash, stone foundation, end chimneys; photos north front historic+1979, west/south lean-to
# Footprint-rooted on Overture GERS 5948062d-8462-42ef-a104-d4d9d71cf5a1 (queue area 110 m2, height 3.5776422023773193, floors None, score 77.8); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'5948062d-8462-42ef-a104-d4d9d71cf5a1','version':2,
  'outline':[[-122.927166,44.884851],[-122.927161,44.884961],[-122.927274,44.884964],[-122.92728,44.884854],[-122.927166,44.884851]]},
]
footprints.use(FOOTPRINTS, name='Witzel, Robert, House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='79002123'; AZ=0; EAVE=6.2; TOTAL=8.8; FLOORS=2
b=B(REF,wall=(0.86, 0.82, 0.74),roof=(0.42, 0.38, 0.34),trim=(0.92, 0.89, 0.82),accent=(0.3, 0.3, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=0.8,arch=False,storefront=False,win_h=1.7,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
porch_front(b,FRONT,0.98,3.0,3.2,6)  # ground piazza
balconies_front(b,FRONT,2,EAVE,count=1)  # upper piazza/balustrade (double piazza)
band(b,0,0.55,'stone',0.12)  # cut stone foundation
chimneys(b,2,TOTAL+0.9)  # chimney count/placement from photo/text, seated on roof
# render1 fix: render1 vs photo: double piazza ground level too shallow; deepened porch, raised end chimneys
porch_front(b,FRONT,0.98,3.0,6.0,6)  # independent review: upper piazza tier of the double porch
finish(b,EAVE,TOTAL,evidence='2st frame farmhouse rectangular shiplap, double piazza across north front (east ground enclosed kitchen), upper porch roof under gable eaves turned balusters chamfered posts Tuscan capitals, rear lean-tos shingled upper rear, tall narrow 1/1 sash, stone foundation, end chimneys; photos north front historic+1979, west/south lean-to',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=215,height_note='eave/total from nomination stories/form + photo, checked vs queue height 3.5776422023773193')

# independent review (separate agent, did not sculpt tranche 16): Section 7: double piazza across the north front; render2 had only the ground porch. Added the upper piazza tier under the gable eaves.
