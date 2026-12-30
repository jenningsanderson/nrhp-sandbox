#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80003312 New Redmond Hotel, Redmond -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: 3-story Georgian red-brick hotel 150x100ft, 15-bay 6th St front shopfronts, round-arched rusticated portal broken curvilinear parapet, 9-bay Evergreen side, stucco belt course flat roof; photo corner
# Footprint-rooted on Overture GERS 1621c7fb-3ac6-42d2-8620-61869a360fbf (queue area 1479 m2, height None, floors None, score 38.5). Front edge 3 (91deg, 45.7 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'1621c7fb-3ac6-42d2-8620-61869a360fbf','version':1,
  'outline':[[-121.1743417,44.2724851],[-121.1747417,44.2724866],[-121.1747417,44.2720761],[-121.1743317,44.2720718],[-121.1743417,44.2724851]]},
]
footprints.use(FOOTPRINTS, name='New Redmond Hotel')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='80003312'; AZ=66; EAVE=12.4; TOTAL=13.4; FRONT=3
b=B(REF,wall=(0.54, 0.32, 0.26),roof=(0.38, 0.36, 0.34),trim=(0.86, 0.82, 0.74),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)  # flat roof + parapet per nomination/photo
panels(b,0,9,0.5,3.4,w=1.1,arch=True,door_at=None)  # edge 0 L=31.9m floor0
panels(b,0,9,5.2,7.6,w=1.1,arch=True,door_at=None)  # edge 0 L=31.9m floor1
panels(b,0,9,9.2,11.6,w=1.1,arch=True,door_at=None)  # edge 0 L=31.9m floor2
panels(b,1,13,0.5,3.4,w=1.1,arch=True,door_at=None)  # edge 1 L=45.4m floor0
panels(b,1,13,5.2,7.6,w=1.1,arch=True,door_at=None)  # edge 1 L=45.4m floor1
panels(b,1,13,9.2,11.6,w=1.1,arch=True,door_at=None)  # edge 1 L=45.4m floor2
panels(b,2,10,0.5,3.4,w=1.1,arch=True,door_at=None)  # edge 2 L=32.7m floor0
panels(b,2,10,5.2,7.6,w=1.1,arch=True,door_at=None)  # edge 2 L=32.7m floor1
panels(b,2,10,9.2,11.6,w=1.1,arch=True,door_at=None)  # edge 2 L=32.7m floor2
panels(b,3,13,0.5,3.4,w=1.1,arch=True,door_at=6)  # edge 3 L=45.7m floor0
panels(b,3,13,5.2,7.6,w=1.1,arch=True,door_at=None)  # edge 3 L=45.7m floor1
panels(b,3,13,9.2,11.6,w=1.1,arch=True,door_at=None)  # edge 3 L=45.7m floor2
# bespoke features from nomination/photo: 3-story Georgian red-brick hotel 150x100ft, 15-bay 6th St front shopfronts, round-arched rusticated portal broken curvilinear parapet, 9-bay Evergreen side, stucco belt course flat roof
band2(b,4.2,4.7,'trim',0.18)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- arch_front(b,FRONT,t=0.42,w=3.4,h0=0.2,h1=4.6); gablet(b,FRONT,t=0.42,w=4.2,h0=12.2,h=13.4)
arch_front(b,FRONT,t=0.42,w=3.4,h0=0.2,h1=4.6); gablet(b,FRONT,t=0.42,w=4.2,h0=12.2,h=13.4)
# independent reviewer (tranche26, did not sculpt): shopfront glazing added, portal/broken parapet rescaled, azimuth to 6th St front
panels(b,FRONT,6,0.35,3.4,w=3.4,arch=False,door_at=None)  # ground shopfronts, 15-bay 6th St front
finish(b,EAVE,TOTAL,['3-story Georgian red-brick hotel 150x100ft, 15-bay 6th St front shopfronts, round-arched rusticated portal broken curvilinear parapet, 9-bay Evergreen side, stucco belt course flat roof; photo corner','Queue footprint 1479m2 height None floors None score 38.5 front edge 3 (91deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
