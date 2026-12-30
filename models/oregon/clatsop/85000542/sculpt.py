#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 85000542 US Post Office and Custom House, Astoria -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: 2-story raised-basement cut-stone Post Office/Custom House, 11-bay front fluted pilasters entablature balustraded parapet, hipped red-tile roof behind parapet; photo front
# Footprint-rooted on Overture GERS f00b5a28-bdc5-4b8c-adc1-9a442ff058cf (queue area 855 m2, height None, floors 2, score 55.0). Front edge 8 (156deg, 7.4 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'f00b5a28-bdc5-4b8c-adc1-9a442ff058cf','version':3,
  'outline':[[-123.8319792,46.1886942],[-123.832269,46.1886984],[-123.8324733,46.1887008],[-123.8325361,46.1887015],[-123.8325373,46.1886496],[-123.8324679,46.1886488],[-123.8324672,46.1885806],[-123.8322731,46.1885765],[-123.8322714,46.1885558],[-123.8321757,46.1885545],[-123.8321789,46.1886152],[-123.8321141,46.1886143],[-123.8321135,46.1886373],[-123.8319808,46.1886356],[-123.8319792,46.1886942]]},
]
footprints.use(FOOTPRINTS, name='US Post Office and Custom House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='85000542'; AZ=154; EAVE=9.5; TOTAL=12.5; FRONT=0
b=B(REF,wall=(0.78, 0.72, 0.62),roof=(0.62, 0.3, 0.22),trim=(0.88, 0.84, 0.74),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,12.5,hip=True)  # footprint-rooted hipped roof per nomination/photo
panels(b,0,7,1.2,3.4,w=0.95,arch=False,door_at=None)  # edge 0 L=22.3m floor0
panels(b,0,7,5.4,7.8,w=0.95,arch=False,door_at=None)  # edge 0 L=22.3m floor1
panels(b,1,5,1.2,3.4,w=0.95,arch=False,door_at=None)  # edge 1 L=15.7m floor0
panels(b,1,5,5.4,7.8,w=0.95,arch=False,door_at=None)  # edge 1 L=15.7m floor1
panels(b,2,1,1.2,3.4,w=0.95,arch=False,door_at=None)  # edge 2 L=4.8m floor0
panels(b,2,1,5.4,7.8,w=0.95,arch=False,door_at=None)  # edge 2 L=4.8m floor1
panels(b,3,2,1.2,3.4,w=0.95,arch=False,door_at=None)  # edge 3 L=5.7m floor0
panels(b,3,2,5.4,7.8,w=0.95,arch=False,door_at=None)  # edge 3 L=5.7m floor1
panels(b,4,2,1.2,3.4,w=0.95,arch=False,door_at=None)  # edge 4 L=5.3m floor0
panels(b,4,2,5.4,7.8,w=0.95,arch=False,door_at=None)  # edge 4 L=5.3m floor1
panels(b,5,2,1.2,3.4,w=0.95,arch=False,door_at=None)  # edge 5 L=7.5m floor0
panels(b,5,2,5.4,7.8,w=0.95,arch=False,door_at=None)  # edge 5 L=7.5m floor1
panels(b,6,4,1.2,3.4,w=0.95,arch=False,door_at=None)  # edge 6 L=15.0m floor0
panels(b,6,4,5.4,7.8,w=0.95,arch=False,door_at=None)  # edge 6 L=15.0m floor1
panels(b,8,2,1.2,3.4,w=0.95,arch=False,door_at=1)  # edge 8 L=7.4m floor0
panels(b,8,2,5.4,7.8,w=0.95,arch=False,door_at=None)  # edge 8 L=7.4m floor1
panels(b,9,2,1.2,3.4,w=0.95,arch=False,door_at=None)  # edge 9 L=6.7m floor0
panels(b,9,2,5.4,7.8,w=0.95,arch=False,door_at=None)  # edge 9 L=6.7m floor1
panels(b,10,1,1.2,3.4,w=0.95,arch=False,door_at=None)  # edge 10 L=5.0m floor0
panels(b,10,1,5.4,7.8,w=0.95,arch=False,door_at=None)  # edge 10 L=5.0m floor1
panels(b,11,1,1.2,3.4,w=0.95,arch=False,door_at=None)  # edge 11 L=2.5m floor0
panels(b,11,1,5.4,7.8,w=0.95,arch=False,door_at=None)  # edge 11 L=2.5m floor1
panels(b,12,3,1.2,3.4,w=0.95,arch=False,door_at=None)  # edge 12 L=10.2m floor0
panels(b,12,3,5.4,7.8,w=0.95,arch=False,door_at=None)  # edge 12 L=10.2m floor1
panels(b,13,2,1.2,3.4,w=0.95,arch=False,door_at=None)  # edge 13 L=6.5m floor0
panels(b,13,2,5.4,7.8,w=0.95,arch=False,door_at=None)  # edge 13 L=6.5m floor1
# bespoke features from nomination/photo: 2-story raised-basement cut-stone Post Office/Custom House, 11-bay front fluted pilasters entablature balustraded parapet, hipped red-tile roof behind parapet
band2(b,8.8,9.5,'trim',0.18)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- arch_front(b,0,t=0.94,w=3.4,h0=0.2,h1=4.4)
arch_front(b,0,t=0.94,w=3.4,h0=0.2,h1=4.4)
# independent reviewer (tranche26, did not sculpt): front corrected to 11-bay north facade (was south notch segment): pilaster row + entablature band added, entry arch moved to facade centre and narrowed, azimuth to north front; hipped red-tile roof behind parapet retained
[b.box('trim',x,7.15,0.4,8.8,0.55,0.35) for x in (-19,-15,-11,-7,-3,1,5,9,13,17,20)]  # fluted pilasters, 11-bay north front
band2(b,4.55,4.95,'trim',0.14)
finish(b,EAVE,TOTAL,['2-story raised-basement cut-stone Post Office/Custom House, 11-bay front fluted pilasters entablature balustraded parapet, hipped red-tile roof behind parapet; photo front','Queue footprint 855m2 height None floors 2 score 55.0 front edge 8 (156deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
