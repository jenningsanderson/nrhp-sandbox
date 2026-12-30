#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 84000475 Stratton, C. C., House, Salem -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: TEXT-ONLY: digitized Photos PDF contains only interior photos 10-14, no exterior; 2st balloon-frame south-oriented, truncated pyramidal hip, full-height projecting S/E bays hip roofs 45deg SW bay, modest pedimented entrance porch, paired 1/1 sash Eastlake brackets
# Footprint-rooted on Overture GERS b13bbeb3-719a-47fa-8ef6-095717cd875e (queue area 195 m2, height 5.7580718994140625, floors None, score 73.3).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'b13bbeb3-719a-47fa-8ef6-095717cd875e','version':2,
  'outline':[[-123.021408,44.935791],[-123.021342,44.935938],[-123.02148,44.935969],[-123.021546,44.935823],[-123.021408,44.935791]]},
]
footprints.use(FOOTPRINTS, name='Stratton, C. C., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='84000475'; AZ=180; EAVE=6.8; TOTAL=10.2; FRONT=3
b=B(REF,wall=(0.86, 0.83, 0.76),roof=(0.35, 0.33, 0.31),trim=(0.93, 0.91, 0.86),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=-0.57; bcy=1.95; EDGE_DIR=[0.951,-0.309]; NORM=[-0.309,-0.951]
hip_prism(b,bcx,bcy,11.5,17.1,EAVE,TOTAL,over=0.45,yaw=-0.314,ridge_frac=0.45)
panels(b,0,6,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 0 L=17.1m floor0
panels(b,0,6,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 0 L=17.1m floor1
panels(b,1,4,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 1 L=11.4m floor0
panels(b,1,4,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 1 L=11.4m floor1
panels(b,2,5,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 2 L=17.0m floor0
panels(b,2,5,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 2 L=17.0m floor1
panels(b,3,4,0.9,2.8,w=0.95,arch=False,door_at=2)  # edge 3 L=11.4m floor0
panels(b,3,4,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 3 L=11.4m floor1
b.porch(FRONT,width_frac=0.35,h=2.9,depth=1.9)
b.chimney(-0.00,-0.03,TOTAL+0.75)
# render1 fix: render1: truncated pyramidal hip read as gable slab (text-only evidence); ridge raised

# Independent review fix: text-only exterior: truncated pyramidal hip and full-height S/E bays with hip roofs missing; truncated hip overlay, projecting bays and pedimented entrance porch added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
hip_prism(b,bcx,bcy,11.5,17.1,EAVE,TOTAL,over=0.45,yaw=-0.314,ridge_frac=0.16)
bay(b,FRONT,t=0.3,w=3.2,depth=1.0,h0=0.3,h1=EAVE-0.3); bay(b,(FRONT+1)%len(b.edges()),t=0.5,w=3.2,depth=1.0,h0=0.3,h1=EAVE-0.3)
porch_cols(b,FRONT,width_frac=0.35,h=2.9,depth=1.9,ncols=4); gablet(b,FRONT,t=0.62,w=2.6,h0=2.7,h=4.6)
chimney_at(b,b.cx+(-0.00),b.cy+(-0.03),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['TEXT-ONLY: digitized Photos PDF contains only interior photos 10-14, no exterior; 2st balloon-frame south-oriented, truncated pyramidal hip, full-height projecting S/E bays hip roofs 45deg SW bay, modest pedimented entrance porch, paired 1/1 sash Eastlake brackets','Queue footprint 195m2 height 5.7580718994140625 floors None score 73.3 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=35,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
