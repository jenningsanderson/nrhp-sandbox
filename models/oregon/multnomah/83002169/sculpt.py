#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 83002169 Clovelly Garden Apartments, Portland -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: 2st brick English Cottage/Tudor elongated U-plan, steep gables, half-timber stucco pediments, Tudor entrance porches; photo Holman front
# Footprint-rooted on Overture GERS ea428a72-04dc-49a3-b02d-59c9885d14bf (queue area 792 m2, height 9.9, floors 2, score 34.7). Front edge 7 (26.4 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'ea428a72-04dc-49a3-b02d-59c9885d14bf','version':1,
  'outline':[[-122.6618661,45.5680433],[-122.661866,45.5680511],[-122.6619212,45.5680512],[-122.6619212,45.5680441],[-122.6620218,45.5680444],[-122.6620224,45.5679458],[-122.6620277,45.5679458],[-122.6620277,45.567942],[-122.661689,45.567941],[-122.6616892,45.5679095],[-122.6620248,45.5679105],[-122.6620254,45.5678059],[-122.6619069,45.5678055],[-122.6619069,45.5678003],[-122.6616851,45.5677997],[-122.6616849,45.5678291],[-122.6616005,45.5678288],[-122.6616004,45.5678521],[-122.6615825,45.5678521],[-122.6615816,45.5680095],[-122.6616542,45.5680098],[-122.661654,45.5680432],[-122.6617248,45.5680434],[-122.6617248,45.5680507],[-122.6617764,45.5680508],[-122.6617764,45.5680431],[-122.6618661,45.5680433]]},
]
footprints.use(FOOTPRINTS, name='Clovelly Garden Apartments')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='83002169'; AZ=-35; EAVE=6.2; TOTAL=9.9; FRONT=7
b=B(REF,wall=(0.52, 0.32, 0.26),roof=(0.28, 0.24, 0.22),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)
panels(b,1,1,0.85,2.40,w=0.95,arch=False)  # edge 1 L=4.3m floor0
panels(b,1,1,3.65,5.20,w=0.95,arch=False)  # edge 1 L=4.3m floor1
panels(b,3,2,0.85,2.40,w=0.95,arch=False)  # edge 3 L=7.8m floor0
panels(b,3,2,3.65,5.20,w=0.95,arch=False)  # edge 3 L=7.8m floor1
panels(b,4,3,0.85,2.40,w=0.95,arch=False)  # edge 4 L=10.9m floor0
panels(b,4,3,3.65,5.20,w=0.95,arch=False)  # edge 4 L=10.9m floor1
panels(b,7,8,0.85,2.40,w=1.15,arch=False,door_at=4)  # edge 7 L=26.4m floor0
panels(b,7,8,3.65,5.20,w=1.15,arch=False)  # edge 7 L=26.4m floor1
panels(b,8,1,0.85,2.40,w=0.95,arch=False)  # edge 8 L=3.5m floor0
panels(b,8,1,3.65,5.20,w=0.95,arch=False)  # edge 8 L=3.5m floor1
panels(b,9,8,0.85,2.40,w=1.15,arch=False)  # edge 9 L=26.2m floor0
panels(b,9,8,3.65,5.20,w=1.15,arch=False)  # edge 9 L=26.2m floor1
panels(b,10,3,0.85,2.40,w=0.95,arch=False)  # edge 10 L=11.6m floor0
panels(b,10,3,3.65,5.20,w=0.95,arch=False)  # edge 10 L=11.6m floor1
panels(b,11,3,0.85,2.40,w=0.95,arch=False)  # edge 11 L=9.2m floor0
panels(b,11,3,3.65,5.20,w=0.95,arch=False)  # edge 11 L=9.2m floor1
panels(b,13,5,0.85,2.40,w=0.95,arch=False)  # edge 13 L=17.3m floor0
panels(b,13,5,3.65,5.20,w=0.95,arch=False)  # edge 13 L=17.3m floor1
panels(b,14,1,0.85,2.40,w=0.95,arch=False)  # edge 14 L=3.2m floor0
panels(b,14,1,3.65,5.20,w=0.95,arch=False)  # edge 14 L=3.2m floor1
panels(b,15,2,0.85,2.40,w=0.95,arch=False)  # edge 15 L=6.6m floor0
panels(b,15,2,3.65,5.20,w=0.95,arch=False)  # edge 15 L=6.6m floor1
panels(b,18,5,0.85,2.40,w=0.95,arch=False)  # edge 18 L=17.4m floor0
panels(b,18,5,3.65,5.20,w=0.95,arch=False)  # edge 18 L=17.4m floor1
panels(b,19,2,0.85,2.40,w=0.95,arch=False)  # edge 19 L=5.7m floor0
panels(b,19,2,3.65,5.20,w=0.95,arch=False)  # edge 19 L=5.7m floor1
panels(b,20,1,0.85,2.40,w=0.95,arch=False)  # edge 20 L=3.7m floor0
panels(b,20,1,3.65,5.20,w=0.95,arch=False)  # edge 20 L=3.7m floor1
panels(b,21,2,0.85,2.40,w=0.95,arch=False)  # edge 21 L=5.5m floor0
panels(b,21,2,3.65,5.20,w=0.95,arch=False)  # edge 21 L=5.5m floor1
panels(b,23,1,0.85,2.40,w=0.95,arch=False)  # edge 23 L=4.0m floor0
panels(b,23,1,3.65,5.20,w=0.95,arch=False)  # edge 23 L=4.0m floor1
panels(b,25,2,0.85,2.40,w=0.95,arch=False)  # edge 25 L=7.0m floor0
panels(b,25,2,3.65,5.20,w=0.95,arch=False)  # edge 25 L=7.0m floor1
# reviewer: courtyard gablets removed (see below)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised porch_cols feature(s) from Section 7/photo; azimuth flipped to photo front (features were on far side in render1)
# reviewer: courtyard porch removed
# Independent reviewer fix (tranche29, separate agent): Clovelly gablets moved off occluded courtyard edge7 to outer Holman south edge13 (x2) + Union east edge18, half-timber stucco overlays + timber story band, two double-entry porches on south, tall brick chimney; azimuth to SE 3/4
band2(b,3.05,3.35,'accent',0.16)
for _e,_t in [(13,0.28),(13,0.72),(18,0.5)]:
 gablet(b,_e,t=_t,w=3.2,h0=4.4,h=9.7)
 _a,_c=b.edges()[_e]; _n,_L=b.outward(_a,_c); _x=_a[0]+(_c[0]-_a[0])*_t+_n[0]*0.42; _y=_a[1]+(_c[1]-_a[1])*_t+_n[1]*0.42
 b.box('trim',_x,_y,4.4,8.3,2.7,0.72,yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]))
porch_cols(b,13,width_frac=0.20,h=2.9,depth=1.7,ncols=2,t_off=-0.24); porch_cols(b,13,width_frac=0.20,h=2.9,depth=1.7,ncols=2,t_off=0.24)
chimney_at(b,b.cx+9,b.cy-11,11.2,s=1.0)
finish(b,EAVE,TOTAL,['2st brick English Cottage/Tudor elongated U-plan, steep gables, half-timber stucco pediments, Tudor entrance porches; photo Holman front','Queue footprint 792m2 height 9.9 floors 2 score 34.7 front edge 7'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
