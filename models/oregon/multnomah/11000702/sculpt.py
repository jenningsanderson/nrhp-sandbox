#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 11000702 Bowers, George W. and Hetty A., House, Portland -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: 1910 Classical Revival poured-concrete stucco foursquare 2st raised basement, porch+balcony SW quadrant both stories, colossal Ionic columns, bracketed dentil metal cornice, butterfly roof, double-hung/casement sash; embedded photos porch/balcony
# Footprint-rooted on Overture GERS 05aa916c-c1bb-4823-a80d-d80b5e9b35ab (queue area 114 m2, height 8.5, floors 2, score 45.0). Front edge 0 (W, 6.3 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'05aa916c-c1bb-4823-a80d-d80b5e9b35ab','version':1,
  'outline':[[-122.643343,45.5239021],[-122.643343,45.5238454],[-122.6432687,45.5238454],[-122.6431941,45.5238454],[-122.6431903,45.5238455],[-122.6431903,45.5239317],[-122.6432184,45.5239317],[-122.6432297,45.523939],[-122.643257,45.5239388],[-122.6432742,45.5239317],[-122.64333,45.5239317],[-122.6433299,45.5239021],[-122.643343,45.5239021]]},
]
footprints.use(FOOTPRINTS, name='Bowers, George W. and Hetty A., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='11000702'; AZ=270; EAVE=7.0; TOTAL=8.2; FRONT=0
b=B(REF,wall=(0.84, 0.8, 0.72),roof=(0.4, 0.38, 0.36),trim=(0.94, 0.92, 0.86),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)  # footprint-rooted flat roof + parapet/fascia
cap(b,EAVE-0.05) if False else None
panels(b,0,2,0.85,2.67,w=0.95,arch=False,door_at=1)  # edge 0 L=6.3m floor0
panels(b,0,2,4.35,6.17,w=0.95,arch=False,door_at=None)  # edge 0 L=6.3m floor1
panels(b,1,2,0.85,2.67,w=0.95,arch=False,door_at=None)  # edge 1 L=5.8m floor0
panels(b,1,2,4.35,6.17,w=0.95,arch=False,door_at=None)  # edge 1 L=5.8m floor1
panels(b,2,2,0.85,2.67,w=0.95,arch=False,door_at=None)  # edge 2 L=5.8m floor0
panels(b,2,2,4.35,6.17,w=0.95,arch=False,door_at=None)  # edge 2 L=5.8m floor1
panels(b,3,3,0.85,2.67,w=0.95,arch=False,door_at=None)  # edge 3 L=9.5m floor0
panels(b,3,3,4.35,6.17,w=0.95,arch=False,door_at=None)  # edge 3 L=9.5m floor1
panels(b,8,1,0.85,2.67,w=0.95,arch=False,door_at=None)  # edge 8 L=4.4m floor0
panels(b,8,1,4.35,6.17,w=0.95,arch=False,door_at=None)  # edge 8 L=4.4m floor1
panels(b,9,1,0.85,2.67,w=0.95,arch=False,door_at=None)  # edge 9 L=3.3m floor0
panels(b,9,1,4.35,6.17,w=0.95,arch=False,door_at=None)  # edge 9 L=3.3m floor1
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.62,h=3.2,depth=1.8,ncols=3,roof_mat='trim')
porch_cols(b,FRONT,width_frac=0.62,h=6.6,depth=1.8,ncols=3,roof_mat='trim')
band2(b,6.9,7.5,'trim',0.24)
bay(b,FRONT,t=0.5,w=3.6,depth=1.6,h0=3.35,h1=3.65,mat='trim')  # render1 fix: balcony deck slab between porch tiers
# Independent reviewer fix (tranche27, separate agent): porch/balcony narrowed to SW-quadrant documented extent, dark slabs lightened to stucco, balcony deck reduced
finish(b,EAVE,TOTAL,['1910 Classical Revival poured-concrete stucco foursquare 2st raised basement, porch+balcony SW quadrant both stories, colossal Ionic columns, bracketed dentil metal cornice, butterfly roof, double-hung/casement sash; embedded photos porch/balcony','Queue footprint 114m2 height 8.5 floors 2 score 45.0 front edge 0 (W)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
