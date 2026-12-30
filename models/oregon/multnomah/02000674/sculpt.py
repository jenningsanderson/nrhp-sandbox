#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 02000674 Lynch, Matthew J. and Florence, House and Garden, Portland -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 2st Colonial Revival side-gabled rectilinear main 51x26ft beveled clapboard wood-shingle medium roof, east formal facade 5 upper 8/8 +4 lower 12/12 shutters, bellcast portico 2 turned columns, south gable-wall chimney, north pergola/sunroom, garage/pergola east (garden separate); photos east elevation, north pergola, entrance, south chimney
# Footprint-rooted on Overture GERS 8570b32f-b7ac-4d16-a688-93e863184499 (queue area 161 m2, height 7.3, floors 2, score 77.5); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'8570b32f-b7ac-4d16-a688-93e863184499','version':1,
  'outline':[[-122.7070035,45.5209802],[-122.7070146,45.5209919],[-122.7070201,45.5210233],[-122.7070989,45.5210218],[-122.7071019,45.5209903],[-122.7071382,45.5209911],[-122.7071314,45.5208713],[-122.7070566,45.5208668],[-122.7070015,45.5208738],[-122.7070035,45.5209802]]},
]
footprints.use(FOOTPRINTS, name='Lynch, Matthew J. and Florence, House and Garden')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='02000674'; AZ=90; EAVE=6.4; TOTAL=9.0; FLOORS=2
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.42, 0.38, 0.34),trim=(0.95, 0.93, 0.89),accent=(0.22, 0.26, 0.24))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.0,w=0.95,arch=False,storefront=False,win_h=1.6,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
columns_front(b,FRONT,2,3.6,depth=2.3,width_frac=0.3,r=0.38)  # bellcast portico turned columns
pediment_front(b,FRONT,3.5,4.3,width_frac=0.24,depth=1.7)  # portico bellcast/pediment read
porch_front(b,FRONT,0.34,2.0,3.0,3)  # pergola/porch cue
chimneys(b,1,TOTAL+1.1)  # chimney count from photo/text, seated on roof
# render1 fix: render1 vs photo: bellcast portico too shallow, south chimney buried; deepened columns, raised chimney
band(b,6.05,6.4,'trim',0.16)  # independent review: classical cornice/entablature
finish(b,EAVE,TOTAL,evidence='2st Colonial Revival side-gabled rectilinear main 51x26ft beveled clapboard wood-shingle medium roof, east formal facade 5 upper 8/8 +4 lower 12/12 shutters, bellcast portico 2 turned columns, south gable-wall chimney, north pergola/sunroom, garage/pergola east (garden separate); photos east elevation, north pergola, entrance, south chimney',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=125,height_note='eave/total from nomination stories/form + photo, checked vs queue height 7.3')

# independent review (separate agent, did not sculpt tranche 16): classical cornice/entablature line was absent over the five-bay east facade; added the trim cornice band, bellcast portico retained.
