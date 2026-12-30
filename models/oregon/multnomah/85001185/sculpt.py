#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 85001185 Portland Police Block, Portland -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 5st Police Block 95x100ft steel/concrete brick+limestone, south monumental entry rusticated base, 3st shaft arched windows quoins cornice; historic+later photos.
# Footprint-rooted on Overture GERS 8fd27f9e-1bb5-4ff3-a6d3-0eff29105187 (queue area 906 m2, height 29.2, floors 5, score 78.3).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'8fd27f9e-1bb5-4ff3-a6d3-0eff29105187','version':1,
  'outline':[[-122.6732107,45.5207649],[-122.6730677,45.5210271],[-122.6734153,45.5211202],[-122.6735583,45.520858],[-122.6732107,45.5207649]]},
]
footprints.use(FOOTPRINTS, name='Portland Police Block')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='85001185'; AZ=180; EAVE=21.0; TOTAL=22.6; FLOORS=5
b=B(REF,wall=(0.62, 0.44, 0.36),roof=(0.4, 0.38, 0.36),trim=(0.88, 0.84, 0.76),accent=(0.35, 0.32, 0.3))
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
flat_roof2(b,EAVE)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.15,arch=True,storefront=False,win_h=2.0)
band(b,0,4.2,'stone',0.14)
columns_front(b,FRONT,6,7.2,2.2,0.45)
crests(b,FRONT,EAVE,8)
band(b,16.5,17.1,'trim',0.16)
# independent review fix: monumental entry columns enlarged + cornice band per photo/Sec7
band(b,EAVE-0.8,EAVE-0.1,'trim',0.22)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer
finish(b,EAVE,TOTAL,evidence='5st Police Block 95x100ft steel/concrete brick+limestone, south monumental entry rusticated base, 3st shaft arched windows quoins cornice; historic+later photos',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 29.2')
