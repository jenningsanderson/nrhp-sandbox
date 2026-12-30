#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 84003083 Jewish Shelter Home, Portland -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: Jewish Shelter Home rectangular 25x38ft full basement+2 floors+attic, bevel siding, full hip roof internal gutter, large east dormer Palladian window + small north dormer, L veranda east/south Tuscan columns, bay windows diamond panes, 2 brick chimneys, south sunroom addition, connected isolation hospital west hip; photos east/south
# Footprint-rooted on Overture GERS 212b2f47-d4d7-4334-b7d9-7a766cf2eb11 (queue area 155 m2, height 7.7, floors None, score 34.9). Front edge 2 (E, 9.7 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'212b2f47-d4d7-4334-b7d9-7a766cf2eb11','version':1,
  'outline':[[-122.6766074,45.4931641],[-122.6766081,45.4930768],[-122.6764033,45.4930759],[-122.6764026,45.4931633],[-122.6766074,45.4931641]]},
]
footprints.use(FOOTPRINTS, name='Jewish Shelter Home')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='84003083'; AZ=65; EAVE=6.8; TOTAL=9.8; FRONT=2
b=B(REF,wall=(0.86, 0.82, 0.74),roof=(0.4, 0.37, 0.34),trim=(0.94, 0.92, 0.88),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.box('wall',4.2,-1.0,0,EAVE,10.8,9.7); b.box('wall',-3.6,-1.0,0,4.6,5.6,9.0)  # east house + west isolation hospital masses within footprint
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
hip_prism(b,4.2,-1.0,10.8,9.7,EAVE,TOTAL,over=0.35); hip_prism(b,-3.6,-1.0,5.6,9.0,4.6,6.6,over=0.30)  # hipped roof, footprint-rooted
panels(b,0,3,0.95,2.79,w=0.95,arch=False,door_at=None)  # edge 0 L=9.7m floor0
panels(b,0,3,4.35,6.19,w=0.95,arch=False,door_at=None)  # edge 0 L=9.7m floor1
panels(b,1,5,0.95,2.79,w=0.95,arch=False,door_at=None)  # edge 1 L=16.0m floor0
panels(b,1,5,4.35,6.19,w=0.95,arch=False,door_at=None)  # edge 1 L=16.0m floor1
panels(b,2,3,0.95,2.79,w=0.95,arch=False,door_at=1)  # edge 2 L=9.7m floor0
panels(b,2,3,4.35,6.19,w=0.95,arch=False,door_at=None)  # edge 2 L=9.7m floor1
panels(b,3,5,0.95,2.79,w=0.95,arch=False,door_at=None)  # edge 3 L=16.0m floor0
panels(b,3,5,4.35,6.19,w=0.95,arch=False,door_at=None)  # edge 3 L=16.0m floor1
# render1 fix: veranda/dormer underscaled; enlarged both
porch_cols(b,FRONT,width_frac=0.85,h=3.10,depth=2.10,ncols=4); porch_cols(b,1,width_frac=0.55,h=3.10,depth=2.10,ncols=5,t_off=0.20)
dormer(b,8.6,-1.0,EAVE-0.25,w=1.50,d=3.20,h=1.60,yaw=1.5708)  # dormers (roof slope approx)
bay(b,FRONT,t=0.32,w=2.20,depth=0.80,h0=0.3,h1=5.20)  # bay window
chimney_at(b,b.cx-3.2,b.cy,10.20,s=0.95); chimney_at(b,b.cx+3.2,b.cy,10.20,s=0.95)  # paired chimneys
# independent review fix: merged rectangle split into east house (full hip, large east dormer) and lower west isolation-hospital mass per Sec7/photos; L-veranda east+south, bay reduced
finish(b,EAVE,TOTAL,['Jewish Shelter Home rectangular 25x38ft full basement+2 floors+attic, bevel siding, full hip roof internal gutter, large east dormer Palladian window + small north dormer, L veranda east/south Tuscan columns, bay windows diamond panes, 2 brick chimneys, south sunroom addition, connected isolation hospital west hip; photos east/south', 'Queue footprint 155m2 height 7.7 floors None score 34.9 front edge 2 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
