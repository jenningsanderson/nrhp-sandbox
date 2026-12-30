#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 86003179 Polk County Bank, Monmouth -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Queen Anne brick bank 1st 22x100ft, polygonal domed corner tower, Diocletian round-arch entrance, tall sash stone lintels; photo domed tower corner
# Footprint-rooted on Overture GERS f28a593d-1d26-411d-b3af-8355f1d73ebb (queue area 670 m2, height 5.8281941413879395, floors None, score 34.3). Front edge 3 (26.5 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'f28a593d-1d26-411d-b3af-8355f1d73ebb','version':2,
  'outline':[[-123.2335207,44.8484465],[-123.2335216,44.848219],[-123.2331863,44.8482184],[-123.2331854,44.8484459],[-123.2335207,44.8484465]]},
]
footprints.use(FOOTPRINTS, name='Polk County Bank')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='86003179'; AZ=150; EAVE=5.2; TOTAL=6.0; FRONT=3
b=B(REF,wall=(0.56, 0.34, 0.28),roof=(0.34, 0.36, 0.38),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.flat_roof(EAVE); cap(b,EAVE+0.02)
panels(b,0,7,0.85,2.40,w=1.15,arch=True)  # edge 0 L=25.1m floor0
panels(b,1,8,0.85,2.40,w=1.15,arch=True)  # edge 1 L=26.5m floor0
panels(b,2,7,0.85,2.40,w=1.15,arch=True)  # edge 2 L=25.1m floor0
panels(b,3,8,0.85,2.40,w=1.15,arch=True,door_at=4)  # edge 3 L=26.5m floor0
# reviewer: floating turret removed; arch_front(b,FRONT,t=0.5,w=3.4,h0=0.1,h1=4.4)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised band2 feature(s) from Section 7/photo
band2(b,4.8,5.3,'trim',0.18); # reviewer: bay slab removed
# Independent reviewer fix (tranche29, separate agent): held confirmed; corner dome turret moved from floating interior point to front corner, bay glass slab removed, azimuth to front
turret(b,b.pts[FRONT][0],b.pts[FRONT][1],r=2.2,h=6.6,spire=2.6)
finish(b,EAVE,TOTAL,['Queen Anne brick bank 1st 22x100ft, polygonal domed corner tower, Diocletian round-arch entrance, tall sash stone lintels; photo domed tower corner','Queue footprint 670m2 height 5.8281941413879395 floors None score 34.3 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Footprint 670m2 25x27m block vs 22x100ft (204m2) bank; merges adjacent brick buildings, needs rematch'],materials=None,held=True,held_reason='Footprint 670m2 25x27m block vs 22x100ft (204m2) bank; merges adjacent brick buildings, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
