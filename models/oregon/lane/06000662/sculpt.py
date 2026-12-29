#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 06000662 Marx--Schaefers House, Eugene -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 1.5st Craftsman square plan weatherboard, side-facing gable composition roof wide bargeboards eave brackets, large east gable dormer 6 casements, east entry porch south half grouped square posts gable roof solid railing, north porch similar, 6/1 sash, brick chimneys east/north; colour photos east/north/west, dormer/porch detail
# Footprint-rooted on Overture GERS 3227ba9f-3b87-40a1-a92e-6604ac83ecc6 (queue area 230 m2, height 5.392296314239502, floors None, score 77.6); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_builder import B
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='06000662'; AZ=90; EAVE=3.9; TOTAL=7.0; FLOORS=1
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.4, 0.37, 0.34),trim=(0.94, 0.92, 0.88),accent=(0.3, 0.3, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.1,arch=False,storefront=False,win_h=1.5,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
dormers_front(b,FRONT,1,EAVE,TOTAL)  # large central east gable dormer
porch_front(b,FRONT,0.72,3.1,3.3,6)  # east entry porch grouped posts
pediment_front(b,FRONT,3.2,4.4,width_frac=0.42,depth=2.3)  # porch gable
chimneys(b,2,TOTAL+0.9)  # chimney count from photo/text, seated on roof
# render1 fix: render1 vs colour photo: east porch/dormer too small at left face; widened porch, raised chimneys
finish(b,EAVE,TOTAL,evidence='1.5st Craftsman square plan weatherboard, side-facing gable composition roof wide bargeboards eave brackets, large east gable dormer 6 casements, east entry porch south half grouped square posts gable roof solid railing, north porch similar, 6/1 sash, brick chimneys east/north; colour photos east/north/west, dormer/porch detail',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=True,held_reason='HELD footprint 230m2/22.0x13.4m elongated merged polygon vs basically square-plan 1.5st house with detached garage in Section 7; needs rematch/split',mismatch='footprint-oversize-merged-garage',materials=None,az=125,height_note='eave/total from nomination stories/form + photo, checked vs queue height 5.392296314239502')

# independent review (separate agent, did not sculpt tranche 16): DEMOTED to held: Section 7 is a basically square-plan 1.5-storey house with a detached non-contributing garage, but the footprint is 230m2 in a 22.0x13.4m elongated polygon merging an eastern mass (garage/adjacent) with the house; render2 is a long low bar unlike the square Craftsman photo. Needs rematch/split.
