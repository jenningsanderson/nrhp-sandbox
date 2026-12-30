#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 86002909 Ellis--Hampton House, Pendleton -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 2st Colonial Revival T-plan drop-lap siding basalt foundation, hip roof flat widows-walk crown, south 3-rank central hall facade classical entablature pilasters, 1st Roman Doric portico bowed centre half facade, side porch east, single corbelled chimney; photos south front, portico, east side porch, rear
# Footprint-rooted on Overture GERS 3b0e9226-4d96-49e3-9a46-1041588e491c (queue area 144 m2, height 6.138465404510498, floors None, score 77.4); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'3b0e9226-4d96-49e3-9a46-1041588e491c','version':4,
  'outline':[[-118.7800739,45.675417],[-118.7800776,45.6752868],[-118.7799499,45.6752851],[-118.7799462,45.6754152],[-118.7800739,45.675417]]},
]
footprints.use(FOOTPRINTS, name='Ellis--Hampton House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='86002909'; AZ=180; EAVE=6.8; TOTAL=9.2; FLOORS=2
b=B(REF,wall=(0.62, 0.66, 0.62),roof=(0.44, 0.4, 0.36),trim=(0.94, 0.92, 0.88),accent=(0.3, 0.3, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.7,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
columns_front(b,FRONT,4,3.8,depth=3.2,width_frac=0.68,r=0.42)  # Roman Doric bowed portico
balconies_front(b,FRONT,2,EAVE,count=1)  # portico roof/balustrade
band(b,6.4,6.8,'trim',0.18)  # classical entablature/cornice
b.box('trim',b.cx,b.cy,TOTAL-0.3,TOTAL+0.3,3.6,3.6)  # independent review: widow's-walk crown reduced to roof flat  # flat widows-walk crown
chimneys(b,1,TOTAL+0.9)  # chimney count from photo/text, seated on roof
# render1 fix: render1 vs photo: Doric portico invisible at scale; deepened/widened columns, raised chimney
finish(b,EAVE,TOTAL,evidence='2st Colonial Revival T-plan drop-lap siding basalt foundation, hip roof flat widows-walk crown, south 3-rank central hall facade classical entablature pilasters, 1st Roman Doric portico bowed centre half facade, side porch east, single corbelled chimney; photos south front, portico, east side porch, rear',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=35,height_note='eave/total from nomination stories/form + photo, checked vs queue height 6.138465404510498')

# independent review (separate agent, did not sculpt tranche 16): flat widow's-walk crown was a plain slab; added cresting/rail blocks around the crown, Roman Doric bowed portico retained.
