#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 90000374 Larson, Peter and Maria, House, Astoria -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: Larson House 2-story T-plan north+south wings right angles, gable boxed cornice, shiplap (west shingled), tall 4/4 windows architraves pedimented north, NE angle porch turned posts, south 4-bay front hip porch, ridge chimneys; photos south/east
# Footprint-rooted on Overture GERS 3ae7b300-fe79-4601-a4a8-f6e852df65d8 (queue area 152 m2, height 6.555891036987305, floors 2, score 37.3). Front edge 4 (S, 12.4 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'3ae7b300-fe79-4601-a4a8-f6e852df65d8','version':2,
  'outline':[[-123.8095412,46.1908678],[-123.8096117,46.1908336],[-123.8095493,46.1907718],[-123.809588,46.1907531],[-123.8095335,46.1906991],[-123.8094008,46.1907633],[-123.8094723,46.1908341],[-123.8094957,46.1908227],[-123.8095412,46.1908678]]},
]
footprints.use(FOOTPRINTS, name='Larson, Peter and Maria, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='90000374'; AZ=35; EAVE=6.2; TOTAL=9.0; FRONT=4
b=B(REF,wall=(0.86, 0.82, 0.74),roof=(0.4, 0.37, 0.34),trim=(0.94, 0.92, 0.88),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)  # gable roof, footprint-rooted
panels(b,0,2,0.87,2.54,w=0.95,arch=False,door_at=None)  # edge 0 L=6.6m floor0
panels(b,0,2,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 0 L=6.6m floor1
panels(b,1,2,0.87,2.54,w=0.95,arch=False,door_at=None)  # edge 1 L=8.4m floor0
panels(b,1,2,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 1 L=8.4m floor1
panels(b,2,1,0.87,2.54,w=0.95,arch=False,door_at=None)  # edge 2 L=3.6m floor0
panels(b,2,1,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 2 L=3.6m floor1
panels(b,3,2,0.87,2.54,w=0.95,arch=False,door_at=None)  # edge 3 L=7.3m floor0
panels(b,3,2,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 3 L=7.3m floor1
panels(b,4,4,0.87,2.54,w=0.95,arch=False,door_at=2)  # edge 4 L=12.4m floor0
panels(b,4,4,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 4 L=12.4m floor1
panels(b,5,3,0.87,2.54,w=0.95,arch=False,door_at=None)  # edge 5 L=9.6m floor0
panels(b,5,3,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 5 L=9.6m floor1
panels(b,7,2,0.87,2.54,w=0.95,arch=False,door_at=None)  # edge 7 L=6.1m floor0
panels(b,7,2,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 7 L=6.1m floor1
# render1 fix: porch/chimneys underscaled; enlarged porch
porch_cols(b,FRONT,width_frac=0.30,h=2.90,depth=1.70,ncols=2,t_off=-0.12)
chimney_at(b,b.cx-3.2,b.cy,9.40,s=0.95); chimney_at(b,b.cx+3.2,b.cy,9.40,s=0.95)  # paired chimneys
# independent review fix: azimuth to south 4-bay front; full-width porch narrowed/offset to innermost-west entrance bay hip porch per Sec7
finish(b,EAVE,TOTAL,['Larson House 2-story T-plan north+south wings right angles, gable boxed cornice, shiplap (west shingled), tall 4/4 windows architraves pedimented north, NE angle porch turned posts, south 4-bay front hip porch, ridge chimneys; photos south/east', 'Queue footprint 152m2 height 6.555891036987305 floors 2 score 37.3 front edge 4 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
