#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 07000360 Potter, Wallace and Glenn, House, Eugene -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 2st Tudor Revival L-plan brick ground/stucco half-timber upper, steep intersecting gables, projecting bays, leaded windows; SUBSTITUTE Commons photo (nomination Photos not digitized) viewed.
# Footprint-rooted on Overture GERS f08132ea-41a5-42d2-99a1-20d9064a252a (queue area 225 m2, height 5.492988586425781, floors None, score 78.6).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'f08132ea-41a5-42d2-99a1-20d9064a252a','version':2,
  'outline':[[-123.1163359,44.0655672],[-123.1163896,44.0655681],[-123.1163907,44.0655347],[-123.1164126,44.0655351],[-123.1164137,44.0655016],[-123.1164481,44.0655022],[-123.1164501,44.0654426],[-123.1163752,44.0654413],[-123.1163746,44.0654569],[-123.1162433,44.0654546],[-123.1162427,44.0654721],[-123.1162335,44.0654719],[-123.1162329,44.0654885],[-123.1162246,44.0654884],[-123.1162208,44.0656011],[-123.1162843,44.0656022],[-123.1162852,44.0655756],[-123.1163356,44.0655765],[-123.1163359,44.0655672]]},
]
footprints.use(FOOTPRINTS, name='Potter, Wallace and Glenn, House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='07000360'; AZ=0; EAVE=6.0; TOTAL=9.8; FLOORS=2
b=B(REF,wall=(0.6, 0.4, 0.32),roof=(0.34, 0.32, 0.3),trim=(0.92, 0.9, 0.85),accent=(0.3, 0.26, 0.22))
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
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR)
openings(b,FRONT,FLOORS,EAVE,spacing=3.0,w=1.05,arch=False,storefront=False,win_h=1.55)
bay_front(b,FRONT,2,EAVE,0.7,3.4)
chimneys(b,2,TOTAL)
dormers_front(b,FRONT,1,EAVE,TOTAL)
band(b,3.1,EAVE,'trim',0.05)  # stucco/half-timber upper storey over brick ground (substitute photo)
# independent review fix: steep Tudor front gable pediment added + projecting bay enlarged per substitute Commons photo
pediment_front(b,FRONT,EAVE,TOTAL-0.3,0.55,0.9)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer; band(b,3.1,EAVE,'trim',0.05)  # stucco/half-timber upper storey over brick ground (substitute photo)
finish(b,EAVE,TOTAL,evidence='2st Tudor Revival L-plan brick ground/stucco half-timber upper, steep intersecting gables, projecting bays, leaded windows; SUBSTITUTE Commons photo (nomination Photos not digitized) viewed',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch='substitute-photo',materials=[{'kind': 'nominationText', 'cache': 'conflation/oregon/cache/07000360-Text.pdf'}, {'kind': 'substitutePhoto', 'label': 'SUBSTITUTE Wikimedia Commons 2011 photo; nomination Photos PDF not digitized', 'cache': 'conflation/oregon/cache/07000360-substitute-commons.jpg', 'url': 'https://en.wikipedia.org/wiki/Wallace_and_Glenn_Potter_House'}],az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 5.492988586425781')
