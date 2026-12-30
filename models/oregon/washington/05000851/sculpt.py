#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 05000851 Taylor, Dr. W.R. and Eunice, House, Forest Grove -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 1.5st Dutch Colonial Revival hollow-concrete Taylor house, stucco, near-full shed dormers front/back, full-width porch central rounded-arch roof pergola, south sunroom, north brick chimney; photo front
# Footprint-rooted on Overture GERS 45c0bf0e-7193-4a38-a443-02d1da559889 (queue area 313 m2, height 4.799915790557861, floors None, score 74.5). Front edge 5 (E, 11.2 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'45c0bf0e-7193-4a38-a443-02d1da559889','version':2,
  'outline':[[-123.114397,45.522838],[-123.114483,45.522838],[-123.114483,45.522768],[-123.114231,45.522767],[-123.114231,45.522796],[-123.114148,45.522796],[-123.114147,45.522897],[-123.114396,45.522898],[-123.114397,45.522838]]},
]
footprints.use(FOOTPRINTS, name='Taylor, Dr. W.R. and Eunice, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='05000851'; AZ=125; EAVE=4.8; TOTAL=8.2; FRONT=5
b=B(REF,wall=(0.84, 0.8, 0.7),roof=(0.38, 0.35, 0.32),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable (render1 prism overhung on diagonal plans)
panels(b,0,2,0.85,2.24,w=0.95,arch=False,door_at=None)  # edge 0 L=6.7m floor0
panels(b,0,2,3.25,4.45,w=0.95,arch=False,door_at=None)  # edge 0 L=6.7m floor1
panels(b,1,2,0.85,2.24,w=0.95,arch=False,door_at=None)  # edge 1 L=7.7m floor0
panels(b,1,2,3.25,4.45,w=0.95,arch=False,door_at=None)  # edge 1 L=7.7m floor1
panels(b,2,6,0.85,2.24,w=0.95,arch=False,door_at=None)  # edge 2 L=19.7m floor0
panels(b,2,6,3.25,4.45,w=0.95,arch=False,door_at=None)  # edge 2 L=19.7m floor1
panels(b,3,1,0.85,2.24,w=0.95,arch=False,door_at=None)  # edge 3 L=3.2m floor0
panels(b,3,1,3.25,4.45,w=0.95,arch=False,door_at=None)  # edge 3 L=3.2m floor1
panels(b,4,2,0.85,2.24,w=0.95,arch=False,door_at=None)  # edge 4 L=6.5m floor0
panels(b,4,2,3.25,4.45,w=0.95,arch=False,door_at=None)  # edge 4 L=6.5m floor1
panels(b,5,3,0.85,2.24,w=0.95,arch=False,door_at=1)  # edge 5 L=11.2m floor0
panels(b,5,3,3.25,4.45,w=0.95,arch=False,door_at=None)  # edge 5 L=11.2m floor1
panels(b,6,6,0.85,2.24,w=0.95,arch=False,door_at=None)  # edge 6 L=19.4m floor0
panels(b,6,6,3.25,4.45,w=0.95,arch=False,door_at=None)  # edge 6 L=19.4m floor1
panels(b,7,2,0.85,2.24,w=0.95,arch=False,door_at=None)  # edge 7 L=6.6m floor0
panels(b,7,2,3.25,4.45,w=0.95,arch=False,door_at=None)  # edge 7 L=6.6m floor1
# render1 fix: arched porch/dormers added; merged held flag retained
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.95,h=2.50,depth=2.0,ncols=5)
dormer(b,11.12,-0.20,4.25,w=3.2,d=1.45,h=1.3,yaw=3.135)
dormer(b,11.16,4.72,4.25,w=3.2,d=1.45,h=1.3,yaw=3.135)
arch_front(b,FRONT,t=0.5,w=2.60,h0=0.15,h1=3.60)  # reviewer: central rounded-arch porch roof
chimney_at(b,6.50,-0.16,8.90,s=0.95)
# Independent reviewer fix (tranche25, separate agent): held confirmed; arched porch panel reduced, shed dormers enlarged, full-width porch
finish(b,EAVE,TOTAL,['1.5st Dutch Colonial Revival hollow-concrete Taylor house, stucco, near-full shed dormers front/back, full-width porch central rounded-arch roof pergola, south sunroom, north brick chimney; photo front','Queue footprint 313m2 height 4.799915790557861 floors None score 74.5 front edge 5 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Footprint 313m2 bbox26x14m merges house with carport/garage mass visible beside it; house alone is far smaller, needs rematch/split'],materials=None,held=True,held_reason='Footprint 313m2 bbox26x14m merges house with carport/garage mass visible beside it; house alone is far smaller, needs rematch/split',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
