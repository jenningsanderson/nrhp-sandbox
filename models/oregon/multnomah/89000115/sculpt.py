#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 89000115 Olympic Cereal Mill, Portland -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: Reinforced-concrete cereal mill whole block, southern 2/3 two stories, northern side rises 7 floors, flat roof full parapet, grouped 4/4+6/6 sash, recessed bays/pilasters floors3-7, tower 118ft, SE entry; photos east/west + south/east elevations showing stepped massing
# Footprint-rooted on Overture GERS fcfcc145-47e6-4bc3-9327-f53d7f4c84df (queue area 3660 m2, height 6.9, floors None, score 77.9); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'fcfcc145-47e6-4bc3-9327-f53d7f4c84df','version':1,
  'outline':[[-122.6639052,45.5192962],[-122.6646818,45.519298],[-122.664683,45.5190415],[-122.6646844,45.5187549],[-122.6639078,45.5187531],[-122.6639052,45.5192962]]},
]
footprints.use(FOOTPRINTS, name='Olympic Cereal Mill')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='89000115'; AZ=180; EAVE=7.2; TOTAL=36.0; FLOORS=2
b=B(REF,wall=(0.82, 0.79, 0.72),roof=(0.45, 0.43, 0.4),trim=(0.88, 0.85, 0.78),accent=(0.3, 0.3, 0.3))
FRONT=front_edge(b,AZ)
cands=[]
for i,(a,c) in enumerate(b.edges()):
 L=math.hypot(c[0]-a[0],c[1]-a[1]); n,_=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
 d=min(abs(eaz-AZ),360-abs(eaz-AZ))
 if d<60 and L>2.5: cands.append((L,i))
if cands: FRONT=max(cands)[1]  # longest segmented-facade edge facing AZ
a,c=b.edges()[FRONT]; NORM,_=b.outward(a,c); _L=math.hypot(c[0]-a[0],c[1]-a[1]); EDGE_DIR=[(c[0]-a[0])/_L,(c[1]-a[1])/_L]; PERP=[-EDGE_DIR[1],EDGE_DIR[0]]
b.walls(EAVE)
flat_roof2(b,EAVE)  # flat/parapet roof per nomination/photo
openings(b,FRONT,FLOORS,EAVE,spacing=4.2,w=1.6,arch=False,storefront=False,win_h=1.8,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
b.box('wall',0,14.5,0,24.5,59,20.5)  # northern 7-floor mill block stepped above 2st south warehouse (text/photo)
b.box('wall',17,17,24.5,36.0,15,13)  # 118ft tower element at north end
b.box('trim',0,14.5,24.5,25.1,59.6,21.1)  # parapet cap on 7-floor block
[b.box('glass',29.6,yy,zz,zz+1.7,0.18,2.2) for zz in (10.5,14.0,17.5,21.0) for yy in (8,13,18,23)]  # grouped sash rows, east face of upper block
[b.box('glass',xx,24.9,zz,zz+1.7,2.4,0.18) for zz in (10.5,14.0,17.5,21.0) for xx in (-22,-14,-6,2,10)]  # grouped sash, north face
awning_front(b,FRONT,3.6,0.92,2.8)
[b.box('glass',24.6,yy,zz,zz+1.8,0.18,2.0) for zz in (27,30.5) for yy in (14,18,22)]  # tower sash rows (render1 fix)  # loading canopy on south/east elevations in photo
# render1 fix: render1 vs photo: stepped 2st/7st/tower massing correct but tower blank; added tower sash rows, deeper loading canopy
[b.box('glass',xx,4.05,zz,zz+1.7,2.4,0.18) for zz in (10.5,14.0,17.5,21.0) for xx in (-22,-14,-6,2,10,18,26)]  # independent review: south sash rows of 7-floor block
[b.box('glass',9.4,yy,zz,zz+1.7,0.18,2.2) for zz in (27.0,30.5,33.5) for yy in (13,17,21)]  # independent review: tower west sash
finish(b,EAVE,TOTAL,evidence='Reinforced-concrete cereal mill whole block, southern 2/3 two stories, northern side rises 7 floors, flat roof full parapet, grouped 4/4+6/6 sash, recessed bays/pilasters floors3-7, tower 118ft, SE entry; photos east/west + south/east elevations showing stepped massing',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=35,height_note='eave/total from nomination stories/form + photo, checked vs queue height 6.9')

# independent review (separate agent, did not sculpt tranche 16): northern seven-floor block was blank on its long south face (Section 7: recessed bays/pilasters with sash above the windowless 3rd/4th floors); added sash rows to that face and the tower's west face.
