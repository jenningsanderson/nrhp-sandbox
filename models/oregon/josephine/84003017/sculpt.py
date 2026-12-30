#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 84003017 Grant Pass City Hall and Fire Station, Grants Pass -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: 2-story white plastic-brick City Hall/Fire Station 50x60ft final design, classical entablature porch Doric columns, 6/1 sash, hose tower reduced 6ft above roof; footprint 1108m2/52x43m merged block
# Footprint-rooted on Overture GERS 148bed6d-e577-4e8a-b96a-d4730efa9948 (queue area 1108 m2, height 4.978896141052246, floors None, score 34.9). Front edge 1 (62deg, 33.0 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'148bed6d-e577-4e8a-b96a-d4730efa9948','version':2,
  'outline':[[-123.3301358,42.4391835],[-123.3300533,42.4393446],[-123.3304289,42.4394494],[-123.3303907,42.4395239],[-123.3305699,42.4395738],[-123.3306902,42.439339],[-123.3304766,42.4392794],[-123.3304882,42.4392569],[-123.3303239,42.4392111],[-123.3303127,42.4392329],[-123.3301358,42.4391835]]},
]
footprints.use(FOOTPRINTS, name='Grant Pass City Hall and Fire Station')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='84003017'; AZ=134; EAVE=7.4; TOTAL=10.8; FRONT=1
b=B(REF,wall=(0.88, 0.86, 0.82),roof=(0.42, 0.4, 0.38),trim=(0.92, 0.9, 0.86),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)  # flat roof + parapet per nomination/photo
panels(b,0,6,1.0,3.0,w=0.95,arch=False,door_at=None)  # edge 0 L=19.1m floor0
panels(b,0,6,4.6,6.6,w=0.95,arch=False,door_at=None)  # edge 0 L=19.1m floor1
panels(b,1,10,1.0,3.0,w=1.1,arch=False,door_at=5)  # edge 1 L=33.0m floor0
panels(b,1,10,4.6,6.6,w=1.1,arch=False,door_at=None)  # edge 1 L=33.0m floor1
panels(b,2,3,1.0,3.0,w=0.95,arch=False,door_at=None)  # edge 2 L=8.8m floor0
panels(b,2,3,4.6,6.6,w=0.95,arch=False,door_at=None)  # edge 2 L=8.8m floor1
panels(b,3,5,1.0,3.0,w=0.95,arch=False,door_at=None)  # edge 3 L=15.7m floor0
panels(b,3,5,4.6,6.6,w=0.95,arch=False,door_at=None)  # edge 3 L=15.7m floor1
panels(b,4,8,1.0,3.0,w=1.1,arch=False,door_at=None)  # edge 4 L=27.8m floor0
panels(b,4,8,4.6,6.6,w=1.1,arch=False,door_at=None)  # edge 4 L=27.8m floor1
panels(b,5,6,1.0,3.0,w=0.95,arch=False,door_at=None)  # edge 5 L=18.7m floor0
panels(b,5,6,4.6,6.6,w=0.95,arch=False,door_at=None)  # edge 5 L=18.7m floor1
panels(b,6,1,1.0,3.0,w=0.95,arch=False,door_at=None)  # edge 6 L=2.7m floor0
panels(b,6,1,4.6,6.6,w=0.95,arch=False,door_at=None)  # edge 6 L=2.7m floor1
panels(b,7,4,1.0,3.0,w=0.95,arch=False,door_at=None)  # edge 7 L=14.4m floor0
panels(b,7,4,4.6,6.6,w=0.95,arch=False,door_at=None)  # edge 7 L=14.4m floor1
panels(b,8,1,1.0,3.0,w=0.95,arch=False,door_at=None)  # edge 8 L=2.6m floor0
panels(b,8,1,4.6,6.6,w=0.95,arch=False,door_at=None)  # edge 8 L=2.6m floor1
panels(b,9,5,1.0,3.0,w=0.95,arch=False,door_at=None)  # edge 9 L=15.5m floor0
panels(b,9,5,4.6,6.6,w=0.95,arch=False,door_at=None)  # edge 9 L=15.5m floor1
# bespoke features from nomination/photo: 2-story white plastic-brick City Hall/Fire Station 50x60ft final design, classical entablature porch Doric columns, 6/1 sash, hose tower reduced 6ft above roof
porch_cols(b,FRONT,width_frac=0.35,h=3.6,depth=1.8,ncols=2)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- turret(b,b.cx+6,b.cy-4,r=1.8,h=10.0,spire=0.8,n=4)
turret(b,b.cx+6,b.cy-4,r=1.8,h=10.0,spire=0.8,n=4)
# independent reviewer (tranche26, did not sculpt): hose-tower total corrected, azimuth to porch front; held confirmed (1108m2 vs 50x60ft city hall)
finish(b,EAVE,TOTAL,['2-story white plastic-brick City Hall/Fire Station 50x60ft final design, classical entablature porch Doric columns, 6/1 sash, hose tower reduced 6ft above roof; footprint 1108m2/52x43m merged block','Queue footprint 1108m2 height 4.978896141052246 floors None score 34.9 front edge 1 (62deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W','HELD: footprint-merged-or-wrong: 1108m2/52x43m vs 50x60ft (~279m2) city hall'],materials=None,held=True,held_reason='footprint-merged-or-wrong: 1108m2/52x43m vs 50x60ft (~279m2) city hall',mismatch='footprint-merged-or-wrong: 1108m2/52x43m vs 50x60ft (~279m2) city hall',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
