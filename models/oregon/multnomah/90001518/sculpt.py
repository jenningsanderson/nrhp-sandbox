#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 90001518 Wheeler, James E., House, Portland -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 2.5st Colonial Revival weatherboard rectangular + south rear wing, side gable dormers (3 east round-arch), east formal facade central Doric portico pediment fanlight, Palladian stair window, pedimented gable ends, dentil entablature, north side porch full length, 2 chimneys; photos east front, north porch/gable, west/south
# Footprint-rooted on Overture GERS 523ff2c4-751d-48bc-ad92-4376fd3ab95f (queue area 228 m2, height 5.879735946655273, floors 1, score 77.8); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'523ff2c4-751d-48bc-ad92-4376fd3ab95f','version':2,
  'outline':[[-122.6955242,45.5086781],[-122.6954711,45.5088117],[-122.6955852,45.5088464],[-122.6956171,45.5087665],[-122.6956624,45.5087807],[-122.6956823,45.508742],[-122.6957018,45.508743],[-122.6957089,45.5087265],[-122.6957265,45.5087289],[-122.6957446,45.5086943],[-122.6957131,45.5086854],[-122.6957167,45.5086771],[-122.6956304,45.5086582],[-122.695605,45.5087039],[-122.6955242,45.5086781]]},
]
footprints.use(FOOTPRINTS, name='Wheeler, James E., House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='90001518'; AZ=90; EAVE=6.8; TOTAL=9.6; FLOORS=2
b=B(REF,wall=(0.88, 0.84, 0.76),roof=(0.36, 0.34, 0.32),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.28, 0.26))
FRONT=front_edge(b,AZ)
cands=[]
for i,(a,c) in enumerate(b.edges()):
 L=math.hypot(c[0]-a[0],c[1]-a[1]); n,_=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
 d=min(abs(eaz-AZ),360-abs(eaz-AZ))
 if d<60 and L>2.5: cands.append((L,i))
if cands: FRONT=max(cands)[1]  # longest segmented-facade edge facing AZ
a,c=b.edges()[FRONT]; NORM,_=b.outward(a,c); _L=math.hypot(c[0]-a[0],c[1]-a[1]); EDGE_DIR=[(c[0]-a[0])/_L,(c[1]-a[1])/_L]; PERP=[-EDGE_DIR[1],EDGE_DIR[0]]
b.walls(EAVE)
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR)  # independent review: documented side-facing gable (was hip in render2) facade
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.6,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
columns_front(b,FRONT,2,3.7,depth=2.5,width_frac=0.36,r=0.4)  # Doric entrance portico
pediment_front(b,FRONT,3.6,4.7,width_frac=0.3,depth=1.9)  # portico pediment
dormers_front(b,FRONT,3,EAVE,TOTAL)  # three classical east dormers
band(b,6.45,6.8,'trim',0.16)  # dentil entablature
chimneys(b,2,TOTAL+0.9)  # chimney count/placement from photo/text, seated on roof
# render1 fix: render1 vs photo: side-gable roof notched over irregular footprint, portico hidden; roof rebuilt on principal axis, portico enlarged, chimneys raised
finish(b,EAVE,TOTAL,evidence='2.5st Colonial Revival weatherboard rectangular + south rear wing, side gable dormers (3 east round-arch), east formal facade central Doric portico pediment fanlight, Palladian stair window, pedimented gable ends, dentil entablature, north side porch full length, 2 chimneys; photos east front, north porch/gable, west/south',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=125,height_note='eave/total from nomination stories/form + photo, checked vs queue height 5.879735946655273')

# independent review (separate agent, did not sculpt tranche 16): Section 7/photo: side-facing gable roof with gable dormers; render2 substituted a hip mass. Rebuilt as the documented side gable, dormers/portico retained.
