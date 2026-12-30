#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 04000616 Nerdrum--Conrad House, Coos Bay -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 2.5st Craftsman/American Foursquare stucco, flared hip roof, 3 hipped dormers, off-center east entry portico, oriel windows south, full-height brick chimney; historic photo front
# Footprint-rooted on Overture GERS 6aedbd51-8261-43bf-87ae-98dd56d0025e (queue area 235 m2, height 6.048153877258301, floors None, score 77.3). Front edge 3 (E, 12.4 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'6aedbd51-8261-43bf-87ae-98dd56d0025e','version':2,
  'outline':[[-124.2177858,43.3585031],[-124.2180181,43.3585051],[-124.21802,43.3583927],[-124.2177877,43.3583906],[-124.2177858,43.3585031]]},
]
footprints.use(FOOTPRINTS, name='Nerdrum--Conrad House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='04000616'; AZ=125; EAVE=7.2; TOTAL=10.4; FRONT=3
b=B(REF,wall=(0.78, 0.72, 0.6),roof=(0.36, 0.33, 0.3),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)  # footprint-rooted hip (render1 prism overhung on diagonal plans)
panels(b,0,6,0.85,2.24,w=0.95,arch=False,door_at=None)  # edge 0 L=18.8m floor0
panels(b,0,6,3.25,4.64,w=0.95,arch=False,door_at=None)  # edge 0 L=18.8m floor1
panels(b,0,6,5.65,6.85,w=0.95,arch=False,door_at=None)  # edge 0 L=18.8m floor2
panels(b,1,4,0.85,2.24,w=0.95,arch=False,door_at=None)  # edge 1 L=12.4m floor0
panels(b,1,4,3.25,4.64,w=0.95,arch=False,door_at=None)  # edge 1 L=12.4m floor1
panels(b,1,4,5.65,6.85,w=0.95,arch=False,door_at=None)  # edge 1 L=12.4m floor2
panels(b,2,6,0.85,2.24,w=0.95,arch=False,door_at=None)  # edge 2 L=18.8m floor0
panels(b,2,6,3.25,4.64,w=0.95,arch=False,door_at=None)  # edge 2 L=18.8m floor1
panels(b,2,6,5.65,6.85,w=0.95,arch=False,door_at=None)  # edge 2 L=18.8m floor2
panels(b,3,4,0.85,2.24,w=0.95,arch=False,door_at=2)  # edge 3 L=12.4m floor0
panels(b,3,4,3.25,4.64,w=0.95,arch=False,door_at=None)  # edge 3 L=12.4m floor1
panels(b,3,4,5.65,6.85,w=0.95,arch=False,door_at=None)  # edge 3 L=12.4m floor2
# render1 fix: dormers/oriels missing; dormers, bay and chimney added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.40,h=3.00,depth=2.0,ncols=4,t_off=0.18)  # reviewer: off-center entry portico
dormer(b,4.87,-4.04,6.65,w=2.2,d=1.45,h=1.5,yaw=3.129)
dormer(b,4.94,1.43,6.65,w=2.2,d=1.45,h=1.5,yaw=3.129)
# reviewer: no full-height front bay in photo
chimney_at(b,2.24,4.60,11.10,s=0.80)  # reviewer: full-height chimney on north elevation
# Independent reviewer fix (tranche25, separate agent): DEMOTED by reviewer; entry portico narrowed/off-center, bay removed, dormers enlarged, chimney to north elevation
finish(b,EAVE,TOTAL,['2.5st Craftsman/American Foursquare stucco, flared hip roof, 3 hipped dormers, off-center east entry portico, oriel windows south, full-height brick chimney; historic photo front','Queue footprint 235m2 height 6.048153877258301 floors None score 77.3 front edge 3 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=True,held_reason='Footprint 235m2 rectangle about 18.8x12.7m contradicts nomination 32x54ft plan (161m2, 9.8x16.5m); merges house with garage/carport/driveway mass, needs rematch/split',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
