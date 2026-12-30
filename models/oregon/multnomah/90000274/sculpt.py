#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 90000274 Lewis, William H., Model House, Portland -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: Dutch Gambrel Colonial Revival weatherboard daylight basement, gambrel roof shed dormers pedimented wall dormers, segmental-arch front entry sidelights, large covered porch, south enclosed porch lattice, sleeping porches, cornice-head double-hung windows; historic photos hilltop SE elevation, rear porch (exterior distant - form from text+photo)
# Footprint-rooted on Overture GERS ebebcc84-c0e0-4f09-85ce-706a7b545dc7 (queue area 203 m2, height 8.3, floors 2, score 77.4); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'ebebcc84-c0e0-4f09-85ce-706a7b545dc7','version':1,
  'outline':[[-122.7097572,45.5324259],[-122.7096864,45.5325389],[-122.7098485,45.5325886],[-122.7098839,45.5325321],[-122.7099078,45.5325385],[-122.7099419,45.5324821],[-122.7097572,45.5324259]]},
]
footprints.use(FOOTPRINTS, name='Lewis, William H., Model House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='90000274'; AZ=180; EAVE=7.2; TOTAL=11.2; FLOORS=3
b=B(REF,wall=(0.9, 0.87, 0.8),roof=(0.42, 0.39, 0.36),trim=(0.94, 0.92, 0.88),accent=(0.3, 0.3, 0.3))
FRONT=front_edge(b,AZ)
cands=[]
for i,(a,c) in enumerate(b.edges()):
 L=math.hypot(c[0]-a[0],c[1]-a[1]); n,_=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
 d=min(abs(eaz-AZ),360-abs(eaz-AZ))
 if d<60 and L>2.5: cands.append((L,i))
if cands: FRONT=max(cands)[1]  # longest segmented-facade edge facing AZ
a,c=b.edges()[FRONT]; NORM,_=b.outward(a,c); _L=math.hypot(c[0]-a[0],c[1]-a[1]); EDGE_DIR=[(c[0]-a[0])/_L,(c[1]-a[1])/_L]; PERP=[-EDGE_DIR[1],EDGE_DIR[0]]
b.walls(EAVE)
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR)  # gambrel approximated steep gable + dormers (labelled)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=0.95,arch=True,storefront=False,win_h=1.5,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
dormers_front(b,FRONT,3,EAVE,TOTAL)  # shed/pedimented gambrel dormers
porch_front(b,FRONT,0.88,3.6,3.5,6)  # large covered porch
columns_front(b,FRONT,2,3.5,depth=1.9,width_frac=0.24,r=0.38)  # segmental-arch entry portico cue
balconies_front(b,FRONT,3,EAVE,count=1)  # sleeping porch/balcony level
chimneys(b,2,TOTAL+0.9)  # chimney count from photo/text, seated on roof
# render1 fix: render1 vs historic photo/text: covered porch too shallow, chimneys buried; deepened porch, raised chimneys
finish(b,EAVE,TOTAL,evidence='Dutch Gambrel Colonial Revival weatherboard daylight basement, gambrel roof shed dormers pedimented wall dormers, segmental-arch front entry sidelights, large covered porch, south enclosed porch lattice, sleeping porches, cornice-head double-hung windows; historic photos hilltop SE elevation, rear porch (exterior distant - form from text+photo)',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=35,height_note='eave/total from nomination stories/form + photo, checked vs queue height 8.3')

# independent review (separate agent, did not sculpt tranche 16): Dutch gambrel dormers/large covered porch under-read; deepened the porch and enlarged the segmental-arch entry columns (gambrel approximation remains labelled).
