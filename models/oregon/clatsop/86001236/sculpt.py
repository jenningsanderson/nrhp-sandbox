#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 86001236 Bartlett, Robert Rensselaer, House, Astoria -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: Bartlett Bungalow/Colonial Revival 1.5-story balloon frame, jerkin-head gables narrow lap siding, east shed dormer, imposing gabled porch pavilion coupled fluted Doric columns entablature broken pediment, symmetrical east front large 12/1 windows; photos east front/portico
# Footprint-rooted on Overture GERS 0c8702e3-cd15-48c6-8a53-9831307c0271 (queue area 213 m2, height 5.899750709533691, floors None, score 34.7). Front edge 1 (E, 19.7 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'0c8702e3-cd15-48c6-8a53-9831307c0271','version':2,
  'outline':[[-123.826854,46.1828324],[-123.826715,46.1828354],[-123.826724,46.1830134],[-123.826864,46.1830104],[-123.826854,46.1828324]]},
]
footprints.use(FOOTPRINTS, name='Bartlett, Robert Rensselaer, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='86001236'; AZ=70; EAVE=4.0; TOTAL=7.2; FRONT=1
b=B(REF,wall=(0.84, 0.8, 0.72),roof=(0.42, 0.39, 0.36),trim=(0.94, 0.92, 0.88),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)  # gable roof, footprint-rooted
panels(b,0,3,0.56,1.64,w=0.95,arch=False,door_at=None)  # edge 0 L=10.7m floor0
panels(b,0,3,2.56,3.64,w=0.95,arch=False,door_at=None)  # edge 0 L=10.7m floor1
panels(b,1,6,0.56,1.64,w=0.95,arch=False,door_at=3)  # edge 1 L=19.7m floor0
panels(b,1,6,2.56,3.64,w=0.95,arch=False,door_at=None)  # edge 1 L=19.7m floor1
panels(b,2,3,0.56,1.64,w=0.95,arch=False,door_at=None)  # edge 2 L=10.8m floor0
panels(b,2,3,2.56,3.64,w=0.95,arch=False,door_at=None)  # edge 2 L=10.8m floor1
panels(b,3,6,0.56,1.64,w=0.95,arch=False,door_at=None)  # edge 3 L=19.7m floor0
panels(b,3,6,2.56,3.64,w=0.95,arch=False,door_at=None)  # edge 3 L=19.7m floor1
# render1 fix: porch pavilion underscaled; enlarged porch and gablet
porch_cols(b,FRONT,width_frac=0.24,h=4.60,depth=2.60,ncols=4)
dormer(b,b.cx+3.9,b.cy,EAVE-0.30,w=1.50,d=6.50,h=1.20,yaw=1.5708); gablet(b,FRONT,t=0.5,w=4.40,h0=4.55,h=6.55)  # east shed dormer + porch pavilion pediment
chimney_at(b,b.cx,b.cy+5.5,7.60,s=0.85); chimney_at(b,b.cx,b.cy-6.0,7.40,s=0.85)  # two brick chimneys
# independent review fix: full-width porch slab replaced by narrow tall gabled Doric porch pavilion, long east shed dormer replaces ridge dormers/gablet, two brick chimneys added
finish(b,EAVE,TOTAL,['Bartlett Bungalow/Colonial Revival 1.5-story balloon frame, jerkin-head gables narrow lap siding, east shed dormer, imposing gabled porch pavilion coupled fluted Doric columns entablature broken pediment, symmetrical east front large 12/1 windows; photos east front/portico', 'Queue footprint 213m2 height 5.899750709533691 floors None score 34.7 front edge 1 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
