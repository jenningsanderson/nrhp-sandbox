#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91001569 Preston, Charles, House, Seaside -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 2st Craftsman/Bungalow modified rectangle, low truncated hip composition roof wide eaves exposed rafters, partially enclosed porch across north facade wrapping east sunporch, 1/1 sash, stuccoed east exterior chimney, detached garage not in footprint; photo facade + garage
# Footprint-rooted on Overture GERS b0b39f07-744e-497a-b2e9-cfc9cc9622df (queue area 122 m2, height 6.021563529968262, floors None, score 77.8); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'b0b39f07-744e-497a-b2e9-cfc9cc9622df','version':2,
  'outline':[[-123.9294938,45.9885504],[-123.9295243,45.988453],[-123.9293858,45.9884321],[-123.9293553,45.9885294],[-123.9294938,45.9885504]]},
]
footprints.use(FOOTPRINTS, name='Preston, Charles, House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='91001569'; AZ=0; EAVE=6.0; TOTAL=7.8; FLOORS=2
b=B(REF,wall=(0.86, 0.82, 0.74),roof=(0.38, 0.35, 0.32),trim=(0.92, 0.89, 0.82),accent=(0.3, 0.3, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.5,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
porch_front(b,FRONT,0.98,3.1,3.2,6)  # full facade porch wrapping to east sunporch
band(b,5.7,6.05,'trim',0.2)  # wide eave band
chimneys(b,1,TOTAL+2.3)  # chimney count/placement from photo/text, seated on roof
# render1 fix: render1 vs photo: facade porch too shallow, chimney buried; deepened porch, raised stucco chimney
band(b,0,0.6,'stone',0.1)  # independent review: stucco foundation
finish(b,EAVE,TOTAL,evidence='2st Craftsman/Bungalow modified rectangle, low truncated hip composition roof wide eaves exposed rafters, partially enclosed porch across north facade wrapping east sunporch, 1/1 sash, stuccoed east exterior chimney, detached garage not in footprint; photo facade + garage',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=215,height_note='eave/total from nomination stories/form + photo, checked vs queue height 6.021563529968262')

# independent review (separate agent, did not sculpt tranche 16): photo shows a tall thin chimney well above the truncated hip; render2 had a stub. Raised the chimney and added the stucco foundation band.
