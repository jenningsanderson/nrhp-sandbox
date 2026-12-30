#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 82003731 Ax Billy Department Store, Eugene -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: 1910 Ax Billy department store 2-story+mezzanine cream-white terra cotta brick Commercial Style, 80ft Willamette/160ft E10th, 4 bays display+entrance, Chicago windows 2nd, corbeled entablature dentil frieze, central parapet crests both facades; photos corner
# Footprint-rooted on Overture GERS 6539530b-dba1-4622-b1e1-403349471c62 (queue area 1223 m2, height None, floors 3, score 37.6). Front edge 1 (W, 24.6 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'6539530b-dba1-4622-b1e1-403349471c62','version':1,
  'outline':[[-123.0920123,44.0491229],[-123.0926299,44.0491241],[-123.0926307,44.0489015],[-123.0920131,44.0489004],[-123.0920123,44.0491229]]},
]
footprints.use(FOOTPRINTS, name='Ax Billy Department Store')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='82003731'; AZ=-95; EAVE=9.2; TOTAL=10.4; FRONT=1
b=B(REF,wall=(0.88, 0.84, 0.76),roof=(0.44, 0.42, 0.4),trim=(0.94, 0.92, 0.88),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.flat_roof(EAVE)  # flat roof + parapet/fascia
cap(b,EAVE-0.05,mat='roof',off=0.05)
panels(b,0,14,0.25,4.10,w=2.40,arch=False,door_at=None)  # edge 0 L=49.4m floor0
panels(b,0,14,5.70,8.50,w=1.55,arch=False,door_at=None)  # edge 0 L=49.4m floor1
panels(b,1,6,0.25,4.10,w=2.40,arch=False,door_at=None)  # edge 1 L=24.6m floor0
panels(b,1,6,5.70,8.50,w=1.55,arch=False,door_at=None)  # edge 1 L=24.6m floor1
panels(b,2,14,0.25,4.10,w=2.40,arch=False,door_at=None)  # edge 2 L=49.4m floor0
panels(b,2,14,5.70,8.50,w=1.55,arch=False,door_at=None)  # edge 2 L=49.4m floor1
panels(b,3,7,0.25,4.10,w=2.40,arch=False,door_at=None)  # edge 3 L=24.6m floor0
panels(b,3,7,5.70,8.50,w=1.55,arch=False,door_at=None)  # edge 3 L=24.6m floor1
# render1 fix: parapet crest/storefront too subtle; enlarged crest and glazing
band2(b,8.65,9.15,'trim',off=0.18)  # cornice/belt course
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); b.box('trim',(_a[0]+_c[0])/2+_n[0]*0.2,(_a[1]+_c[1])/2+_n[1]*0.2,9.40,10.66,6.0,0.5,yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]))  # parapet crest
# independent review fix: azimuth to SW Willamette/10th corner; Chicago windows and display storefront panels enlarged to photo scale, parapet crest retained
finish(b,EAVE,TOTAL,['1910 Ax Billy department store 2-story+mezzanine cream-white terra cotta brick Commercial Style, 80ft Willamette/160ft E10th, 4 bays display+entrance, Chicago windows 2nd, corbeled entablature dentil frieze, central parapet crests both facades; photos corner', 'Queue footprint 1223m2 height None floors 3 score 37.6 front edge 1 (W)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
