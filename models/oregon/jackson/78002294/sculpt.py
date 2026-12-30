#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 78002294 White John B., House, Rock Point -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 1st L-plan south-facing dressed siding, shingled gable roof rear slope breaks lower, 31ft formal facade 9/6 sash pedimented architraves flanking central entry transom/sidelights, gable entry portico boxed cornice decorative post framework, ell 6/6 sash shed porches, flared-top chimney; photos south facade, west/south ell, north, east
# Footprint-rooted on Overture GERS 44e24bc8-3fcc-40a0-aad4-6eeb19864562 (queue area 147 m2, height 4.942058086395264, floors None, score 77.5); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'44e24bc8-3fcc-40a0-aad4-6eeb19864562','version':3,
  'outline':[[-123.092211,42.4331514],[-123.092271,42.433136],[-123.0922698,42.4331334],[-123.0922553,42.4331024],[-123.0922161,42.4330188],[-123.0921733,42.4330297],[-123.0921639,42.4330096],[-123.0921271,42.433019],[-123.0921368,42.43304],[-123.0920944,42.4330508],[-123.0921437,42.433157],[-123.0922062,42.433141],[-123.092211,42.4331514]]},
]
footprints.use(FOOTPRINTS, name='White John B., House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='78002294'; AZ=180; EAVE=3.6; TOTAL=7.4; FLOORS=1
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
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR)  # side gable, ridge parallel to principal facade
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.7,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
pediment_front(b,FRONT,3.2,5.3,width_frac=0.48,depth=3.2)  # gable entry portico
columns_front(b,FRONT,2,3.2,depth=2.0,width_frac=0.28,r=0.24)  # decorative portico posts
porch_front(b,FRONT,0.4,2.0,3.0,2)  # entry porch deck
chimneys(b,1,TOTAL+1.3)  # chimney count from photo/text, seated on roof
# render1 fix: render1 vs photo: entry portico tiny, roof too low; steepened roof, enlarged portico pediment, raised chimney
finish(b,EAVE,TOTAL,evidence='1st L-plan south-facing dressed siding, shingled gable roof rear slope breaks lower, 31ft formal facade 9/6 sash pedimented architraves flanking central entry transom/sidelights, gable entry portico boxed cornice decorative post framework, ell 6/6 sash shed porches, flared-top chimney; photos south facade, west/south ell, north, east',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=35,height_note='eave/total from nomination stories/form + photo, checked vs queue height 4.942058086395264')

# independent review (separate agent, did not sculpt tranche 16): gable entry portico is the facade feature; render2 portico was shallow and the chimney a stub (text: rebuilt flare-top chimney). Deepened the portico pediment and raised the chimney.
