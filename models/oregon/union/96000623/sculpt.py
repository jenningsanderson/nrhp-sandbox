#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 96000623 Roesch Building, La Grande -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 7st Roesch brick/concrete frame, ground 14ft +12ft stories, tripartite street facades, parapet, retail storefronts; photo NW/SW.
# Footprint-rooted on Overture GERS db4e0acd-d414-48da-970c-c54b34443dc0 (queue area 784 m2, height None, floors 7, score 78.4).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'db4e0acd-d414-48da-970c-c54b34443dc0','version':1,
  'outline':[[-118.0927413,45.3268112],[-118.0928718,45.3268895],[-118.0931628,45.3266496],[-118.092837,45.3264542],[-118.092709,45.3265598],[-118.0929043,45.3266768],[-118.0927413,45.3268112]]},
]
footprints.use(FOOTPRINTS, name='Roesch Building')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='96000623'; AZ=315; EAVE=25.0; TOTAL=26.2; FLOORS=7
b=B(REF,wall=(0.6, 0.42, 0.34),roof=(0.4, 0.38, 0.36),trim=(0.85, 0.8, 0.72),accent=(0.35, 0.32, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.1,arch=False,storefront=True,win_h=1.7)
band(b,4.3,4.7,'trim',0.15)
crests(b,FRONT,EAVE,8)
# independent review fix: retail storefront awning + parapet band per NW/SW photo
awning_front(b,FRONT,4.3,0.94,1.8)
band(b,EAVE-0.7,EAVE-0.1,'trim',0.2)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer
finish(b,EAVE,TOTAL,evidence='7st Roesch brick/concrete frame, ground 14ft +12ft stories, tripartite street facades, parapet, retail storefronts; photo NW/SW',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height None')
