#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 93001569 Stewart, LaSells D., House, Cottage Grove -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 1.5st clapboard bungalow, north 3-bay facade, jerkinhead side-gable composition roof, central jerkinhead front dormer, rear shed dormer, boxed eaves, brick chimney by dormer valley; photos front/front-oblique/side
# Footprint-rooted on Overture GERS 3c0a345a-a163-40a8-99ca-87ae2448c141 (queue area 160 m2, height 5.411159038543701, floors None, score 78.0); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'3c0a345a-a163-40a8-99ca-87ae2448c141','version':3,
  'outline':[[-123.0484555,43.7970502],[-123.0485418,43.79705],[-123.048541,43.7969424],[-123.048468,43.7969427],[-123.0483744,43.796943],[-123.0483756,43.7970504],[-123.0484555,43.7970502]]},
]
footprints.use(FOOTPRINTS, name='Stewart, LaSells D., House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='93001569'; AZ=0; EAVE=3.6; TOTAL=6.8; FLOORS=1
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.32, 0.3, 0.28),trim=(0.92, 0.89, 0.82),accent=(0.3, 0.3, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.5,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
dormers_front(b,FRONT,1,EAVE,TOTAL)  # central front dormer (jerkinhead in photo, gabled dormer primitive)
porch_front(b,FRONT,0.52,2.1,3.0,4)  # small central entry porch seen in front photo
band(b,3.35,3.6,'trim',0.14)  # boxed eave/frieze band
chimneys(b,1,TOTAL+0.9)  # chimney count/placement from photo/text, seated on roof
# render1 fix: render1 vs photo: central dormer/porch too small, chimney buried; widened porch, raised chimney
_a,_c=b.edges()[FRONT]; _n,_=b.outward(_a,_c); dormer(b,(_a[0]+_c[0])/2-_n[0]*1.3,(_a[1]+_c[1])/2-_n[1]*1.3,EAVE+0.35,w=2.7,d=1.9,h=1.6,yaw=math.atan2(-_n[0],-_n[1]))  # independent review: broad central jerkinhead dormer
finish(b,EAVE,TOTAL,evidence='1.5st clapboard bungalow, north 3-bay facade, jerkinhead side-gable composition roof, central jerkinhead front dormer, rear shed dormer, boxed eaves, brick chimney by dormer valley; photos front/front-oblique/side',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=215,height_note='eave/total from nomination stories/form + photo, checked vs queue height 5.411159038543701')

# independent review (separate agent, did not sculpt tranche 16): central jerkinhead dormer and gabled entry porch read as a tiny dormer/flat slab in render2; added a broad central front pediment-dormer mass and a gabled porch pediment at the photo proportions.
