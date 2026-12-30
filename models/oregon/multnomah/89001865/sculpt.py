#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 89001865 Miller, Henry B., House, Portland -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 2.5st Tudor Revival/Arts&Crafts irregular plan (footprint rectangle caveat), white-painted brick 1st floor, half-timbered upper + projecting east gable over 2st bowed bay, multiple composition gables, east portico/terrace, double-gable north dormer, 2 chimneys; photos east front, north, south, west
# Footprint-rooted on Overture GERS 25de9797-c86c-4558-9579-324dc1b983f4 (queue area 230 m2, height 11.6, floors 3, score 77.9); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'25de9797-c86c-4558-9579-324dc1b983f4','version':1,
  'outline':[[-122.6447757,45.5403671],[-122.6447746,45.5402384],[-122.6445683,45.5402392],[-122.6445695,45.540368],[-122.6447757,45.5403671]]},
]
footprints.use(FOOTPRINTS, name='Miller, Henry B., House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='89001865'; AZ=90; EAVE=6.6; TOTAL=10.4; FLOORS=2
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.32, 0.3, 0.28),trim=(0.35, 0.28, 0.22),accent=(0.3, 0.24, 0.19))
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
band(b,6.15,6.55,'accent',0.08)  # half-timbered upper-storey read over white brick ground floor
pediment_front(b,FRONT,EAVE,TOTAL-0.2,width_frac=0.55,depth=0.9)  # projecting half-timbered front gable
bay_front(b,FRONT,2,EAVE,side=0.5,size=4.8)  # two-storey bowed bay under front gable
porch_front(b,FRONT,0.36,1.9,3.2,3)  # covered entrance portico (SE in text)
dormers_front(b,FRONT,2,EAVE,TOTAL)  # intersecting/double gable dormers
chimneys(b,2,TOTAL+1.0)  # chimney count/placement from photo/text, seated on roof
# render1 fix: render1 vs photo: bowed bay/chimneys under-read; enlarged bay, raised chimneys
finish(b,EAVE,TOTAL,evidence='2.5st Tudor Revival/Arts&Crafts irregular plan (footprint rectangle caveat), white-painted brick 1st floor, half-timbered upper + projecting east gable over 2st bowed bay, multiple composition gables, east portico/terrace, double-gable north dormer, 2 chimneys; photos east front, north, south, west',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=125,height_note='eave/total from nomination stories/form + photo, checked vs queue height 11.6')

# independent review (separate agent, did not sculpt tranche 16): half-timbered upper storey rendered as a solid dark-brown band over the whole second floor; reduced it to a gable-level timber band and enlarged the two-storey bowed bay under the projecting gable.
