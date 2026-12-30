#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 83004166 Curry, Nathaniel, House, Roseburg -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 2st Queen Anne main 60ft front x77.5ft longest +54x40ft 1st north addition, encircling veranda 10ft 3 sides turned posts, hip roof low gables all elevations, square corner bay pyramidal roof turret-like, channel siding shingle belt, 1/1 sash, tall brick chimney; photos front/side veranda, corner bay, addition
# Footprint-rooted on Overture GERS 7320e3cd-70c1-4299-b26e-f6e4aac85744 (queue area 1997 m2, height 5.165261268615723, floors None, score 77.6); shape/orientation/size from queue geometry, form/materials/features from nomination.
# HELD: HELD footprint 1997m2/69x56m vs house+veranda+addition ~570m2; polygon merges farmyard/adjacent masses, needs rematch/split
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'7320e3cd-70c1-4299-b26e-f6e4aac85744','version':2,
  'outline':[[-123.4321689,43.2642961],[-123.4323567,43.2642375],[-123.4322888,43.2640559],[-123.4323781,43.2640266],[-123.4323084,43.263882],[-123.4320509,43.2639524],[-123.4320831,43.2639992],[-123.4319919,43.2640227],[-123.4319651,43.2639836],[-123.4315271,43.264091],[-123.4315896,43.2642336],[-123.4316539,43.2642141],[-123.4316915,43.2642766],[-123.431788,43.2642531],[-123.4318739,43.2643899],[-123.4320616,43.2643391],[-123.4319812,43.2641985],[-123.4320992,43.2641672],[-123.4321689,43.2642961]]},
]
footprints.use(FOOTPRINTS, name='Curry, Nathaniel, House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='83004166'; AZ=180; EAVE=6.8; TOTAL=11.2; FLOORS=2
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.5,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
porch_front(b,FRONT,0.98,4.0,3.6,10)  # encircling veranda front run
tower_corner(b,FRONT,side=1,size=4.4,h=7.4,roof_h=2.6)  # square corner bay pyramidal roof
dormers_front(b,FRONT,3,EAVE,TOTAL)  # low front gables projecting from hip
chimneys(b,2,TOTAL+1.0)  # chimney count from photo/text, seated on roof
# render1 fix: render1 vs photo (held footprint): hip too flat over merged polygon, veranda shallow; steepened roof, deepened veranda, raised chimneys
finish(b,EAVE,TOTAL,evidence='2st Queen Anne main 60ft front x77.5ft longest +54x40ft 1st north addition, encircling veranda 10ft 3 sides turned posts, hip roof low gables all elevations, square corner bay pyramidal roof turret-like, channel siding shingle belt, 1/1 sash, tall brick chimney; photos front/side veranda, corner bay, addition',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=True,held_reason='HELD footprint 1997m2/69x56m vs house+veranda+addition ~570m2; polygon merges farmyard/adjacent masses, needs rematch/split',mismatch='footprint-oversize-merged',materials=None,az=35,height_note='eave/total from nomination stories/form + photo, checked vs queue height 5.165261268615723')

# independent review (separate agent, did not sculpt tranche 16): HELD confirmed: 1,997m2/69x56m merged polygon vs main 60x30ft + veranda + 54x40ft addition in Section 7; render is a farmyard-scale slab unlike the photo. Low hip gables modelled as three; still held for rematch/split.
