#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 78002325 Dalles Carnegie Library, The Dalles -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: 1-story on high basement Beaux-Arts brick library 50x36ft +6x16ft temple-front entrance pavilion north, paired windows, concrete bond beam, tall brick flues both sides; footprint 307m2/27x24m ~1.8x stated plan
# Footprint-rooted on Overture GERS 2cfb2087-5a56-44d4-88d7-7c160ef0d214 (queue area 307 m2, height 4.806330680847168, floors None, score 34.2). Front edge 1 (33deg, 23.3 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'2cfb2087-5a56-44d4-88d7-7c160ef0d214','version':2,
  'outline':[[-121.1837761,45.6000888],[-121.1836843,45.6001876],[-121.1839361,45.6003021],[-121.184028,45.6002033],[-121.1837761,45.6000888]]},
]
footprints.use(FOOTPRINTS, name='Dalles Carnegie Library')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='78002325'; AZ=122; EAVE=5.6; TOTAL=9.0; FRONT=1
b=B(REF,wall=(0.56, 0.36, 0.28),roof=(0.4, 0.38, 0.36),trim=(0.86, 0.82, 0.74),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,8.4,hip=True)  # footprint-rooted hipped roof per nomination/photo
panels(b,0,4,0.7,1.9,w=1.25,arch=True,door_at=None)  # edge 0 L=13.1m floor0
panels(b,0,4,2.8,5.0,w=1.25,arch=True,door_at=None)  # edge 0 L=13.1m floor1
panels(b,1,7,0.7,1.9,w=1.25,arch=True,door_at=3)  # edge 1 L=23.3m floor0
panels(b,1,7,2.8,5.0,w=1.25,arch=True,door_at=None)  # edge 1 L=23.3m floor1
panels(b,2,4,0.7,1.9,w=1.25,arch=True,door_at=None)  # edge 2 L=13.1m floor0
panels(b,2,4,2.8,5.0,w=1.25,arch=True,door_at=None)  # edge 2 L=13.1m floor1
panels(b,3,7,0.7,1.9,w=1.25,arch=True,door_at=None)  # edge 3 L=23.3m floor0
panels(b,3,7,2.8,5.0,w=1.25,arch=True,door_at=None)  # edge 3 L=23.3m floor1
# bespoke features from nomination/photo: 1-story on high basement Beaux-Arts brick library 50x36ft +6x16ft temple-front entrance pavilion north, paired windows, concrete bond beam, tall brick flues both sides
gablet(b,FRONT,t=0.5,w=4.8,h0=4.6,h=8.6); arch_front(b,FRONT,t=0.5,w=2.4,h0=0.2,h1=4.4)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- chimney_at(b,b.cx-7,b.cy,9.0,s=0.8); chimney_at(b,b.cx+7,b.cy,9.0,s=0.8)
chimney_at(b,b.cx-7,b.cy,9.0,s=0.8); chimney_at(b,b.cx+7,b.cy,9.0,s=0.8)
# independent reviewer (tranche26, did not sculpt): flue total corrected, azimuth to temple-front pavilion; held confirmed (307m2 vs 50x36ft library)
finish(b,EAVE,TOTAL,['1-story on high basement Beaux-Arts brick library 50x36ft +6x16ft temple-front entrance pavilion north, paired windows, concrete bond beam, tall brick flues both sides; footprint 307m2/27x24m ~1.8x stated plan','Queue footprint 307m2 height 4.806330680847168 floors None score 34.2 front edge 1 (33deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W','HELD: footprint-merged-or-wrong: 307m2 with 23.3m edges vs library 50x36ft (~167m2) plus small pavilion'],materials=None,held=True,held_reason='footprint-merged-or-wrong: 307m2 with 23.3m edges vs library 50x36ft (~167m2) plus small pavilion',mismatch='footprint-merged-or-wrong: 307m2 with 23.3m edges vs library 50x36ft (~167m2) plus small pavilion',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
