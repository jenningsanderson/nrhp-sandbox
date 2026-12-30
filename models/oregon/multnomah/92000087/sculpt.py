#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 92000087 Roome--Stearns House, Portland -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 1st+attic Queen Anne cottage 59x22ft weatherboard, steep shingled gable, prominent cutaway bays west(front)+south fishscale gables, front porch, tall windows ornate trim, 2 fluted end chimneys at apex, raised bank/daylight basement; photos front/south bays, rear addition
# Footprint-rooted on Overture GERS 11046b0f-7563-4aae-9f0f-1f4a4276f5f3 (queue area 145 m2, height 8.1, floors 2, score 77.7); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'11046b0f-7563-4aae-9f0f-1f4a4276f5f3','version':1,
  'outline':[[-122.6533265,45.5382259],[-122.6533262,45.5381197],[-122.6532303,45.5381198],[-122.6532303,45.5381449],[-122.6531965,45.5381449],[-122.6531966,45.5381584],[-122.6531402,45.5381585],[-122.6531404,45.5382262],[-122.6533265,45.5382259]]},
]
footprints.use(FOOTPRINTS, name='Roome--Stearns House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='92000087'; AZ=270; EAVE=3.8; TOTAL=8.2; FLOORS=1
b=B(REF,wall=(0.88, 0.84, 0.76),roof=(0.38, 0.35, 0.32),trim=(0.94, 0.92, 0.88),accent=(0.3, 0.3, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.9,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
bay_front(b,FRONT,1,EAVE,side=0.62,size=4.8)  # prominent front cutaway bay
pediment_front(b,FRONT,EAVE,TOTAL-0.2,width_frac=0.55,depth=1.0)  # fishscale front gable
porch_front(b,FRONT,0.85,2.8,3.2,6)  # front porch
chimneys(b,2,TOTAL+1.0)  # chimney count from photo/text, seated on roof
# render1 fix: render1 vs photo: front bay/porch small, chimneys buried; enlarged bay+porch, raised chimneys
finish(b,EAVE,TOTAL,evidence='1st+attic Queen Anne cottage 59x22ft weatherboard, steep shingled gable, prominent cutaway bays west(front)+south fishscale gables, front porch, tall windows ornate trim, 2 fluted end chimneys at apex, raised bank/daylight basement; photos front/south bays, rear addition',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=305,height_note='eave/total from nomination stories/form + photo, checked vs queue height 8.1')

# independent review (separate agent, did not sculpt tranche 16): prominent front cutaway bay and porch under-read; enlarged the bay, widened the porch and deepened the fishscale front gable.
