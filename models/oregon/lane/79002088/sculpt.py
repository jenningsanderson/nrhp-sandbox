#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 79002088 Campbell, Robert E., House, Springfield -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 1.5st Gothic Revival T-form shiplap plank, main front gable east 16x20ft central entry porch deck, lancet glazed door pointed arch transom over entry, north wing 15x40ft recessed porch jigsaw honeysuckle, 4/4 sash, 2 brick chimneys main ornate cast-tile hearts/stars; photos east front, chimney detail, west/south, lancet detail (footprint larger than 1162sqft ground floor incl porches - caveat)
# Footprint-rooted on Overture GERS 51b021f9-ff7f-48bf-8a7a-d1f019e4c2aa (queue area 194 m2, height 6.180795192718506, floors None, score 77.5); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_builder import B
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='79002088'; AZ=90; EAVE=4.6; TOTAL=8.4; FLOORS=1
b=B(REF,wall=(0.9, 0.87, 0.8),roof=(0.4, 0.37, 0.34),trim=(0.94, 0.92, 0.88),accent=(0.3, 0.3, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=0.95,arch=True,storefront=False,win_h=1.7,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
pediment_front(b,FRONT,EAVE,TOTAL-0.1,width_frac=0.6,depth=0.8)  # steep front gable lancet read
porch_front(b,FRONT,0.9,3.3,3.3,6)  # front porch with deck
balconies_front(b,FRONT,2,6.2,count=1)  # porch deck railing under lancet door
chimneys(b,2,TOTAL+1.0)  # chimney count from photo/text, seated on roof
# render1 fix: render1 vs photo: front porch/deck too shallow, ornate chimney buried; deepened porch, raised chimneys
finish(b,EAVE,TOTAL,evidence='1.5st Gothic Revival T-form shiplap plank, main front gable east 16x20ft central entry porch deck, lancet glazed door pointed arch transom over entry, north wing 15x40ft recessed porch jigsaw honeysuckle, 4/4 sash, 2 brick chimneys main ornate cast-tile hearts/stars; photos east front, chimney detail, west/south, lancet detail (footprint larger than 1162sqft ground floor incl porches - caveat)',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=True,held_reason='HELD footprint 194m2 vs 1,162sqft (108m2) ground floor in Section 7 (16x20ft + 15x40ft T-form); polygon merges adjacent mass, needs rematch/split',mismatch='footprint-oversize-merged',materials=None,az=125,height_note='eave/total from nomination stories/form + photo, checked vs queue height 6.180795192718506')

# independent review (separate agent, did not sculpt tranche 16): DEMOTED to held: Section 7 ground floor is 1,162sqft (108m2; 16x20ft front + 15x40ft wing), but the footprint is 194m2 (1.8x) spanning 12.7x20.4m, merging adjacent/deck mass; render2 is oversize against the compact Gothic T-form photo. Needs rematch/split.
