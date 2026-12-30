#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 86001226 Zimmerman, Jacob, House, Gresham -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 2st Classic Revival/Eastlake farmhouse L-plan, 1st east kitchen wing, gable ends south(front)+west, expanded front porch turned posts/scroll brackets, slanted south bay, cedar-shingle gable, 1/1 sash, bargeboards; photos south front c1905+1985, east wing, west gable
# Footprint-rooted on Overture GERS 9437f5ef-02c5-4a56-9195-7102501649e1 (queue area 213 m2, height 11.4, floors None, score 78.0); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'9437f5ef-02c5-4a56-9195-7102501649e1','version':1,
  'outline':[[-122.4870309,45.5485905],[-122.4870181,45.5486735],[-122.4871188,45.5486812],[-122.4871239,45.5486488],[-122.4872399,45.5486577],[-122.4872593,45.5485319],[-122.4871255,45.5485217],[-122.4871139,45.5485968],[-122.4870309,45.5485905]]},
]
footprints.use(FOOTPRINTS, name='Zimmerman, Jacob, House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='86001226'; AZ=180; EAVE=6.8; TOTAL=9.8; FLOORS=2
b=B(REF,wall=(0.9, 0.88, 0.82),roof=(0.36, 0.32, 0.28),trim=(0.92, 0.89, 0.82),accent=(0.3, 0.3, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.5,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
porch_front(b,FRONT,0.96,2.7,3.3,6)  # full-width expanded Eastlake front porch
balconies_front(b,FRONT,2,EAVE,count=1)  # upper porch/balustrade over front porch in photo
bay_front(b,FRONT,2,EAVE,side=0.72,size=2.8)  # slanted south bay projection (1899)
pediment_front(b,FRONT,EAVE,TOTAL-0.1,width_frac=0.82,depth=0.7)  # decorated front gable/ bargeboard read
chimneys(b,2,TOTAL+0.9)  # chimney count/placement from photo/text, seated on roof
# render1 fix: render1 vs photo: front gable + Eastlake porch too small; widened/deepened porch, enlarged front gable, raised chimneys
porch_front(b,FRONT,0.96,2.7,6.2,6)  # independent review: upper Eastlake porch/balustrade tier
finish(b,EAVE,TOTAL,evidence='2st Classic Revival/Eastlake farmhouse L-plan, 1st east kitchen wing, gable ends south(front)+west, expanded front porch turned posts/scroll brackets, slanted south bay, cedar-shingle gable, 1/1 sash, bargeboards; photos south front c1905+1985, east wing, west gable',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=35,height_note='eave/total from nomination stories/form + photo, checked vs queue height 11.4')

# independent review (separate agent, did not sculpt tranche 16): Section 7/photo show a two-tier Eastlake porch with upper balustrade; render2 had only the ground porch. Added the upper porch tier across the south front.
