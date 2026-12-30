#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 83002165 South First National Bank Block, Salem -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 2st High Victorian Italianate brick/stucco double unit main 44x80ft +60ft 1st rear warehouse addition, east Commercial St facade cast-iron/galvanized columns bracketed cornice pent roof, upper stucco 2 sections 3 bays rusticated pilasters tall 1/1 sash string courses, plate-glass shopfronts recessed entry; photos east front, historic block, aerial, west warehouse
# Footprint-rooted on Overture GERS d4e809bb-85c1-40f2-91f8-59ce07273ca8 (queue area 539 m2, height None, floors None, score 77.5); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'d4e809bb-85c1-40f2-91f8-59ce07273ca8','version':1,
  'outline':[[-123.0398866,44.9419948],[-123.0398295,44.9421088],[-123.0403092,44.9422291],[-123.0403672,44.942116],[-123.0398866,44.9419948]]},
]
footprints.use(FOOTPRINTS, name='South First National Bank Block')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='83002165'; AZ=70; EAVE=7.8; TOTAL=8.6; FLOORS=2
b=B(REF,wall=(0.78, 0.7, 0.6),roof=(0.44, 0.42, 0.4),trim=(0.9, 0.86, 0.78),accent=(0.3, 0.3, 0.3))
FRONT=0  # east Commercial St short facade (render1 fix)
cands=[]
for i,(a,c) in enumerate(b.edges()):
 L=math.hypot(c[0]-a[0],c[1]-a[1]); n,_=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
 d=min(abs(eaz-AZ),360-abs(eaz-AZ))
 if d<60 and L>2.5: cands.append((L,i))
if False: FRONT=max(cands)[1]  # longest segmented-facade edge facing AZ
a,c=b.edges()[FRONT]; NORM,_=b.outward(a,c); _L=math.hypot(c[0]-a[0],c[1]-a[1]); EDGE_DIR=[(c[0]-a[0])/_L,(c[1]-a[1])/_L]; PERP=[-EDGE_DIR[1],EDGE_DIR[0]]
b.walls(4.4)  # 1st rear warehouse height; 2st main block added as stepped box below
flat_roof2(b,4.4)
_a,_c=b.edges()[FRONT]; _n,_=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); b.box('wall',b.cx+_n[0]*7.5,b.cy+_n[1]*7.5,0,7.8,13.6,24.5,yaw=_yaw)  # independent review: 2st main block re-seated on front portion, aligned to front edge
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=0.95,arch=False,storefront=True,win_h=2.0,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
band(b,3.9,4.2,'trim',0.16)  # string course
band(b,7.3,7.8,'trim',0.24)  # bracketed metal cornice/pent roof
crests(b,FRONT,EAVE,count=6)  # console brackets/cresting read
awning_front(b,FRONT,3.6,0.92,1.6)  # shopfront canopy line
# render1 fix: render1 vs photo: uniform 2st volume overstates 1st rear warehouse and long side read as front; rebuilt stepped 2st east main + 1st rear, front edge corrected to east short facade
finish(b,EAVE,TOTAL,evidence='2st High Victorian Italianate brick/stucco double unit main 44x80ft +60ft 1st rear warehouse addition, east Commercial St facade cast-iron/galvanized columns bracketed cornice pent roof, upper stucco 2 sections 3 bays rusticated pilasters tall 1/1 sash string courses, plate-glass shopfronts recessed entry; photos east front, historic block, aerial, west warehouse',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=145,height_note='eave/total from nomination stories/form + photo, checked vs queue height None')

# independent review (separate agent, did not sculpt tranche 16): stepped main-block box was misplaced/yawed, rendering as a huge blank slab beside the facade; re-seated the 44x80ft two-storey block on the front (Commercial St) portion of the footprint, aligned to the front edge, over the one-storey rear addition.
