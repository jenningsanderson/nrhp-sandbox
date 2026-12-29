#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 93001502 Smith, R. S., Motor Company Building, Sandy -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 1st Smith Motor 86.5x75ft Mission curvilinear parapet west half + flat canopy gas bay east, 16ft ceilings, scored concrete; photo north/side.
# Footprint-rooted on Overture GERS 9dbc7ffe-ae15-4083-a1de-d1923335ea17 (queue area 1390 m2, height 5.4, floors None, score 78.3).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_builder import B
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='93001502'; AZ=0; EAVE=5.0; TOTAL=6.2; FLOORS=1
b=B(REF,wall=(0.88, 0.84, 0.76),roof=(0.42, 0.4, 0.38),trim=(0.92, 0.89, 0.82),accent=(0.45, 0.38, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.4,w=1.8,arch=False,storefront=True,win_h=2.2)
pediment_front(b,FRONT,EAVE,TOTAL+1.5,0.62,0.9)
awning_front(b,FRONT,4.0,0.92,2.2)
crests(b,FRONT,EAVE,6)
# independent review fix: held confirmed (1390m2 vs 86.5x75ft, merged mass); Mission curvilinear parapet pediment raised on held model
band(b,EAVE-0.5,EAVE-0.05,'trim',0.18)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer
finish(b,EAVE,TOTAL,evidence='1st Smith Motor 86.5x75ft Mission curvilinear parapet west half + flat canopy gas bay east, 16ft ceilings, scored concrete; photo north/side',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=True,held_reason='HELD footprint 1390m2/64x28m vs 86.5x75ft building (603m2) merges adjacent mass; needs rematch/split',mismatch='footprint-oversize-merged',materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 5.4')
