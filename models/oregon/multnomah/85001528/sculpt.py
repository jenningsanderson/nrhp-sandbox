#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 85001528 Eastman-Shaver House, Portland -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 2st L-plan reinforced concrete stucco Mediterranean, red clay tile hip, west porte-cochere, tower at wing juncture, garage court; photo west.
# Footprint-rooted on Overture GERS a71f7ac6-685f-4c5d-83cb-bc37044d52a6 (queue area 556 m2, height 8.1, floors 2, score 78.1).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'a71f7ac6-685f-4c5d-83cb-bc37044d52a6','version':1,
  'outline':[[-122.7051963,45.525738],[-122.7052257,45.5258147],[-122.7053183,45.5257963],[-122.7052857,45.5257088],[-122.7052276,45.5257197],[-122.7052106,45.525675],[-122.705187,45.5256784],[-122.7051607,45.5256094],[-122.7052146,45.5255996],[-122.7052006,45.5255626],[-122.7051439,45.5255735],[-122.7051145,45.5254977],[-122.7048325,45.5255521],[-122.7048666,45.5256395],[-122.7049841,45.5256177],[-122.704998,45.5256537],[-122.7049911,45.5256558],[-122.7050174,45.5257228],[-122.705063,45.5257141],[-122.7050815,45.5257598],[-122.7051963,45.525738]]},
]
footprints.use(FOOTPRINTS, name='Eastman-Shaver House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='85001528'; AZ=270; EAVE=6.8; TOTAL=8.6; FLOORS=2
b=B(REF,wall=(0.88, 0.83, 0.74),roof=(0.62, 0.36, 0.26),trim=(0.92, 0.88, 0.8),accent=(0.45, 0.38, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.3,w=1.1,arch=False,storefront=False,win_h=1.6)
porch_front(b,FRONT,0.62,3.6,4.2,6)
tower_corner(b,FRONT,1,3.2,9.6,2.6)
chimneys(b,2,TOTAL)
# independent review fix: held confirmed (556m2 merges L house/garage/courts); porte-cochere deepened/raised on held model
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer
finish(b,EAVE,TOTAL,evidence='2st L-plan reinforced concrete stucco Mediterranean, red clay tile hip, west porte-cochere, tower at wing juncture, garage court; photo west',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=True,held_reason='HELD footprint 556m2/38x35m merges L house (~7800sqft total) with garage/courts/porte-cochere mass; needs split/rematch',mismatch='footprint-merged-garage-courts',materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 8.1')
