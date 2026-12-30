#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 79002126 Ashley, Mark A. M., House, Portland -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: Georgian Revival 44x31ft at Westover level, appears 3st front / 5st over Summit (footprint incl terraces caveat), white cedar siding/trim, gable roof hip dormer fore-aft, eyebrow windows, symmetrical axial entry, large portico 2 Ionic columns + balcony/widows walk, Ionic pilasters, red brick side chimney; photo rear/left + text front description
# Footprint-rooted on Overture GERS 1ac65031-c5fa-485b-83f3-d5b2744134d6 (queue area 213 m2, height 9.8, floors 3, score 77.8); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'1ac65031-c5fa-485b-83f3-d5b2744134d6','version':1,
  'outline':[[-122.7087262,45.5321213],[-122.7087637,45.5321489],[-122.7087805,45.5321364],[-122.7087862,45.5321363],[-122.7087902,45.532139],[-122.7088309,45.5321004],[-122.7088811,45.5320576],[-122.708834,45.5320329],[-122.7088582,45.5320122],[-122.7087975,45.5319824],[-122.7087788,45.5319935],[-122.7087375,45.5319687],[-122.708628,45.5320638],[-122.7086338,45.5320664],[-122.708645,45.5320568],[-122.7086607,45.5320673],[-122.7086497,45.5320783],[-122.7086732,45.5320926],[-122.7086911,45.5321085],[-122.7087165,45.5321201],[-122.7087262,45.5321213]]},
]
footprints.use(FOOTPRINTS, name='Ashley, Mark A. M., House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='79002126'; AZ=315; EAVE=9.2; TOTAL=11.8; FLOORS=3
b=B(REF,wall=(0.93, 0.91, 0.86),roof=(0.36, 0.34, 0.32),trim=(0.95, 0.93, 0.89),accent=(0.55, 0.3, 0.22))
FRONT=front_edge(b,AZ)
cands=[]
for i,(a,c) in enumerate(b.edges()):
 L=math.hypot(c[0]-a[0],c[1]-a[1]); n,_=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
 d=min(abs(eaz-AZ),360-abs(eaz-AZ))
 if d<60 and L>2.5: cands.append((L,i))
if cands: FRONT=max(cands)[1]  # longest segmented-facade edge facing AZ
a,c=b.edges()[FRONT]; NORM,_=b.outward(a,c); _L=math.hypot(c[0]-a[0],c[1]-a[1]); EDGE_DIR=[(c[0]-a[0])/_L,(c[1]-a[1])/_L]; PERP=[-EDGE_DIR[1],EDGE_DIR[0]]
b.walls(EAVE)
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR)  # side gable, ridge parallel to principal facade
openings(b,FRONT,FLOORS,EAVE,spacing=3.0,w=0.95,arch=False,storefront=False,win_h=1.6,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
columns_front(b,FRONT,2,6.8,depth=3.4,width_frac=0.44,r=0.68)  # two large Ionic portico columns + entablature
balconies_front(b,FRONT,3,EAVE,count=1)  # balcony over portico / widows walk read
dormers_front(b,FRONT,1,EAVE,TOTAL)  # eyebrow/hip dormer pair in front roof plane
band(b,8.85,9.2,'trim',0.18)  # classical cornice
chimneys(b,1,TOTAL+1.8,mat='accent')  # chimney count/placement from photo/text, seated on roof
# render1 fix: render1 vs photo/text: Ionic portico invisible at render scale, brick chimney white/buried; enlarged columns, brick chimney raised
finish(b,EAVE,TOTAL,evidence='Georgian Revival 44x31ft at Westover level, appears 3st front / 5st over Summit (footprint incl terraces caveat), white cedar siding/trim, gable roof hip dormer fore-aft, eyebrow windows, symmetrical axial entry, large portico 2 Ionic columns + balcony/widows walk, Ionic pilasters, red brick side chimney; photo rear/left + text front description',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=260,height_note='eave/total from nomination stories/form + photo, checked vs queue height 9.8')

# independent review (separate agent, did not sculpt tranche 16): massive red-brick side chimney and two 18ft Ionic portico columns under-read, and eyebrow windows were modelled as two dormers; enlarged columns/chimney and reduced to the single axial hip dormer.
