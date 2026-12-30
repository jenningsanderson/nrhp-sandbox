#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 14000200 Oregon City Masonic Lodge, Oregon City -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: 1907 Oregon City Masonic Lodge 4st reinforced concrete rectangular two-part commercial 3-bay Main facade, retail storefronts tiled bulkheads recessed entries, symmetrical upper fenestration, curvilinear parapet 1907/1846 lodge name/symbol, cast Greek-key quoins keystones; photo rear concrete block + front drawing
# Footprint-rooted on Overture GERS 78b50d53-7aa6-4db3-9002-7ce5ba77ab26 (queue area 561 m2, height 17.6, floors None, score 45.0). Front edge 3 (E, 27.7 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'78b50d53-7aa6-4db3-9002-7ce5ba77ab26','version':1,
  'outline':[[-122.6084334,45.3582326],[-122.6083973,45.3581957],[-122.6082316,45.3580261],[-122.6080194,45.3581285],[-122.6082211,45.358335],[-122.6084334,45.3582326]]},
]
footprints.use(FOOTPRINTS, name='Oregon City Masonic Lodge')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='14000200'; AZ=90; EAVE=14.8; TOTAL=17.2; FRONT=3
b=B(REF,wall=(0.86, 0.82, 0.74),roof=(0.4, 0.38, 0.36),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)  # footprint-rooted flat roof + parapet/fascia
cap(b,EAVE-0.05) if False else None
panels(b,0,1,0.85,2.77,w=1.25,arch=False,door_at=None)  # edge 0 L=5.0m floor0
panels(b,0,1,4.55,6.47,w=1.25,arch=False,door_at=None)  # edge 0 L=5.0m floor1
panels(b,0,1,8.25,10.17,w=1.25,arch=False,door_at=None)  # edge 0 L=5.0m floor2
panels(b,0,1,11.95,13.87,w=1.25,arch=False,door_at=None)  # edge 0 L=5.0m floor3
panels(b,1,7,0.85,2.77,w=0.95,arch=False,door_at=None)  # edge 1 L=22.8m floor0
panels(b,1,7,4.55,6.47,w=0.95,arch=False,door_at=None)  # edge 1 L=22.8m floor1
panels(b,1,7,8.25,10.17,w=0.95,arch=False,door_at=None)  # edge 1 L=22.8m floor2
panels(b,1,7,11.95,13.87,w=0.95,arch=False,door_at=None)  # edge 1 L=22.8m floor3
panels(b,2,6,0.85,2.77,w=0.95,arch=False,door_at=None)  # edge 2 L=20.1m floor0
panels(b,2,6,4.55,6.47,w=0.95,arch=False,door_at=None)  # edge 2 L=20.1m floor1
panels(b,2,6,8.25,10.17,w=0.95,arch=False,door_at=None)  # edge 2 L=20.1m floor2
panels(b,2,6,11.95,13.87,w=0.95,arch=False,door_at=None)  # edge 2 L=20.1m floor3
panels(b,3,8,0.85,2.77,w=0.95,arch=False,door_at=4)  # edge 3 L=27.7m floor0
panels(b,3,8,4.55,6.47,w=0.95,arch=False,door_at=None)  # edge 3 L=27.7m floor1
panels(b,3,8,8.25,10.17,w=0.95,arch=False,door_at=None)  # edge 3 L=27.7m floor2
panels(b,3,8,11.95,13.87,w=0.95,arch=False,door_at=None)  # edge 3 L=27.7m floor3
panels(b,4,6,0.85,2.77,w=0.95,arch=False,door_at=None)  # edge 4 L=20.1m floor0
panels(b,4,6,4.55,6.47,w=0.95,arch=False,door_at=None)  # edge 4 L=20.1m floor1
panels(b,4,6,8.25,10.17,w=0.95,arch=False,door_at=None)  # edge 4 L=20.1m floor2
panels(b,4,6,11.95,13.87,w=0.95,arch=False,door_at=None)  # edge 4 L=20.1m floor3
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
band2(b,3.9,4.25,'trim',0.18)
band2(b,14.2,15.4,'trim',0.22)
arch_front(b,FRONT,t=0.5,w=3.4,h0=15.0,h1=16.8)
bay(b,FRONT,t=0.5,w=5.5,depth=0.8,h0=15.2,h1=17.0,mat='trim')  # render1 fix: curvilinear central parapet crest
# Independent reviewer fix (tranche27, separate agent): retail storefronts and stone southern bay added, curvilinear parapet panel reduced
arch_front(b,FRONT,t=0.28,w=4.2,h0=0.15,h1=3.6)  # reviewer: retail storefront (embedded photo)
arch_front(b,FRONT,t=0.72,w=4.2,h0=0.15,h1=3.6)  # reviewer: retail storefront (embedded photo)
bay(b,FRONT,t=0.08,w=2.5,depth=0.4,h0=0.0,h1=3.8,mat='stone')  # reviewer: rock-faced stone southern bay (Sec7/photo)
finish(b,EAVE,TOTAL,['1907 Oregon City Masonic Lodge 4st reinforced concrete rectangular two-part commercial 3-bay Main facade, retail storefronts tiled bulkheads recessed entries, symmetrical upper fenestration, curvilinear parapet 1907/1846 lodge name/symbol, cast Greek-key quoins keystones; photo rear concrete block + front drawing','Queue footprint 561m2 height 17.6 floors None score 45.0 front edge 3 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
