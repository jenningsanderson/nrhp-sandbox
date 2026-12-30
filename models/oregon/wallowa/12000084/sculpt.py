#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 12000084 Enterprise Mercantile and Milling Company Building, Enterprise -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: 1916-22 Enterprise Mercantile stone/concrete Commercial 3st rectangular 110x150ft, 7 bays Main +5 bays 1st, coursed-stone pilasters, window bands, entablature dentil cornice high parapet central pediment date plate, flat roof skylights; photo long stone facade pilasters
# Footprint-rooted on Overture GERS eba8d887-22ff-4b1d-98a6-b79eb84338c6 (queue area 1844 m2, height 5.942011833190918, floors None, score 45.0). Front edge 2 (S, 55.6 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'eba8d887-22ff-4b1d-98a6-b79eb84338c6','version':2,
  'outline':[[-117.2764609,45.4259496],[-117.2771727,45.4259493],[-117.2771724,45.4256527],[-117.2764606,45.425653],[-117.2764609,45.4259496]]},
]
footprints.use(FOOTPRINTS, name='Enterprise Mercantile and Milling Company Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='12000084'; AZ=0; EAVE=11.4; TOTAL=13.0; FRONT=2
b=B(REF,wall=(0.68, 0.62, 0.54),roof=(0.36, 0.34, 0.32),trim=(0.9, 0.86, 0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)  # footprint-rooted flat roof + parapet/fascia
cap(b,EAVE-0.05) if False else None
panels(b,0,9,0.85,2.83,w=1.25,arch=False,door_at=None)  # edge 0 L=55.6m floor0
panels(b,0,9,4.65,6.63,w=1.25,arch=False,door_at=None)  # edge 0 L=55.6m floor1
panels(b,0,9,8.45,10.43,w=1.25,arch=False,door_at=None)  # edge 0 L=55.6m floor2
panels(b,1,9,0.85,2.83,w=0.95,arch=False,door_at=None)  # edge 1 L=32.8m floor0
panels(b,1,9,4.65,6.63,w=0.95,arch=False,door_at=None)  # edge 1 L=32.8m floor1
panels(b,1,9,8.45,10.43,w=0.95,arch=False,door_at=None)  # edge 1 L=32.8m floor2
panels(b,2,9,0.85,2.83,w=1.25,arch=False,door_at=4)  # edge 2 L=55.6m floor0
panels(b,2,9,4.65,6.63,w=1.25,arch=False,door_at=None)  # edge 2 L=55.6m floor1
panels(b,2,9,8.45,10.43,w=1.25,arch=False,door_at=None)  # edge 2 L=55.6m floor2
panels(b,3,9,0.85,2.83,w=0.95,arch=False,door_at=None)  # edge 3 L=32.8m floor0
panels(b,3,9,4.65,6.63,w=0.95,arch=False,door_at=None)  # edge 3 L=32.8m floor1
panels(b,3,9,8.45,10.43,w=0.95,arch=False,door_at=None)  # edge 3 L=32.8m floor2
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
band2(b,3.8,4.15,'trim',0.18)
band2(b,7.6,7.95,'trim',0.18)
band2(b,11.0,12.2,'trim',0.22)
bay(b,FRONT,t=0.5,w=5.0,depth=0.8,h0=11.8,h1=13.2,mat='stone')
monitor(b,b.cx,b.cy,w=10.0,d=6.0,h0=12.4,h=13.2)  # render1 fix: central skylight monitor on flat roof
# Independent reviewer fix (tranche27, separate agent): held confirmed; window bands added to Main St facade, skylight monitor and parapet pediment reduced
b.box('glass',-6,-19.9,4.9,6.3,34,0.25)  # reviewer: window band between pilasters (embedded photo)
b.box('glass',-6,-19.9,8.7,10.1,34,0.25)  # reviewer: window band between pilasters (embedded photo)
finish(b,EAVE,TOTAL,['1916-22 Enterprise Mercantile stone/concrete Commercial 3st rectangular 110x150ft, 7 bays Main +5 bays 1st, coursed-stone pilasters, window bands, entablature dentil cornice high parapet central pediment date plate, flat roof skylights; photo long stone facade pilasters','Queue footprint 1844m2 height 5.942011833190918 floors None score 45.0 front edge 2 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Footprint 1844m2 rectangle 55.6x32.8m vs nomination 110x150ft (33.5x45.7m,1533m2); merges adjacent stone building/street extent; needs rematch'],materials=None,held=True,held_reason='Footprint 1844m2 rectangle 55.6x32.8m vs nomination 110x150ft (33.5x45.7m,1533m2); merges adjacent stone building/street extent; needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
