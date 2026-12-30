#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 97000587 Nelson, Carl E., House, Salem -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 1.5st English Cottage shingle siding main 34x32ft + polygonal west bay + south sunroom/sewing additions, high jerkinhead cross gables crockets, hip/shed dormers, multi-light casement banks, projecting gabled entrance/breakfast east offset braced hood stoop, garage separate; photos street facade, south sunroom, west bay, garage
# Footprint-rooted on Overture GERS 70eab968-62f6-484a-91ce-225d8e2d3bd3 (queue area 164 m2, height 5.1328582763671875, floors None, score 77.7); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'70eab968-62f6-484a-91ce-225d8e2d3bd3','version':2,
  'outline':[[-123.0249756,44.94725],[-123.025133,44.9472907],[-123.0251961,44.9471685],[-123.0250794,44.9471383],[-123.0250448,44.9472053],[-123.0250041,44.9471948],[-123.0249756,44.94725]]},
]
footprints.use(FOOTPRINTS, name='Nelson, Carl E., House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='97000587'; AZ=0; EAVE=4.4; TOTAL=8.0; FLOORS=1
b=B(REF,wall=(0.86, 0.82, 0.74),roof=(0.44, 0.38, 0.32),trim=(0.9, 0.87, 0.8),accent=(0.3, 0.3, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.2,arch=False,storefront=False,win_h=1.5,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
pediment_front(b,FRONT,EAVE,TOTAL-0.3,width_frac=0.5,depth=0.9)  # projecting gabled entrance section
dormers_front(b,FRONT,2,EAVE,TOTAL)  # hip/shed dormers
bay_front(b,FRONT,1,EAVE,side=0.25,size=4.0)  # polygonal window bay read
porch_front(b,FRONT,0.3,1.4,2.9,2)  # braced-hood front stoop
chimneys(b,1,TOTAL+0.9)  # chimney count/placement from photo/text, seated on roof
# render1 fix: render1 vs photo: dormer rhythm sparse; third dormer, raised chimney
finish(b,EAVE,TOTAL,evidence='1.5st English Cottage shingle siding main 34x32ft + polygonal west bay + south sunroom/sewing additions, high jerkinhead cross gables crockets, hip/shed dormers, multi-light casement banks, projecting gabled entrance/breakfast east offset braced hood stoop, garage separate; photos street facade, south sunroom, west bay, garage',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=215,height_note='eave/total from nomination stories/form + photo, checked vs queue height 5.1328582763671875')

# independent review (separate agent, did not sculpt tranche 16): three dormer blobs crowded the jerkinhead cross gable (text: hip/shed dormers, plural but subordinate); reduced to two and enlarged the polygonal west bay.
