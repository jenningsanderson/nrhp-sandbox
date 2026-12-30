#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 87000398 Morse House, Dayton -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: c1880 Morse Gothic Revival 1.5st T-plan 35x49ft shiplap medium gable boxed eaves, 4/4 sash pedimented cornices, small shed stoop brackets + second porch square post across recessed front, rear addition; photo gabled front porches
# Footprint-rooted on Overture GERS e4119952-6e46-45b1-9b04-fb4edd4d4754 (queue area 128 m2, height 5.025674819946289, floors None, score 45.0). Front edge 1 (S, 10.4 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'e4119952-6e46-45b1-9b04-fb4edd4d4754','version':2,
  'outline':[[-123.080135,45.222101],[-123.080074,45.222039],[-123.079965,45.222093],[-123.080076,45.222204],[-123.080139,45.222173],[-123.080089,45.222124],[-123.080135,45.222101]]},
]
footprints.use(FOOTPRINTS, name='Morse House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='87000398'; AZ=0; EAVE=4.8; TOTAL=7.6; FRONT=1
b=B(REF,wall=(0.86, 0.82, 0.72),roof=(0.42, 0.38, 0.34),trim=(0.92, 0.88, 0.78),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable roof
panels(b,0,2,0.85,2.1,w=0.95,arch=False,door_at=None)  # edge 0 L=8.4m floor0
panels(b,0,2,3.25,4.45,w=0.95,arch=False,door_at=None)  # edge 0 L=8.4m floor1
panels(b,1,3,0.85,2.1,w=0.95,arch=False,door_at=1)  # edge 1 L=10.4m floor0
panels(b,1,3,3.25,4.45,w=0.95,arch=False,door_at=None)  # edge 1 L=10.4m floor1
panels(b,2,4,0.85,2.1,w=0.95,arch=False,door_at=None)  # edge 2 L=15.0m floor0
panels(b,2,4,3.25,4.45,w=0.95,arch=False,door_at=None)  # edge 2 L=15.0m floor1
panels(b,3,2,0.85,2.1,w=0.95,arch=False,door_at=None)  # edge 3 L=6.0m floor0
panels(b,3,2,3.25,4.45,w=0.95,arch=False,door_at=None)  # edge 3 L=6.0m floor1
panels(b,4,2,0.85,2.1,w=0.95,arch=False,door_at=None)  # edge 4 L=6.7m floor0
panels(b,4,2,3.25,4.45,w=0.95,arch=False,door_at=None)  # edge 4 L=6.7m floor1
panels(b,5,1,0.85,2.1,w=0.95,arch=False,door_at=None)  # edge 5 L=4.4m floor0
panels(b,5,1,3.25,4.45,w=0.95,arch=False,door_at=None)  # edge 5 L=4.4m floor1
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.46,h=2.6,depth=1.6,ncols=4,t_off=0.18)
gablet(b,FRONT,t=0.42,w=2.7,h0=4.6,h=7.4)
band2(b,0.0,0.55,'brick',0.12)
chimney_at(b,1.5,-0.5,8.0,s=0.7)  # render1 fix: brick chimney
# Independent reviewer fix (tranche27, separate agent): recessed-front porch narrowed/offset, bracketed stoop added, chimney seated on roof
bay(b,FRONT,t=0.78,w=1.6,depth=1.0,h0=2.4,h1=2.65,mat='trim')  # reviewer: bracketed shed stoop (Sec7)
finish(b,EAVE,TOTAL,['c1880 Morse Gothic Revival 1.5st T-plan 35x49ft shiplap medium gable boxed eaves, 4/4 sash pedimented cornices, small shed stoop brackets + second porch square post across recessed front, rear addition; photo gabled front porches','Queue footprint 128m2 height 5.025674819946289 floors None score 45.0 front edge 1 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
