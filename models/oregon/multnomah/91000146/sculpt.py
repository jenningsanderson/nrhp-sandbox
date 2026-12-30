#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91000146 Johnson, C. D., House, Portland -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 2.5st Colonial Revival near-square 41x43ft weatherboard, gambrel roof bellcast eaves modillion cornice, north symmetrical entry facade broken pediment over portico, Tuscan columns square architrave porch+balustrade, corner pilasters, dormers; photos north front, south/west, west gambrel
# Footprint-rooted on Overture GERS 53990bc7-69c8-4590-968b-274d13d37d6b (queue area 211 m2, height 9.0, floors 3, score 77.4); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'53990bc7-69c8-4590-968b-274d13d37d6b','version':1,
  'outline':[[-122.7042973,45.5295484],[-122.7042976,45.5295562],[-122.7043365,45.5295545],[-122.7043349,45.5295477],[-122.7044058,45.5295443],[-122.7043946,45.5294006],[-122.7043251,45.5294039],[-122.7043271,45.5294186],[-122.7042506,45.529421],[-122.7042514,45.5294426],[-122.7042125,45.5294443],[-122.7042208,45.5295518],[-122.7042973,45.5295484]]},
]
footprints.use(FOOTPRINTS, name='Johnson, C. D., House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='91000146'; AZ=0; EAVE=6.6; TOTAL=10.0; FLOORS=2
b=B(REF,wall=(0.78, 0.74, 0.68),roof=(0.4, 0.37, 0.34),trim=(0.94, 0.92, 0.88),accent=(0.3, 0.3, 0.3))
FRONT=front_edge(b,AZ)
cands=[]
for i,(a,c) in enumerate(b.edges()):
 L=math.hypot(c[0]-a[0],c[1]-a[1]); n,_=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
 d=min(abs(eaz-AZ),360-abs(eaz-AZ))
 if d<60 and L>2.5: cands.append((L,i))
if cands: FRONT=max(cands)[1]  # longest segmented-facade edge facing AZ
a,c=b.edges()[FRONT]; NORM,_=b.outward(a,c); _L=math.hypot(c[0]-a[0],c[1]-a[1]); EDGE_DIR=[(c[0]-a[0])/_L,(c[1]-a[1])/_L]; PERP=[-EDGE_DIR[1],EDGE_DIR[0]]
b.walls(EAVE)
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR)  # gambrel approximated steep gable + dormers (labelled)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.6,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
columns_front(b,FRONT,2,3.8,depth=3.0,width_frac=0.42,r=0.48)  # Tuscan entry columns
pediment_front(b,FRONT,3.7,5.2,width_frac=0.42,depth=2.4)  # broken pediment over portico
balconies_front(b,FRONT,2,EAVE,count=1)  # porch balustrade above entry
dormers_front(b,FRONT,2,EAVE,TOTAL)  # gambrel dormers
band(b,6.25,6.6,'trim',0.2)  # modillion cornice
chimneys(b,1,TOTAL+0.9)  # chimney count from photo/text, seated on roof
# render1 fix: render1 vs photo: entry portico too shallow; deepened Tuscan columns, raised chimney
finish(b,EAVE,TOTAL,evidence='2.5st Colonial Revival near-square 41x43ft weatherboard, gambrel roof bellcast eaves modillion cornice, north symmetrical entry facade broken pediment over portico, Tuscan columns square architrave porch+balustrade, corner pilasters, dormers; photos north front, south/west, west gambrel',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=215,height_note='eave/total from nomination stories/form + photo, checked vs queue height 9.0')

# independent review (separate agent, did not sculpt tranche 16): gambrel roof with bellcast eaves read as a plain steep gable and the broken-pediment portico was tiny; lowered the ridge toward the gambrel profile and deepened the portico pediment/columns (gambrel approximation remains labelled in the script).
