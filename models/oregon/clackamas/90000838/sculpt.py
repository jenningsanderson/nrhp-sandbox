#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 90000838 Wilson, Andrew P., House, Milwaukie -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 2.5st Foursquare Craftsman shingle cladding, hipped roof front dormer overhanging eaves outriggers, full-width west front porch clustered square posts wrapping north, rear 2st glass sun porch, regular fenestration; photos west facade, porch detail, north, east sun porch
# Footprint-rooted on Overture GERS e19be169-008c-422a-b8d5-2f1963de6272 (queue area 177 m2, height 6.0, floors None, score 77.8); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'e19be169-008c-422a-b8d5-2f1963de6272','version':1,
  'outline':[[-122.6346437,45.4422902],[-122.6346444,45.4421873],[-122.6344468,45.4421867],[-122.6344461,45.4422895],[-122.6346437,45.4422902]]},
]
footprints.use(FOOTPRINTS, name='Wilson, Andrew P., House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='90000838'; AZ=270; EAVE=6.6; TOTAL=9.2; FLOORS=2
b=B(REF,wall=(0.84, 0.8, 0.72),roof=(0.4, 0.36, 0.32),trim=(0.9, 0.87, 0.8),accent=(0.3, 0.3, 0.3))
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
porch_front(b,FRONT,0.98,3.2,3.4,6)  # full-width front porch clustered posts
dormers_front(b,FRONT,1,EAVE,TOTAL)  # front hip dormer
band(b,6.25,6.6,'trim',0.2)  # overhanging eave band
chimneys(b,1,TOTAL+0.9)  # chimney count/placement from photo/text, seated on roof
# render1 fix: render1 vs photo: full-width porch too shallow; deepened porch, raised chimney
columns_front(b,FRONT,4,3.2,depth=3.0,width_frac=0.9,r=0.25)  # independent review: clustered square porch posts
finish(b,EAVE,TOTAL,evidence='2.5st Foursquare Craftsman shingle cladding, hipped roof front dormer overhanging eaves outriggers, full-width west front porch clustered square posts wrapping north, rear 2st glass sun porch, regular fenestration; photos west facade, porch detail, north, east sun porch',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=305,height_note='eave/total from nomination stories/form + photo, checked vs queue height 6.0')

# independent review (separate agent, did not sculpt tranche 16): full-width porch clustered square posts were absent (flat slab only); added the clustered porch columns under the porch roof, front hip dormer retained.
