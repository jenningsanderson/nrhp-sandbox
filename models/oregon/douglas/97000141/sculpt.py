#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 97000141 Hamilton, Judge James Watson, House, Roseburg -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 2st+attic Queen Anne hip 3 intersecting gables, bell-cap turret stair tower wrap veranda polygonal bow, shiplap+dark shingle attic/turret; photo west.
# Footprint-rooted on Overture GERS 176bbee4-338a-4fdd-8523-331c9fea42df (queue area 252 m2, height 6.663751125335693, floors None, score 78.2).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'176bbee4-338a-4fdd-8523-331c9fea42df','version':2,
  'outline':[[-123.3433999,43.2064901],[-123.3434744,43.2064026],[-123.343244,43.2062983],[-123.3431695,43.2063858],[-123.3433999,43.2064901]]},
]
footprints.use(FOOTPRINTS, name='Hamilton, Judge James Watson, House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='97000141'; AZ=270; EAVE=7.0; TOTAL=10.5; FLOORS=2
b=B(REF,wall=(0.86, 0.82, 0.74),roof=(0.34, 0.3, 0.27),trim=(0.93, 0.9, 0.84),accent=(0.42, 0.36, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.1,w=1.05,arch=False,storefront=False,win_h=1.6)
tower_corner(b,FRONT,-1,3.6,10.5,4.0,octagon=True)
porch_front(b,FRONT,0.98,2.6,3.4,7)
dormers_front(b,FRONT,1,EAVE,TOTAL)
chimneys(b,1,TOTAL)
# independent review fix: bell-cap turret raised + wrap veranda deepened per west photo/Sec7
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer
finish(b,EAVE,TOTAL,evidence='2st+attic Queen Anne hip 3 intersecting gables, bell-cap turret stair tower wrap veranda polygonal bow, shiplap+dark shingle attic/turret; photo west',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 6.663751125335693')
