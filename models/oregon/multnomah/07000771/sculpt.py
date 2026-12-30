#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 07000771 Yeon, John, Speculative House, Portland -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 1st Northwest Regional plywood house, rectangular+garage L footprint, hip asphalt roof wide eaves, continuous window bands with louvers below glass, 16ft 8-pane living-room bank to courtyard, plywood panel cladding/fence, attached garage east; photos courtyard, fence/garage, window bands
# Footprint-rooted on Overture GERS 75427ce4-70f4-4849-a550-824e3584b9c6 (queue area 163 m2, height 5.0, floors 1, score 77.9); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'75427ce4-70f4-4849-a550-824e3584b9c6','version':1,
  'outline':[[-122.7076566,45.5769036],[-122.7074512,45.5769031],[-122.7074511,45.5769327],[-122.7073854,45.5769326],[-122.7073851,45.5769972],[-122.7074536,45.5769973],[-122.7074537,45.5769739],[-122.7076562,45.5769744],[-122.7076566,45.5769036]]},
]
footprints.use(FOOTPRINTS, name='Yeon, John, Speculative House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='07000771'; AZ=180; EAVE=3.1; TOTAL=4.6; FLOORS=1
b=B(REF,wall=(0.72, 0.66, 0.56),roof=(0.38, 0.35, 0.32),trim=(0.88, 0.84, 0.76),accent=(0.3, 0.3, 0.3))
FRONT=front_edge(b,AZ)
cands=[]
for i,(a,c) in enumerate(b.edges()):
 L=math.hypot(c[0]-a[0],c[1]-a[1]); n,_=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
 d=min(abs(eaz-AZ),360-abs(eaz-AZ))
 if d<60 and L>2.5: cands.append((L,i))
if cands: FRONT=max(cands)[1]  # longest segmented-facade edge facing AZ
a,c=b.edges()[FRONT]; NORM,_=b.outward(a,c); _L=math.hypot(c[0]-a[0],c[1]-a[1]); EDGE_DIR=[(c[0]-a[0])/_L,(c[1]-a[1])/_L]; PERP=[-EDGE_DIR[1],EDGE_DIR[0]]
b.walls(EAVE)
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR,hip=True)  # hipped roof per nomination/photo
openings(b,FRONT,FLOORS,EAVE,spacing=2.4,w=1.35,arch=False,storefront=False,win_h=1.7,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
band(b,2.85,3.15,'trim',0.2)  # wide hip eave/fascia line
bay_front(b,FRONT,1,EAVE,side=0.42,size=6.2)  # 16ft living-room window bank to courtyard
porch_front(b,FRONT,0.3,1.6,2.8,2)  # courtyard entry recess
chimneys(b,1,TOTAL+0.8)  # chimney count/placement from photo/text, seated on roof
# render1 fix: render1 vs photo: courtyard window bank too small; enlarged bank, raised chimney
finish(b,EAVE,TOTAL,evidence='1st Northwest Regional plywood house, rectangular+garage L footprint, hip asphalt roof wide eaves, continuous window bands with louvers below glass, 16ft 8-pane living-room bank to courtyard, plywood panel cladding/fence, attached garage east; photos courtyard, fence/garage, window bands',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=35,height_note='eave/total from nomination stories/form + photo, checked vs queue height 5.0')

# independent review (separate agent, did not sculpt tranche 16): hip roof was too steep/tall for the low Northwest Regional house in the photo; lowered the ridge from 5.2m to 4.6m over the 3.1m eave.
