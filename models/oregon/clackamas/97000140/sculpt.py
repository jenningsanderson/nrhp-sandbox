#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 97000140 Johnston, Andrew J. and Anna B., Farmstead, Oregon City -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: Farmstead house: 2st vernacular Queen Anne cross-gabled rectangle 36x43ft shiplap, south front, 2st polygonal SW tower domical spire filigreed finial, Eastlake spindle gable/veranda, tall 1/1 sash, kitchen ell +16x32 woodshed NE (barn/shed/garage separate, not in packet), cedar shingle roof; photos south view tower, south bay, east kitchen porch
# Footprint-rooted on Overture GERS df8e4a35-8717-482b-ba15-910a553b56a8 (queue area 252 m2, height 9.2, floors None, score 77.5); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'df8e4a35-8717-482b-ba15-910a553b56a8','version':1,
  'outline':[[-122.4229195,45.3449456],[-122.4229189,45.3450046],[-122.423054,45.3450053],[-122.4230543,45.3449748],[-122.4231623,45.3449754],[-122.4231627,45.344943],[-122.4232167,45.3449433],[-122.4232177,45.3448423],[-122.4230664,45.3448415],[-122.4230661,45.3448758],[-122.4230337,45.3448756],[-122.423033,45.3449461],[-122.4229195,45.3449456]]},
]
footprints.use(FOOTPRINTS, name='Johnston, Andrew J. and Anna B., Farmstead')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='97000140'; AZ=180; EAVE=6.6; TOTAL=10.2; FLOORS=2
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.38, 0.35, 0.32),trim=(0.95, 0.93, 0.89),accent=(0.3, 0.3, 0.3))
FRONT=front_edge(b,AZ)
cands=[]
for i,(a,c) in enumerate(b.edges()):
 L=math.hypot(c[0]-a[0],c[1]-a[1]); n,_=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
 d=min(abs(eaz-AZ),360-abs(eaz-AZ))
 if d<60 and L>2.5: cands.append((L,i))
if cands: FRONT=max(cands)[1]  # longest segmented-facade edge facing AZ
a,c=b.edges()[FRONT]; NORM,_=b.outward(a,c); _L=math.hypot(c[0]-a[0],c[1]-a[1]); EDGE_DIR=[(c[0]-a[0])/_L,(c[1]-a[1])/_L]; PERP=[-EDGE_DIR[1],EDGE_DIR[0]]
b.walls(EAVE)
b.gable_roof(EAVE,TOTAL,axis=PERP)  # front-facing gable per nomination/photo
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.8,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
tower_corner(b,FRONT,side=-1,size=3.8,h=9.2,roof_h=3.8,octagon=True)  # polygonal SW tower domical spire
porch_front(b,FRONT,0.85,3.1,3.4,5)  # south veranda
bay_front(b,FRONT,2,EAVE,side=0.68,size=3.2)  # south facade bay
pediment_front(b,FRONT,EAVE,TOTAL-0.2,width_frac=0.55,depth=0.8)  # front cross gable spindle peak
chimneys(b,1,TOTAL+0.9)  # chimney count from photo/text, seated on roof
# render1 fix: render1 vs photo: south veranda too shallow; deepened veranda, raised chimney (tower/spire retained)
finish(b,EAVE,TOTAL,evidence='Farmstead house: 2st vernacular Queen Anne cross-gabled rectangle 36x43ft shiplap, south front, 2st polygonal SW tower domical spire filigreed finial, Eastlake spindle gable/veranda, tall 1/1 sash, kitchen ell +16x32 woodshed NE (barn/shed/garage separate, not in packet), cedar shingle roof; photos south view tower, south bay, east kitchen porch',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=35,height_note='eave/total from nomination stories/form + photo, checked vs queue height 9.2')

# independent review (separate agent, did not sculpt tranche 16): two-storey polygonal SW tower with domical spire is the dominant feature; render2 tower was squat. Raised the tower and spire, veranda/bay retained.
