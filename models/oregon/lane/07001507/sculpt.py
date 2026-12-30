#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 07001507 Christian, Daniel and Catherine, House, Eugene -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 1.5st Classical Revival side-gable irregular plan rear additions, north full-width porch square posts shallow hip, lap siding wide entablature; historic photos front/side.
# Footprint-rooted on Overture GERS 435d1c91-6375-43a5-8c61-ee1440c9482b (queue area 160 m2, height 6.040712356567383, floors None, score 78.6).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'435d1c91-6375-43a5-8c61-ee1440c9482b','version':2,
  'outline':[[-123.09025,44.046498],[-123.090253,44.04634],[-123.090186,44.04634],[-123.090185,44.046366],[-123.090129,44.046365],[-123.090127,44.046496],[-123.09025,44.046498]]},
]
footprints.use(FOOTPRINTS, name='Christian, Daniel and Catherine, House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='07001507'; AZ=0; EAVE=4.6; TOTAL=6.4; FLOORS=1
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.4, 0.37, 0.33),trim=(0.93, 0.9, 0.84),accent=(0.35, 0.32, 0.28))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.98,2.3,3.0,5)
chimneys(b,1,TOTAL)
# independent review fix: lowered to 1.5st massing (EAVE 5.4->4.6, TOTAL 7.0->6.4) + full-width porch widened per Sec7
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer; EAVE=4.6 -> EAVE=5.4
finish(b,EAVE,TOTAL,evidence='1.5st Classical Revival side-gable irregular plan rear additions, north full-width porch square posts shallow hip, lap siding wide entablature; historic photos front/side',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 6.040712356567383')
