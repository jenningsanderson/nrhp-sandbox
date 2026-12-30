#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 92000062 Peil, Emil and Alice Applegate, House, Ashland -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 1st Craftsman bungalow wood frame, gable-on-hip roof transverse NE sunroom/garage gable, full-width front porch under main roof massive cut sandstone porch/piers, stippled stucco below watertable, scrolled eave brackets, full basement; photos front porch, front elevation truss gable, side, rear sunroom
# Footprint-rooted on Overture GERS bea80fc7-3ca2-4287-82f0-da103fe973f7 (queue area 211 m2, height 5.3207197189331055, floors None, score 77.4); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'bea80fc7-3ca2-4287-82f0-da103fe973f7','version':3,
  'outline':[[-122.7169634,42.1963713],[-122.7169228,42.1964837],[-122.7169988,42.1964988],[-122.7170062,42.1964784],[-122.7171463,42.1965062],[-122.7171796,42.1964142],[-122.7169634,42.1963713]]},
]
footprints.use(FOOTPRINTS, name='Peil, Emil and Alice Applegate, House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='92000062'; AZ=270; EAVE=3.9; TOTAL=6.9; FLOORS=1
b=B(REF,wall=(0.88, 0.84, 0.76),roof=(0.42, 0.39, 0.36),trim=(0.94, 0.92, 0.88),accent=(0.3, 0.3, 0.3))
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
porch_front(b,FRONT,0.98,3.8,3.4,6)  # full-width front porch under main roof
columns_front(b,FRONT,3,3.4,depth=3.5,width_frac=0.85,r=0.65)  # massive cut sandstone piers
pediment_front(b,FRONT,EAVE,TOTAL-0.1,width_frac=0.6,depth=1.5)  # front truss gable
band(b,0,1.2,'stone',0.08)  # stippled stucco basement watertable
chimneys(b,1,TOTAL+0.9)  # chimney count from photo/text, seated on roof
# render1 fix: render1 vs photo: full-width sandstone porch invisible at scale; deepened porch/piers, raised chimney
finish(b,EAVE,TOTAL,evidence='1st Craftsman bungalow wood frame, gable-on-hip roof transverse NE sunroom/garage gable, full-width front porch under main roof massive cut sandstone porch/piers, stippled stucco below watertable, scrolled eave brackets, full basement; photos front porch, front elevation truss gable, side, rear sunroom',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=305,height_note='eave/total from nomination stories/form + photo, checked vs queue height 5.3207197189331055')

# independent review (separate agent, did not sculpt tranche 16): massive cut-sandstone porch piers rendered near-invisible in trim white; enlarged the piers and deepened the front truss gable over the full-width porch.
