#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 94000806 Moore, John and Helen, House, Moro -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: 1882 Moore Italianate 2-story+1-story east ell 55x27ft, shiplap, low-pitch hip bracketed eaves, double bay window west front tall 4/4 both stories, small hip entrance porch square posts; photos north front/west
# Footprint-rooted on Overture GERS 85db6e82-83d9-4c49-b79f-17bc213d0bfa (queue area 193 m2, height 5.3640594482421875, floors None, score 34.8). Front edge 0 (N, 16.7 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'85db6e82-83d9-4c49-b79f-17bc213d0bfa','version':2,
  'outline':[[-120.7544295,45.4457058],[-120.7546427,45.4457061],[-120.7546429,45.4456166],[-120.7545886,45.4456166],[-120.7545886,45.4455968],[-120.7544298,45.4455967],[-120.7544295,45.4457058]]},
]
footprints.use(FOOTPRINTS, name='Moore, John and Helen, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='94000806'; AZ=160; EAVE=6.6; TOTAL=8.8; FRONT=0
b=B(REF,wall=(0.9, 0.88, 0.84),roof=(0.4, 0.37, 0.34),trim=(0.96, 0.95, 0.92),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=True)  # hipped roof, footprint-rooted
panels(b,0,5,0.92,2.71,w=0.95,arch=False,door_at=2)  # edge 0 L=16.7m floor0
panels(b,0,5,4.22,6.01,w=0.95,arch=False,door_at=None)  # edge 0 L=16.7m floor1
panels(b,1,3,0.92,2.71,w=0.95,arch=False,door_at=None)  # edge 1 L=9.9m floor0
panels(b,1,3,4.22,6.01,w=0.95,arch=False,door_at=None)  # edge 1 L=9.9m floor1
panels(b,2,1,0.92,2.71,w=0.95,arch=False,door_at=None)  # edge 2 L=4.2m floor0
panels(b,2,1,4.22,6.01,w=0.95,arch=False,door_at=None)  # edge 2 L=4.2m floor1
panels(b,4,4,0.92,2.71,w=0.95,arch=False,door_at=None)  # edge 4 L=12.4m floor0
panels(b,4,4,4.22,6.01,w=0.95,arch=False,door_at=None)  # edge 4 L=12.4m floor1
panels(b,5,4,0.92,2.71,w=0.95,arch=False,door_at=None)  # edge 5 L=12.1m floor0
panels(b,5,4,4.22,6.01,w=0.95,arch=False,door_at=None)  # edge 5 L=12.1m floor1
# render1 fix: double bay underscaled; enlarged bay
bay(b,FRONT,t=0.78,w=2.60,depth=0.70,h0=0.3,h1=4.30)  # bay window
porch_cols(b,FRONT,width_frac=0.34,h=2.90,depth=1.90,ncols=4,t_off=-0.28)
band2(b,6.05,6.55,'trim',off=0.18)  # cornice/belt course
# independent review fix: azimuth to north front; double bay moved to western side of front, porch narrowed/offset to east ell + entry porches
finish(b,EAVE,TOTAL,['1882 Moore Italianate 2-story+1-story east ell 55x27ft, shiplap, low-pitch hip bracketed eaves, double bay window west front tall 4/4 both stories, small hip entrance porch square posts; photos north front/west', 'Queue footprint 193m2 height 5.3640594482421875 floors None score 34.8 front edge 0 (N)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
