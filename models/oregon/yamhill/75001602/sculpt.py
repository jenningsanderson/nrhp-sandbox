#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 75001602 Minthorn, Dr. Henry J., House (Herbert Hoover House), Newberg -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 2st L-plan Minthorn/Hoover house low hip, frieze band, simple architraves, porch inside ell; photo NE.
# Footprint-rooted on Overture GERS e039ddf0-f975-4bac-bb79-a775eed46a0f (queue area 136 m2, height 4.618467330932617, floors None, score 78.3).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'e039ddf0-f975-4bac-bb79-a775eed46a0f','version':2,
  'outline':[[-122.9688936,45.2995647],[-122.9688936,45.2996097],[-122.9687976,45.2996097],[-122.9687976,45.2996907],[-122.9689556,45.2996907],[-122.9689556,45.2995647],[-122.9688936,45.2995647]]},
]
footprints.use(FOOTPRINTS, name='Minthorn, Dr. Henry J., House (Herbert Hoover House)')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='75001602'; AZ=90; EAVE=6.2; TOTAL=8.0; FLOORS=2
b=B(REF,wall=(0.9, 0.88, 0.82),roof=(0.4, 0.37, 0.34),trim=(0.93, 0.9, 0.84),accent=(0.38, 0.35, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.1,w=1.0,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,0.75,2.3,3.1,5)
chimneys(b,2,TOTAL)
# independent review fix: frieze band + ell porch widened per NE photo/Sec7
band(b,EAVE-0.65,EAVE-0.15,'trim',0.16)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer
finish(b,EAVE,TOTAL,evidence='2st L-plan Minthorn/Hoover house low hip, frieze band, simple architraves, porch inside ell; photo NE',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 4.618467330932617')
