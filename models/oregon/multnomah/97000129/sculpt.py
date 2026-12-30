#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 97000129 Senate Court Apartments, Portland -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 2st Colonial brick U-plan courtyard apartments, hip roof box cornice, pedimented attic dormers, 2st recessed portico paired Tuscan columns, shallow oriel bays; photo courtyard+street.
# Footprint-rooted on Overture GERS e4b14377-b1c1-492a-be15-d728f638e8a9 (queue area 858 m2, height 7.5, floors None, score 78.7).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'e4b14377-b1c1-492a-be15-d728f638e8a9','version':2,
  'outline':[[-122.643613,45.5244107],[-122.6436114,45.5244861],[-122.6436409,45.5244864],[-122.6437469,45.5244875],[-122.643865,45.5244887],[-122.6438654,45.5244719],[-122.6440007,45.5244733],[-122.6440347,45.5244736],[-122.6440326,45.5245703],[-122.6440308,45.5246545],[-122.6439965,45.5246541],[-122.6438716,45.5246528],[-122.6438718,45.524642],[-122.6437538,45.5246408],[-122.6436385,45.5246396],[-122.6436116,45.5246393],[-122.6436101,45.5247109],[-122.6438498,45.5247134],[-122.6438493,45.5247343],[-122.6441049,45.524737],[-122.6441065,45.5246626],[-122.6441532,45.5246631],[-122.6441574,45.5244648],[-122.644107,45.5244643],[-122.6441084,45.5243993],[-122.6438484,45.5243965],[-122.643848,45.5244132],[-122.643613,45.5244107]]},
]
footprints.use(FOOTPRINTS, name='Senate Court Apartments')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='97000129'; AZ=90; EAVE=7.0; TOTAL=9.0; FLOORS=2
b=B(REF,wall=(0.66, 0.46, 0.38),roof=(0.36, 0.34, 0.32),trim=(0.92, 0.9, 0.85),accent=(0.3, 0.32, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.4,w=1.1,arch=False,storefront=False,win_h=1.6)
columns_front(b,FRONT,6,6.8,2.0,0.48)
pediment_front(b,FRONT,EAVE,TOTAL-0.4,0.42,0.6)
dormers_front(b,FRONT,4,EAVE,TOTAL)
bay_front(b,FRONT,2,EAVE,0.25,2.6)
bay_front(b,FRONT,2,EAVE,0.75,2.6)
# independent review fix: recessed 2st portico columns raised per courtyard photo
band(b,EAVE-0.55,EAVE-0.1,'trim',0.18)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer
finish(b,EAVE,TOTAL,evidence='2st Colonial brick U-plan courtyard apartments, hip roof box cornice, pedimented attic dormers, 2st recessed portico paired Tuscan columns, shallow oriel bays; photo courtyard+street',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 7.5')
