#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 78002291 Walker, John P., House, Ashland -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 2st clapboard frame squarish sandstone foundation, low hip roof central belvedere, formally placed corbelled brick chimneys either side, south tripartite facade central entry sidelights paired windows 4/4 elongated, boxed eaves frieze, full-length front porch coupled columns pedestals low hip roof; photos historic c1880s south, 1976 south, lithograph
# Footprint-rooted on Overture GERS 4d3fd84d-87c9-4fc2-9800-ad5332462f47 (queue area 189 m2, height 5.7931389808654785, floors None, score 77.5); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'4d3fd84d-87c9-4fc2-9800-ad5332462f47','version':3,
  'outline':[[-122.6895253,42.1957286],[-122.6893831,42.1957273],[-122.6893813,42.1958365],[-122.6893544,42.1958363],[-122.6893536,42.195884],[-122.689427,42.1958847],[-122.6894275,42.1958538],[-122.6895231,42.1958547],[-122.6895253,42.1957286]]},
]
footprints.use(FOOTPRINTS, name='Walker, John P., House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='78002291'; AZ=180; EAVE=6.6; TOTAL=8.6; FLOORS=2
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.42, 0.39, 0.36),trim=(0.95, 0.93, 0.89),accent=(0.3, 0.3, 0.3))
FRONT=front_edge(b,AZ)
cands=[]
for i,(a,c) in enumerate(b.edges()):
 L=math.hypot(c[0]-a[0],c[1]-a[1]); n,_=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
 d=min(abs(eaz-AZ),360-abs(eaz-AZ))
 if d<60 and L>2.5: cands.append((L,i))
if cands: FRONT=max(cands)[1]  # longest segmented-facade edge facing AZ
a,c=b.edges()[FRONT]; NORM,_=b.outward(a,c); _L=math.hypot(c[0]-a[0],c[1]-a[1]); EDGE_DIR=[(c[0]-a[0])/_L,(c[1]-a[1])/_L]; PERP=[-EDGE_DIR[1],EDGE_DIR[0]]
b.walls(EAVE)
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR,hip=True)  # hipped roof per nomination/photo
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.8,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
porch_front(b,FRONT,0.98,3.6,3.7,7)  # full-length front porch coupled columns
columns_front(b,FRONT,4,3.6,depth=2.6,width_frac=0.8,r=0.3)  # coupled porch columns on pedestals
band(b,6.25,6.6,'trim',0.16)  # boxed eave/frieze
b.box('wall',b.cx,b.cy,TOTAL-0.4,TOTAL+0.9,3.2,3.2)  # central belvedere
chimneys(b,2,TOTAL+1.0,mat='accent')  # chimney count from photo/text, seated on roof
# render1 fix: render1 vs historic photo: full-length porch/belvedere too faint, chimneys buried; deepened porch, raised chimneys
cone(b,b.cx,b.cy,2.3,TOTAL+0.85,TOTAL+1.9,'roof',n=8)  # independent review: belvedere cap
finish(b,EAVE,TOTAL,evidence='2st clapboard frame squarish sandstone foundation, low hip roof central belvedere, formally placed corbelled brick chimneys either side, south tripartite facade central entry sidelights paired windows 4/4 elongated, boxed eaves frieze, full-length front porch coupled columns pedestals low hip roof; photos historic c1880s south, 1976 south, lithograph',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=35,height_note='eave/total from nomination stories/form + photo, checked vs queue height 5.7931389808654785')

# independent review (separate agent, did not sculpt tranche 16): central belvedere was a plain pale box and the formally placed corbelled brick chimneys rendered in wall colour; capped the belvedere with a pyramidal roof and made the chimneys dark brick.
