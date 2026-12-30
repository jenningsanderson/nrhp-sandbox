#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 94001024 Working, James W., Flats, Eugene -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 2st Craftsman four-plex clapboard rectangular, low intersecting hip roof east gable dormer, north/south bay gables, exposed rafter tails, full-width east two-tier porch 5 bays posts/balconies, symmetrical picture/casement fenestration, concrete block foundation; photos east front, NE/SW corners, south facade
# Footprint-rooted on Overture GERS 6d56da37-712c-46ae-9ea1-81df324aec2e (queue area 302 m2, height 5.3184814453125, floors 2, score 77.6); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'6d56da37-712c-46ae-9ea1-81df324aec2e','version':3,
  'outline':[[-123.0991756,44.0530952],[-123.0992614,44.0530948],[-123.09926,44.0529461],[-123.0991236,44.0529468],[-123.0991237,44.0529534],[-123.0990289,44.0529538],[-123.0990302,44.0530938],[-123.0991162,44.0530933],[-123.0991163,44.0531028],[-123.0991757,44.0531025],[-123.0991756,44.0530952]]},
]
footprints.use(FOOTPRINTS, name='Working, James W., Flats')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='94001024'; AZ=90; EAVE=6.8; TOTAL=8.8; FLOORS=2
b=B(REF,wall=(0.9, 0.87, 0.8),roof=(0.38, 0.35, 0.32),trim=(0.94, 0.92, 0.88),accent=(0.3, 0.3, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.15,arch=False,storefront=False,win_h=1.5,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
porch_front(b,FRONT,0.98,3.3,3.5,7)  # full-width ground porch
balconies_front(b,FRONT,2,EAVE,count=3)  # second-tier porch/balconies
pediment_front(b,FRONT,EAVE,TOTAL-0.2,width_frac=0.34,depth=0.9)  # east gable dormer
band(b,3.35,3.65,'trim',0.14)  # porch tier band
chimneys(b,1,TOTAL+0.8)  # chimney count from photo/text, seated on roof
# render1 fix: render1 vs photo: two-tier east porch too shallow; deepened porch, raised chimney
porch_front(b,FRONT,0.98,3.3,6.2,7)  # independent review: upper tier of two-tier east porch
balconies_front(b,FRONT,2,EAVE,count=4)  # independent review: four unit balconies
finish(b,EAVE,TOTAL,evidence='2st Craftsman four-plex clapboard rectangular, low intersecting hip roof east gable dormer, north/south bay gables, exposed rafter tails, full-width east two-tier porch 5 bays posts/balconies, symmetrical picture/casement fenestration, concrete block foundation; photos east front, NE/SW corners, south facade',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=125,height_note='eave/total from nomination stories/form + photo, checked vs queue height 5.3184814453125')

# independent review (separate agent, did not sculpt tranche 16): full-width east two-tier porch/balconies (four units, each with porch or balcony) read as a single ground porch; added the upper porch tier and balcony rails.
