#!/usr/bin/env python3
# 74001703 Pleasant Grove Presbyterian Church, Salem -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: 1-story meetinghouse ~30ft square/24x28ft, medium gable shingle roof boxed eaves returns, 7x24ft hipped porch 4 chamfered posts two doors, 3 windows each side, brick ridge flue; footprint 1140m2 merged
# Footprint-rooted on Overture GERS b86785b9-b5d7-4f64-a8d1-ce2aaeaa4db1 (queue area 1140 m2, height 6.45662260055542, floors 3, score 45.0). Front edge 3 (65deg, 26.3 m).
import sys,math
sys.path.insert(0,'pipeline/manual')
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='74001703'; AZ=135; EAVE=3.8; TOTAL=7.4; FRONT=3
b=B(REF,wall=(0.9, 0.88, 0.84),roof=(0.46, 0.42, 0.36),trim=(0.94, 0.92, 0.88),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,6.8,hip=False)  # footprint-rooted gable per nomination/photo
panels(b,0,7,1.1,2.7,w=0.95,arch=False,door_at=None)  # edge 0 L=24.9m floor0
panels(b,1,13,1.1,2.7,w=1.1,arch=False,door_at=None)  # edge 1 L=45.4m floor0
panels(b,2,7,1.1,2.7,w=1.1,arch=False,door_at=None)  # edge 2 L=25.0m floor0
panels(b,3,8,1.1,2.7,w=1.1,arch=False,door_at=4)  # edge 3 L=26.3m floor0
panels(b,4,6,1.1,2.7,w=0.95,arch=False,door_at=None)  # edge 4 L=19.2m floor0
# bespoke features from nomination/photo: 1-story meetinghouse ~30ft square/24x28ft, medium gable shingle roof boxed eaves returns, 7x24ft hipped porch 4 chamfered posts two doors, 3 windows each side, brick ridge flue
porch_cols(b,FRONT,width_frac=0.7,h=2.8,depth=2.0,ncols=4)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- chimney_at(b,b.cx,b.cy,7.4,s=0.6)
chimney_at(b,b.cx,b.cy,7.4,s=0.6)
# independent reviewer (tranche26, did not sculpt): azimuth to porch front; held confirmed (1140m2 vs ~30ft-square meetinghouse)
finish(b,EAVE,TOTAL,['1-story meetinghouse ~30ft square/24x28ft, medium gable shingle roof boxed eaves returns, 7x24ft hipped porch 4 chamfered posts two doors, 3 windows each side, brick ridge flue; footprint 1140m2 merged','Queue footprint 1140m2 height 6.45662260055542 floors 3 score 45.0 front edge 3 (65deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W','HELD: footprint-merged-or-wrong: 1140m2/51x40m vs church ~30ft square (~84m2)'],materials=None,held=True,held_reason='footprint-merged-or-wrong: 1140m2/51x40m vs church ~30ft square (~84m2)',mismatch='footprint-merged-or-wrong: 1140m2/51x40m vs church ~30ft square (~84m2)',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
