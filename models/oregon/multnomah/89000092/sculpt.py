#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 89000092 Fisher, Thaddeus, House, Portland -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 2.5st Queen Anne asymmetrical weatherboard brick foundation, intersecting cross gables patterned shingles, NE 3st rectangular tower bellcast pyramidal roof finial oval window, SE wraparound porch turned columns fan brackets, 2nd porch over east entry hip+pediment spindlework, fishscale/imbricated shingle bands, 3 chimneys; photos NE tower, east elevation
# Footprint-rooted on Overture GERS 5c005562-ddde-4b1b-a385-19a8fea11ec8 (queue area 161 m2, height 11.6, floors 3, score 77.4); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'5c005562-ddde-4b1b-a385-19a8fea11ec8','version':1,
  'outline':[[-122.6313896,45.5161231],[-122.6312829,45.5161228],[-122.6312827,45.5161511],[-122.6311618,45.5161508],[-122.6311614,45.5162191],[-122.631389,45.5162198],[-122.6313896,45.5161231]]},
]
footprints.use(FOOTPRINTS, name='Fisher, Thaddeus, House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='89000092'; AZ=90; EAVE=7.0; TOTAL=10.8; FLOORS=2
b=B(REF,wall=(0.66, 0.58, 0.48),roof=(0.36, 0.33, 0.3),trim=(0.9, 0.87, 0.8),accent=(0.3, 0.3, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.5,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
tower_corner(b,FRONT,side=1,size=4.2,h=10.6,roof_h=3.6)  # NE rectangular tower bellcast pyramidal roof
porch_front(b,FRONT,0.9,3.3,3.5,6)  # wraparound porch turned columns
balconies_front(b,FRONT,2,EAVE,count=1)  # second-floor entry porch spindlework
pediment_front(b,FRONT,EAVE,TOTAL-0.2,width_frac=0.55,depth=0.8)  # front cross gable
band(b,6.4,7.0,'accent',0.08)  # fishscale shingle band
chimneys(b,3,TOTAL+0.9)  # chimney count from photo/text, seated on roof
# render1 fix: render1 vs photo: NE tower/wraparound porch too flush; enlarged tower+porch, raised chimneys
finish(b,EAVE,TOTAL,evidence='2.5st Queen Anne asymmetrical weatherboard brick foundation, intersecting cross gables patterned shingles, NE 3st rectangular tower bellcast pyramidal roof finial oval window, SE wraparound porch turned columns fan brackets, 2nd porch over east entry hip+pediment spindlework, fishscale/imbricated shingle bands, 3 chimneys; photos NE tower, east elevation',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=125,height_note='eave/total from nomination stories/form + photo, checked vs queue height 11.6')

# independent review (separate agent, did not sculpt tranche 16): fishscale band cut across the middle of the facade and the NE three-storey tower under-read; moved the patterned-shingle band to the gable level and enlarged the tower.
