#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 07000367 Swetland Building, Portland -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 7st Swetland steel-frame brick Commercial, west 100ft facade 8 bays paired/single, string courses, sheet-metal cornice, ground storefronts; photo west/south.
# Footprint-rooted on Overture GERS 9a180551-e598-4dde-b49d-41aa9ce68268 (queue area 457 m2, height None, floors 7, score 78.1).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'9a180551-e598-4dde-b49d-41aa9ce68268','version':1,
  'outline':[[-122.6767263,45.5197168],[-122.6765883,45.5199724],[-122.6767685,45.5200202],[-122.6769066,45.5197646],[-122.6767263,45.5197168]]},
]
footprints.use(FOOTPRINTS, name='Swetland Building')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='07000367'; AZ=270; EAVE=24.0; TOTAL=25.2; FLOORS=7
b=B(REF,wall=(0.66, 0.5, 0.4),roof=(0.4, 0.38, 0.36),trim=(0.88, 0.84, 0.76),accent=(0.35, 0.32, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.1,w=1.15,arch=False,storefront=True,win_h=1.7)
band(b,4.6,5.0,'trim',0.15)
crests(b,FRONT,EAVE,8)
awning_front(b,FRONT,4.2,0.96,2.1)
# independent review fix: sheet-metal cornice band + wider storefront awning per west photo
band(b,EAVE-0.7,EAVE-0.1,'trim',0.22)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer
finish(b,EAVE,TOTAL,evidence='7st Swetland steel-frame brick Commercial, west 100ft facade 8 bays paired/single, string courses, sheet-metal cornice, ground storefronts; photo west/south',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height None')
