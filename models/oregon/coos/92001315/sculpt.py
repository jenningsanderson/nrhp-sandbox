#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 92001315 Harlocker, Judge Lintner, House, Coquille -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 2.5st Queen Anne weatherboard+imbricated shingle, west entry L porch, hexagonal NW tower, steep intersecting gables, ornate gable truss; photo west+gabledetail.
# Footprint-rooted on Overture GERS ecafbbac-7f32-40e2-bb7a-ccfdb57d0c71 (queue area 200 m2, height 5.55237340927124, floors 3, score 78.8).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_builder import B
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='92001315'; AZ=270; EAVE=7.0; TOTAL=11.0; FLOORS=2
b=B(REF,wall=(0.78, 0.72, 0.62),roof=(0.36, 0.32, 0.3),trim=(0.92, 0.88, 0.8),accent=(0.4, 0.32, 0.26))
FRONT=front_edge(b,AZ)
# longest edge facing within 60deg of AZ (segmented facade fix)
cands=[]
for i,(a,c) in enumerate(b.edges()):
 L=math.hypot(c[0]-a[0],c[1]-a[1]); n,_=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
 d=min(abs(eaz-AZ),360-abs(eaz-AZ))
 if d<60 and L>2.5: cands.append((L,i))
if cands: FRONT=max(cands)[1]
a,c=b.edges()[FRONT]; NORM,_=b.outward(a,c); _L=math.hypot(c[0]-a[0],c[1]-a[1]); EDGE_DIR=[(c[0]-a[0])/_L,(c[1]-a[1])/_L]
b.walls(EAVE)
band(b,0,0.45,'stone',0.1)
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR)
openings(b,FRONT,FLOORS,EAVE,spacing=3.0,w=1.0,arch=False,storefront=False,win_h=1.6)
porch_front(b,FRONT,0.5,1.9,3.2,4)
tower_corner(b,FRONT,1,3.2,11.0,3.6,octagon=True)
dormers_front(b,FRONT,2,EAVE,TOTAL)
chimneys(b,1,TOTAL)
# independent review fix: hexagonal NW tower raised to ridge height + gable pediment per photo
pediment_front(b,FRONT,EAVE,TOTAL-0.3,0.5,0.7)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer; tower_corner(b,FRONT,1,3.0,9.6,3.0 -> tower_corner(b,FRONT,1,3.0,10.2,3.0
finish(b,EAVE,TOTAL,evidence='2.5st Queen Anne weatherboard+imbricated shingle, west entry L porch, hexagonal NW tower, steep intersecting gables, ornate gable truss; photo west+gabledetail',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 5.55237340927124')
