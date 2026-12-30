#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 82001507 Pickel, Dr. E. B., Rental House, Medford -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 2st L-plan wood Pickel rental, north principal steep gable, wrap hip porch north/west, rear ell, brick cold-store west; photo north.
# Footprint-rooted on Overture GERS 218bc21e-b412-46e5-8396-6e1f21a363c9 (queue area 152 m2, height 5.216259479522705, floors None, score 78.1).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'218bc21e-b412-46e5-8396-6e1f21a363c9','version':3,
  'outline':[[-122.881119,42.3234657],[-122.8811193,42.3235961],[-122.8811342,42.3235961],[-122.881152,42.323596],[-122.881235,42.3235959],[-122.8812349,42.3235511],[-122.8812348,42.3235421],[-122.8812347,42.3235028],[-122.8812766,42.3235027],[-122.8812765,42.3234654],[-122.8812242,42.3234655],[-122.8812086,42.3234655],[-122.881119,42.3234657]]},
]
footprints.use(FOOTPRINTS, name='Pickel, Dr. E. B., Rental House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='82001507'; AZ=0; EAVE=6.4; TOTAL=9.4; FLOORS=2
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.38, 0.35, 0.32),trim=(0.93, 0.9, 0.84),accent=(0.4, 0.35, 0.3))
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
b.gable_roof(EAVE,TOTAL,axis=NORM)
openings(b,FRONT,FLOORS,EAVE,spacing=3.1,w=1.05,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,0.98,2.6,3.2,6)
dormers_front(b,FRONT,1,EAVE,TOTAL)
chimneys(b,1,TOTAL)
# independent review fix: wrap hip porch deepened + north gable pediment per photo
pediment_front(b,FRONT,EAVE,TOTAL-0.4,0.55,0.8)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer; axis=EDGE_DIR) -> axis=NORM)
finish(b,EAVE,TOTAL,evidence='2st L-plan wood Pickel rental, north principal steep gable, wrap hip porch north/west, rear ell, brick cold-store west; photo north',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 5.216259479522705')
