#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 90000291 Irving Street Bowman Apartments, Portland -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 3st Mediterranean Bowman/Alhambra poured concrete, north projecting wings garden court, steep cement-tile hips cross gables, arched multi-pane windows porticos; photo north.
# Footprint-rooted on Overture GERS d3e381e5-8b6a-4e6f-8093-bb5d43873b3f (queue area 612 m2, height 7.830149173736572, floors 2, score 78.1).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'d3e381e5-8b6a-4e6f-8093-bb5d43873b3f','version':2,
  'outline':[[-122.6925638,45.5276479],[-122.6927645,45.5276442],[-122.6927626,45.5275936],[-122.6927322,45.5275942],[-122.6927316,45.5275763],[-122.6928407,45.5275743],[-122.6928414,45.5275911],[-122.6928172,45.5275916],[-122.6928193,45.5276451],[-122.6930167,45.5276415],[-122.6930106,45.5274809],[-122.6929666,45.5274818],[-122.6929662,45.5274712],[-122.692823,45.5274738],[-122.6928234,45.5274844],[-122.69274,45.527486],[-122.6927396,45.527475],[-122.692607,45.5274775],[-122.6926074,45.5274881],[-122.6925577,45.527489],[-122.6925638,45.5276479]]},
]
footprints.use(FOOTPRINTS, name='Irving Street Bowman Apartments')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='90000291'; AZ=0; EAVE=9.0; TOTAL=14.2; FLOORS=3
b=B(REF,wall=(0.88, 0.84, 0.76),roof=(0.6, 0.38, 0.28),trim=(0.92, 0.89, 0.82),accent=(0.42, 0.36, 0.3))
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
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR,hip=True)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.1,arch=True,storefront=False,win_h=1.7)
porch_front(b,FRONT,0.7,2.4,3.6,5)
bay_front(b,FRONT,3,EAVE,0.75,2.8)
chimneys(b,2,TOTAL)
# independent review fix: steep tile hip raised (TOTAL 13.2->14.2) + portico porch widened per north photo
pediment_front(b,FRONT,EAVE,TOTAL-1.2,0.5,0.8)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer; TOTAL=12.0 -> TOTAL=13.2
finish(b,EAVE,TOTAL,evidence='3st Mediterranean Bowman/Alhambra poured concrete, north projecting wings garden court, steep cement-tile hips cross gables, arched multi-pane windows porticos; photo north',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 7.830149173736572')
