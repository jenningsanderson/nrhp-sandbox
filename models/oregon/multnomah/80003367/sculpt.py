#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80003367 Hexter, Levi, House, Portland -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 2.5st Queen Anne wood frame 36x54ft daylight basement, steep hip composition roof front hip dormer, gable-capped projections, fishscale/weatherboard textures, front porch gable sunburst, 2-storey porch brackets, 3 corbeled chimneys; photos north front, east, south, porch detail
# Footprint-rooted on Overture GERS e253f731-47ce-45da-b188-0cd2f07a8c68 (queue area 214 m2, height 7.9, floors 2, score 77.7); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'e253f731-47ce-45da-b188-0cd2f07a8c68','version':1,
  'outline':[[-122.6987431,45.5212137],[-122.6988211,45.5212134],[-122.6988208,45.5211748],[-122.6988921,45.5211745],[-122.698892,45.5211653],[-122.6989087,45.5211653],[-122.6989083,45.5211101],[-122.698922,45.52111],[-122.6989216,45.5210586],[-122.6988976,45.5210587],[-122.6988973,45.5210169],[-122.6987954,45.5210173],[-122.6987957,45.5210585],[-122.6987781,45.5210586],[-122.6987783,45.5210798],[-122.6987577,45.5210798],[-122.6987581,45.5211307],[-122.698777,45.5211306],[-122.6987772,45.5211562],[-122.6987426,45.5211563],[-122.6987431,45.5212137]]},
]
footprints.use(FOOTPRINTS, name='Hexter, Levi, House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='80003367'; AZ=0; EAVE=7.4; TOTAL=11.4; FLOORS=2
b=B(REF,wall=(0.58, 0.52, 0.44),roof=(0.36, 0.33, 0.3),trim=(0.88, 0.84, 0.76),accent=(0.3, 0.3, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.7,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
porch_front(b,FRONT,0.88,3.2,3.7,5)  # front porch with gable
pediment_front(b,FRONT,3.7,5.4,width_frac=0.6,depth=3.4)  # porch gable sunburst read
balconies_front(b,FRONT,2,EAVE,count=1)  # upper porch level
dormers_front(b,FRONT,1,EAVE,TOTAL)  # front hip dormer
bay_front(b,FRONT,2,EAVE,side=0.22,size=3.8)  # wide front window bay
chimneys(b,3,TOTAL+0.9)  # chimney count/placement from photo/text, seated on roof
# render1 fix: render1 vs photo: front porch/gable too small; widened/deepened porch + porch gable, raised chimneys
finish(b,EAVE,TOTAL,evidence='2.5st Queen Anne wood frame 36x54ft daylight basement, steep hip composition roof front hip dormer, gable-capped projections, fishscale/weatherboard textures, front porch gable sunburst, 2-storey porch brackets, 3 corbeled chimneys; photos north front, east, south, porch detail',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=215,height_note='eave/total from nomination stories/form + photo, checked vs queue height 7.9')

# independent review (separate agent, did not sculpt tranche 16): steep-pitched hip and gable-capped front porch read low/flat; raised the ridge, deepened the porch gable and enlarged the front window bay.
