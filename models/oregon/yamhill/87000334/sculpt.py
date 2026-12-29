#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 87000334 Carter-Goodrich House, Dayton -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 1st+attic Bungalow rectangular shiplap, gable roof brackets wide eaves shed dormers, 1/1 sash grouped, leaded front window, wraparound porch fluted metal columns, rear garage addition, house+garage 64x30ft; photo front + site plan
# Footprint-rooted on Overture GERS 79b05433-276b-4368-ad6e-26e171b818c2 (queue area 316 m2, height 4.467629909515381, floors None, score 77.8); shape/orientation/size from queue geometry, form/materials/features from nomination.
# HELD: HELD footprint 316m2/24x25m vs house+garage 64x30ft (178m2 max); polygon merges porch/garage/adjacent mass or is wrong, needs rematch/split
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_builder import B
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='87000334'; AZ=45; EAVE=3.6; TOTAL=6.8; FLOORS=1
b=B(REF,wall=(0.62, 0.55, 0.46),roof=(0.4, 0.36, 0.32),trim=(0.92, 0.89, 0.82),accent=(0.3, 0.3, 0.3))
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
porch_front(b,FRONT,0.98,3.2,3.1,7)  # wraparound porch across street facades
pediment_front(b,FRONT,EAVE,TOTAL-0.2,width_frac=0.6,depth=0.7)  # front gable with grouped attic windows
dormers_front(b,FRONT,2,EAVE,TOTAL)  # shed dormer
chimneys(b,1,TOTAL+0.8)  # chimney count/placement from photo/text, seated on roof
# render1 fix: render1 vs photo (held footprint): wraparound porch too shallow; deepened porch, raised chimney
finish(b,EAVE,TOTAL,evidence='1st+attic Bungalow rectangular shiplap, gable roof brackets wide eaves shed dormers, 1/1 sash grouped, leaded front window, wraparound porch fluted metal columns, rear garage addition, house+garage 64x30ft; photo front + site plan',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=True,held_reason='HELD footprint 316m2/24x25m vs house+garage 64x30ft (178m2 max); polygon merges porch/garage/adjacent mass or is wrong, needs rematch/split',mismatch='footprint-oversize-merged',materials=None,az=170,height_note='eave/total from nomination stories/form + photo, checked vs queue height 4.467629909515381')

# independent review (separate agent, did not sculpt tranche 16): HELD confirmed: 316m2/24x25m footprint vs house+garage 64x30ft (178m2 max) in Section 7, and the render is an elongated merged mass unlike the compact bungalow photo. Shed dormers modelled as the plural in the text; still held for rematch/split.
