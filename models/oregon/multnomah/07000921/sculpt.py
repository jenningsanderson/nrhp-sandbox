#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 07000921 Olson, Charles and Fae, House, Gresham -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: Flat-Roofed Contemporary Modern 1st over daylight basement, 3 levels conforming to slope, strong horizontal roofline 20ft, centre butterfly roof + lower outer roofs, 16ft window, corner windows, elevated porches iron railings, brick/wood, greenhouse addition; photos front, elevated porch side, rear wing
# Footprint-rooted on Overture GERS 38d7318b-63df-437c-a1ff-481f005931f4 (queue area 315 m2, height 6.2, floors None, score 77.9); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'38d7318b-63df-437c-a1ff-481f005931f4','version':1,
  'outline':[[-122.4336671,45.4916066],[-122.433702,45.4916591],[-122.4339218,45.4915838],[-122.4338459,45.4914746],[-122.4337842,45.4914955],[-122.4337965,45.4915125],[-122.4337078,45.4915424],[-122.4336607,45.4914752],[-122.4336684,45.4914723],[-122.4336458,45.4914384],[-122.4335648,45.4914661],[-122.4336509,45.4915911],[-122.4336394,45.4915954],[-122.4336516,45.4916116],[-122.4336671,45.4916066]]},
]
footprints.use(FOOTPRINTS, name='Olson, Charles and Fae, House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='07000921'; AZ=315; EAVE=5.6; TOTAL=6.6; FLOORS=2
b=B(REF,wall=(0.58, 0.52, 0.44),roof=(0.36, 0.34, 0.32),trim=(0.85, 0.82, 0.74),accent=(0.3, 0.3, 0.3))
FRONT=front_edge(b,AZ)
cands=[]
for i,(a,c) in enumerate(b.edges()):
 L=math.hypot(c[0]-a[0],c[1]-a[1]); n,_=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
 d=min(abs(eaz-AZ),360-abs(eaz-AZ))
 if d<60 and L>2.5: cands.append((L,i))
if cands: FRONT=max(cands)[1]  # longest segmented-facade edge facing AZ
a,c=b.edges()[FRONT]; NORM,_=b.outward(a,c); _L=math.hypot(c[0]-a[0],c[1]-a[1]); EDGE_DIR=[(c[0]-a[0])/_L,(c[1]-a[1])/_L]; PERP=[-EDGE_DIR[1],EDGE_DIR[0]]
b.walls(EAVE)
flat_roof2(b,EAVE)  # flat/parapet roof per nomination/photo
openings(b,FRONT,FLOORS,EAVE,spacing=4.2,w=1.7,arch=False,storefront=False,win_h=1.6,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
balconies_front(b,FRONT,2,EAVE,count=2)  # elevated porches with railings
porch_front(b,FRONT,0.6,2.2,3.5,4)  # covered entry/terrace under horizontal roofline
band(b,5.25,5.65,'trim',0.22)  # strong horizontal fascia/roofline
bay_front(b,FRONT,1,EAVE,side=0.5,size=7.0)  # wide centre window bay
chimneys(b,1,TOTAL)  # chimney count/placement from photo/text, seated on roof
# render1 fix: render1 vs photo: window grid too coarse, terrace porch small; refined spacing, widened porch
finish(b,EAVE,TOTAL,evidence='Flat-Roofed Contemporary Modern 1st over daylight basement, 3 levels conforming to slope, strong horizontal roofline 20ft, centre butterfly roof + lower outer roofs, 16ft window, corner windows, elevated porches iron railings, brick/wood, greenhouse addition; photos front, elevated porch side, rear wing',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=260,height_note='eave/total from nomination stories/form + photo, checked vs queue height 6.2')

# independent review (separate agent, did not sculpt tranche 16): flat slab and regular window grid missed the strong horizontal roofline, 16ft window bank and glass walls; widened openings into glass bands, enlarged the centre window bay and narrowed the entry terrace.
