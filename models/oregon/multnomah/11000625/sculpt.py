#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 11000625 Powers, Ira F., Warehouse and Factory, Portland -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: 1925 Commercial Style warehouse/factory, painted concrete, flat roof/parapet, cast-stone trim, 3 stories east/5 west on slope, 200x100ft, central east 2-story mass above parapet (former water tank), regular multi-light steel sash; embedded photos east/south/west
# Footprint-rooted on Overture GERS 850a84b5-dd8f-407e-8453-d18b1f106f05 (queue area 1844 m2, height 18.1, floors None, score 45.0). Front edge 3 (E, 60.6 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'850a84b5-dd8f-407e-8453-d18b1f106f05','version':1,
  'outline':[[-122.6628517,45.5242809],[-122.6632375,45.5242814],[-122.6632429,45.5237332],[-122.6628532,45.523733],[-122.6628517,45.5242809]]},
]
footprints.use(FOOTPRINTS, name='Powers, Ira F., Warehouse and Factory')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='11000625'; AZ=65; EAVE=12.6; TOTAL=18.1; FRONT=3
b=B(REF,wall=(0.78, 0.72, 0.62),roof=(0.4, 0.38, 0.35),trim=(0.88, 0.84, 0.74),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.flat_roof(EAVE)  # flat roof + parapet/fascia
cap(b,EAVE-0.05,mat='roof',off=0.05)
panels(b,0,9,0.25,3.60,w=1.7,arch=False,door_at=None)  # edge 0 L=30.1m floor0
panels(b,0,9,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 0 L=30.1m floor1
panels(b,0,9,7.07,8.74,w=0.95,arch=False,door_at=None)  # edge 0 L=30.1m floor2
panels(b,0,9,10.17,11.84,w=0.95,arch=False,door_at=None)  # edge 0 L=30.1m floor3
panels(b,1,14,0.25,3.60,w=1.7,arch=False,door_at=None)  # edge 1 L=60.6m floor0
panels(b,1,14,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 1 L=60.6m floor1
panels(b,1,14,7.07,8.74,w=0.95,arch=False,door_at=None)  # edge 1 L=60.6m floor2
panels(b,1,14,10.17,11.84,w=0.95,arch=False,door_at=None)  # edge 1 L=60.6m floor3
panels(b,2,9,0.25,3.60,w=1.7,arch=False,door_at=None)  # edge 2 L=30.4m floor0
panels(b,2,9,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 2 L=30.4m floor1
panels(b,2,9,7.07,8.74,w=0.95,arch=False,door_at=None)  # edge 2 L=30.4m floor2
panels(b,2,9,10.17,11.84,w=0.95,arch=False,door_at=None)  # edge 2 L=30.4m floor3
panels(b,3,10,0.25,3.60,w=1.7,arch=False,door_at=None)  # edge 3 L=60.6m floor0
panels(b,3,10,4.60,6.90,w=0.95,arch=False,door_at=None)  # edge 3 L=60.6m floor1
panels(b,3,10,8.60,11.00,w=0.95,arch=False,door_at=None)  # edge 3 L=60.6m floor2
# render1 fix: central east mass too low vs photo; raised tower block above parapet
band2(b,12.05,12.55,'trim',off=0.18)  # cornice/belt course
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); b.box('wall',(_a[0]+_c[0])/2-_n[0]*1.8,(_a[1]+_c[1])/2-_n[1]*1.8,EAVE,TOTAL,6.1,6.1)  # central mass above parapet
# independent review fix: east facade corrected 5 rows->3 stories (eave 15.5->12.6m, top panel rows removed on east), central 20ft tower mass raised to 18.1m total above parapet per Sec7/photos; azimuth east/south
finish(b,EAVE,TOTAL,['1925 Commercial Style warehouse/factory, painted concrete, flat roof/parapet, cast-stone trim, 3 stories east/5 west on slope, 200x100ft, central east 2-story mass above parapet (former water tank), regular multi-light steel sash; embedded photos east/south/west', 'Queue footprint 1844m2 height 18.1 floors None score 45.0 front edge 3 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'Photos PDF not digitized (PNG placeholder); embedded photos in nomination Text PDF viewed'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
