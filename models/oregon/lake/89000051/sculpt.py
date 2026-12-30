#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 89000051 Watson, John N. and Cornelia, House, Lakeview -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 1st 32x48ft Watson cottage truncated hip false monitor, east gable pavilion beveled bay offset, wrap porch gablet scroll brackets, corbelled chimneys; photo east.
# Footprint-rooted on Overture GERS 6dc49b39-187e-4055-8088-a7fbf21337c9 (queue area 172 m2, height 5.63252592086792, floors None, score 78.1).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'6dc49b39-187e-4055-8088-a7fbf21337c9','version':4,
  'outline':[[-120.3486592,42.1897422],[-120.3487289,42.1897425],[-120.3487296,42.1896551],[-120.3487039,42.189655],[-120.3487042,42.1896172],[-120.348518,42.1896164],[-120.3485174,42.1896939],[-120.3486595,42.1896945],[-120.3486592,42.1897422]]},
]
footprints.use(FOOTPRINTS, name='Watson, John N. and Cornelia, House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='89000051'; AZ=90; EAVE=4.0; TOTAL=7.0; FLOORS=1
b=B(REF,wall=(0.86, 0.8, 0.7),roof=(0.38, 0.34, 0.3),trim=(0.93, 0.9, 0.84),accent=(0.45, 0.36, 0.28))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.0,w=1.05,arch=False,storefront=False,win_h=1.55)
bay_front(b,FRONT,1,EAVE,0.65,2.9)
porch_front(b,FRONT,0.88,2.5,3.0,6)
pediment_front(b,FRONT,EAVE,TOTAL-0.2,0.62,0.9)
chimneys(b,2,TOTAL)
# independent review fix: wrap porch deepened + gablet pediment enlarged per east photo
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer; TOTAL=6.2 -> TOTAL=7.0
finish(b,EAVE,TOTAL,evidence='1st 32x48ft Watson cottage truncated hip false monitor, east gable pavilion beveled bay offset, wrap porch gablet scroll brackets, corbelled chimneys; photo east',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 5.63252592086792')
