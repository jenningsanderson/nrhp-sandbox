#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 87000362 Copple, Simpson, House, Hood River -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 2.5st square 30x30ft mass projecting gabled wings N/W intersecting main hip, shiplap, shingled gable ends, 2st wrap porch NW round columns brick pedestals; photo north+west c1910 snow
# Footprint-rooted on Overture GERS d4769929-0272-475f-86b1-4522ae3b2aa3 (queue area 145 m2, height None, floors None, score 74.5).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'d4769929-0272-475f-86b1-4522ae3b2aa3','version':1,
  'outline':[[-121.520354,45.705141],[-121.520346,45.70528],[-121.520467,45.705283],[-121.520474,45.705145],[-121.520354,45.705141]]},
]
footprints.use(FOOTPRINTS, name='Copple, Simpson, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='87000362'; AZ=315; EAVE=7.0; TOTAL=11.0; FRONT=2
b=B(REF,wall=(0.85, 0.82, 0.75),roof=(0.36, 0.34, 0.32),trim=(0.93, 0.91, 0.86),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=-0.86; bcy=1.55; EDGE_DIR=[-0.036,-0.999]; NORM=[-0.999,0.036]
hip_prism(b,bcx,bcy,15.4,9.4,EAVE,TOTAL,over=0.45,yaw=-1.606,ridge_frac=0.45)
panels(b,0,5,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 0 L=15.4m floor0
panels(b,0,5,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 0 L=15.4m floor1
panels(b,1,3,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 1 L=9.4m floor0
panels(b,1,3,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 1 L=9.4m floor1
panels(b,2,5,0.9,2.7,w=0.95,arch=False,door_at=2)  # edge 2 L=15.3m floor0
panels(b,2,5,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 2 L=15.3m floor1
panels(b,3,3,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 3 L=9.3m floor0
panels(b,3,3,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 3 L=9.3m floor1
b.porch(FRONT,width_frac=0.85,h=3.0,depth=2.0)
b.chimney(0.02,-0.03,TOTAL+0.75)
# render1 fix: render1: stray dormer box on hip (wings are gabled, no dormer in photo); dormer removed, ridge raised

# Independent review fix: gabled north/west wings and two-storey wrap porch missing under hip slab; front/side gablets and two-level round-column porch added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
gablet(b,FRONT,t=0.5,w=4.6,h0=EAVE-2.0,h=TOTAL+0.5)
gablet(b,(FRONT+1)%len(b.edges()),t=0.5,w=4.2,h0=EAVE-2.0,h=TOTAL+0.3)
porch_cols(b,FRONT,width_frac=0.85,h=3.0,depth=2.0,ncols=5)
porch_cols(b,FRONT,width_frac=0.85,h=6.0,depth=2.0,ncols=5)
chimney_at(b,b.cx+(0.02),b.cy+(-0.03),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['2.5st square 30x30ft mass projecting gabled wings N/W intersecting main hip, shiplap, shingled gable ends, 2st wrap porch NW round columns brick pedestals; photo north+west c1910 snow','Queue footprint 145m2 height None floors None score 74.5 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=260,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
