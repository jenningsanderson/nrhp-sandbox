#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 90000292 Gaston--Strong House, Portland -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 2.5st Stick/Arts&Crafts rectangular 67x35ft two facades King/Main, steep cross gables apex trusses bracketed eaves, stickwork multi-texture shingle/board cladding, semi-hex oriel + 1/2st full bays, tall narrow 6/1 + casements, sleeping porch diagonal braces; photos King facade, bay/oriel, entry
# Footprint-rooted on Overture GERS 7edc966d-5791-4da0-95e0-576cf48e68a9 (queue area 202 m2, height 8.622136116027832, floors 2, score 77.6); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'7edc966d-5791-4da0-95e0-576cf48e68a9','version':2,
  'outline':[[-122.6950532,45.5199964],[-122.6950545,45.5200975],[-122.6951111,45.5200971],[-122.6951109,45.5200852],[-122.6952916,45.5200841],[-122.6952905,45.5199945],[-122.6951741,45.5199953],[-122.695174,45.5199898],[-122.6951674,45.5199898],[-122.6951673,45.5199857],[-122.6951514,45.5199754],[-122.6951223,45.5199759],[-122.6951067,45.5199869],[-122.695085,45.519987],[-122.6950851,45.5199916],[-122.6950678,45.5199917],[-122.6950678,45.5199963],[-122.6950532,45.5199964]]},
]
footprints.use(FOOTPRINTS, name='Gaston--Strong House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='90000292'; AZ=270; EAVE=6.8; TOTAL=10.6; FLOORS=2
b=B(REF,wall=(0.62, 0.55, 0.46),roof=(0.4, 0.36, 0.32),trim=(0.88, 0.84, 0.76),accent=(0.3, 0.3, 0.3))
FRONT=front_edge(b,AZ)
cands=[]
for i,(a,c) in enumerate(b.edges()):
 L=math.hypot(c[0]-a[0],c[1]-a[1]); n,_=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
 d=min(abs(eaz-AZ),360-abs(eaz-AZ))
 if d<60 and L>2.5: cands.append((L,i))
if cands: FRONT=max(cands)[1]  # longest segmented-facade edge facing AZ
a,c=b.edges()[FRONT]; NORM,_=b.outward(a,c); _L=math.hypot(c[0]-a[0],c[1]-a[1]); EDGE_DIR=[(c[0]-a[0])/_L,(c[1]-a[1])/_L]; PERP=[-EDGE_DIR[1],EDGE_DIR[0]]
b.walls(EAVE)
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR)  # front-facing gable per nomination/photo
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=0.85,arch=False,storefront=False,win_h=1.7,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
pediment_front(b,FRONT,EAVE,TOTAL-0.1,width_frac=0.6,depth=0.9)  # steep front cross gable
bay_front(b,FRONT,2,EAVE,side=0.28,size=4.6)  # semi-hexagonal full bay
bay_front(b,FRONT,2,EAVE,side=0.74,size=3.4)  # oriel/full bay
porch_front(b,FRONT,0.42,2.6,3.3,3)  # entry porch
chimneys(b,2,TOTAL+0.9)  # chimney count from photo/text, seated on roof
# render1 fix: render1 vs photo: cross-gable roof fan twisted over long footprint; ridge rebuilt along long axis, bay enlarged, chimneys raised
dormers_front(b,FRONT,2,EAVE,TOTAL)  # independent review: front roof dormers in photo
finish(b,EAVE,TOTAL,evidence='2.5st Stick/Arts&Crafts rectangular 67x35ft two facades King/Main, steep cross gables apex trusses bracketed eaves, stickwork multi-texture shingle/board cladding, semi-hex oriel + 1/2st full bays, tall narrow 6/1 + casements, sleeping porch diagonal braces; photos King facade, bay/oriel, entry',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=305,height_note='eave/total from nomination stories/form + photo, checked vs queue height 8.622136116027832')

# independent review (separate agent, did not sculpt tranche 16): steep cross gables with dormer and semi-hexagonal/oriel bays under-read; added the front dormer pair and enlarged both bays and the entry porch.
