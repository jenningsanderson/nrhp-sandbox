#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 79002128 Brainard, William E., House, Portland -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: Italianate Villa 2.5st frame 36x40ft +4ft bays, hipped composition roof bracketed eaves, paired 2st slanted front bays, west square bay, roofed front porch deck/railings double doors, central hipped dormers front+west, east outside chimney +2 roof chimneys; colour photo east/north elevations blue-grey siding
# Footprint-rooted on Overture GERS 293646c0-8c30-4e28-8ef1-8ba77e11082b (queue area 177 m2, height 11.5, floors 3, score 77.9); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'293646c0-8c30-4e28-8ef1-8ba77e11082b','version':1,
  'outline':[[-122.60803,45.5172296],[-122.6080296,45.5173521],[-122.6080408,45.5173526],[-122.6080613,45.5173635],[-122.6081841,45.5173641],[-122.6081836,45.5173111],[-122.6081948,45.5173116],[-122.6081943,45.5172744],[-122.6081762,45.5172742],[-122.6081765,45.5172301],[-122.60803,45.5172296]]},
]
footprints.use(FOOTPRINTS, name='Brainard, William E., House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='79002128'; AZ=0; EAVE=7.0; TOTAL=9.6; FLOORS=2
b=B(REF,wall=(0.55, 0.62, 0.66),roof=(0.28, 0.27, 0.26),trim=(0.9, 0.88, 0.82),accent=(0.3, 0.3, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.5,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
bay_front(b,FRONT,2,EAVE,side=0.22,size=4.2)  # left of paired slanted front bays
bay_front(b,FRONT,2,EAVE,side=0.78,size=4.2)  # right of paired slanted front bays
porch_front(b,FRONT,0.5,2.4,3.4,4)  # central roofed front porch between bays
dormers_front(b,FRONT,1,EAVE,TOTAL)  # central front hipped dormer
band(b,6.65,7.0,'trim',0.18)  # bracketed eave frieze
chimneys(b,3,TOTAL+1.1,mat='accent')  # chimney count/placement from photo/text, seated on roof
# render1 fix: render1 vs photo: paired slanted bays/porch too flush, chimneys buried; enlarged bays+porch, raised chimneys
finish(b,EAVE,TOTAL,evidence='Italianate Villa 2.5st frame 36x40ft +4ft bays, hipped composition roof bracketed eaves, paired 2st slanted front bays, west square bay, roofed front porch deck/railings double doors, central hipped dormers front+west, east outside chimney +2 roof chimneys; colour photo east/north elevations blue-grey siding',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=215,height_note='eave/total from nomination stories/form + photo, checked vs queue height 11.5')

# independent review (separate agent, did not sculpt tranche 16): paired two-storey slanted front bays under-read and the three chimneys rendered in pale wall colour; enlarged both bays and made the chimneys dark brick.
