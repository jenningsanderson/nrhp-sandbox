#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 81000482 Rice, Napoleon, House, Roseburg -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Queen Anne 2st shiplap, steep hip main volume gable wings, NW bow window wrap veranda turret conical patterned roof, shingle band; photo turret front
# Footprint-rooted on Overture GERS f9b28743-124d-4455-804c-916b309d39ec (queue area 95 m2, height 4.196766376495361, floors None, score 34.3). Front edge 3 (11.1 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'f9b28743-124d-4455-804c-916b309d39ec','version':2,
  'outline':[[-123.3429882,43.2063195],[-123.3429439,43.2063894],[-123.3430686,43.2064313],[-123.3431129,43.2063615],[-123.3429882,43.2063195]]},
]
footprints.use(FOOTPRINTS, name='Rice, Napoleon, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='81000482'; AZ=-55; EAVE=6.2; TOTAL=9.8; FRONT=3
b=B(REF,wall=(0.9, 0.88, 0.82),roof=(0.34, 0.3, 0.28),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)
panels(b,0,3,0.85,2.40,w=0.95,arch=False)  # edge 0 L=8.5m floor0
panels(b,0,3,3.65,5.20,w=0.95,arch=False)  # edge 0 L=8.5m floor1
panels(b,1,3,0.85,2.40,w=0.95,arch=False)  # edge 1 L=11.1m floor0
panels(b,1,3,3.65,5.20,w=0.95,arch=False)  # edge 1 L=11.1m floor1
panels(b,2,3,0.85,2.40,w=0.95,arch=False)  # edge 2 L=8.5m floor0
panels(b,2,3,3.65,5.20,w=0.95,arch=False)  # edge 2 L=8.5m floor1
panels(b,3,3,0.85,2.40,w=0.95,arch=False,door_at=1)  # edge 3 L=11.1m floor0
panels(b,3,3,3.65,5.20,w=0.95,arch=False)  # edge 3 L=11.1m floor1
turret(b,b.pts[FRONT][0],b.pts[FRONT][1],r=1.7,h=7.4,spire=3.0); porch_cols(b,FRONT,width_frac=0.75,h=2.9,depth=1.9,ncols=5)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised gablet feature(s) from Section 7/photo
gablet(b,FRONT,t=0.75,w=2.8,h0=5.6,h=9.4); band2(b,3.05,3.4,'accent',0.14)
# Independent reviewer fix (tranche29, separate agent): azimuth to front turret/veranda, turret glass band broken, bow window added
bay(b,FRONT,t=0.35,w=2.4,depth=0.8,h0=0.3,h1=3.0); band2(b,3.1,3.45,'wall',0.18)
finish(b,EAVE,TOTAL,['Queen Anne 2st shiplap, steep hip main volume gable wings, NW bow window wrap veranda turret conical patterned roof, shingle band; photo turret front','Queue footprint 95m2 height 4.196766376495361 floors None score 34.3 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
