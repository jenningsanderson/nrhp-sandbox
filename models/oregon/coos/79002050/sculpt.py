#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 79002050 Reorganized Church of Latter Day Saints, Myrtle Point -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: Reorganized LDS domed church: oculus cupola ogee dome finial, louvered monitors bell-cast eaves, rounded south end projecting square bays peaked roofs; footprint 27m2 fragment vs dome in construction photo
# Footprint-rooted on Overture GERS 74028d85-0f00-44e7-966b-75d68339ef8d (queue area 27 m2, height 2.746478796005249, floors None, score 34.3). Front edge 2 (186deg, 3.9 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'74028d85-0f00-44e7-966b-75d68339ef8d','version':4,
  'outline':[[-124.1397692,43.0643984],[-124.1398169,43.064402],[-124.1398258,43.06434],[-124.1397781,43.0643363],[-124.1397692,43.0643984]]},
]
footprints.use(FOOTPRINTS, name='Reorganized Church of Latter Day Saints')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='79002050'; AZ=329; EAVE=5.0; TOTAL=12.2; FRONT=2
b=B(REF,wall=(0.86, 0.82, 0.74),roof=(0.48, 0.42, 0.34),trim=(0.92, 0.89, 0.82),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,10.5,hip=True)  # footprint-rooted hipped roof per nomination/photo
panels(b,0,1,1.2,3.6,w=1.25,arch=True,door_at=None)  # edge 0 L=3.9m floor0
panels(b,1,2,1.2,3.6,w=1.25,arch=True,door_at=None)  # edge 1 L=6.9m floor0
panels(b,2,1,1.2,3.6,w=1.25,arch=True,door_at=0)  # edge 2 L=3.9m floor0
panels(b,3,2,1.2,3.6,w=1.25,arch=True,door_at=None)  # edge 3 L=6.9m floor0
# bespoke features from nomination/photo: Reorganized LDS domed church: oculus cupola ogee dome finial, louvered monitors bell-cast eaves, rounded south end projecting square bays peaked roofs
belvedere(b,b.cx,b.cy,w=2.2,d=2.2,h0=8.6,h=10.6)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- turret(b,b.cx,b.cy,r=2.4,h=6.4,spire=3.4,n=14)
turret(b,b.cx,b.cy,r=2.4,h=6.4,spire=3.4,n=14)
# independent reviewer (tranche26, did not sculpt): dome/cupola total corrected; held confirmed (27m2 fragment vs domed church)
finish(b,EAVE,TOTAL,['Reorganized LDS domed church: oculus cupola ogee dome finial, louvered monitors bell-cast eaves, rounded south end projecting square bays peaked roofs; footprint 27m2 fragment vs dome in construction photo','Queue footprint 27m2 height 2.746478796005249 floors None score 34.3 front edge 2 (186deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W','HELD: footprint-fragment: 27m2/4.6x7.3m vs domed church shown in photos'],materials=None,held=True,held_reason='footprint-fragment: 27m2/4.6x7.3m vs domed church shown in photos',mismatch='footprint-fragment: 27m2/4.6x7.3m vs domed church shown in photos',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
