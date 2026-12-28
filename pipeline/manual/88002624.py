#!/usr/bin/env python3
# 88002624 Comfort Station No. 68, Crater Lake -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: CCC rustic stone/wood 1-story comfort station 28x16ft, steep shake gable, massive native stone walls buttressed corners, board gable ends; footprint 676m2 shared duplicate GERS with No.72, Rim Village lodge-scale merged
# Footprint-rooted on Overture GERS 6050f7a4-d947-46c2-9231-200d023c9643 (queue area 676 m2, height 11.810019493103027, floors None, score 46.7). Front edge 2 (285deg, 6.2 m).
import sys,math
sys.path.insert(0,'pipeline/manual')
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='88002624'; AZ=277; EAVE=2.8; TOTAL=5.8; FRONT=2
b=B(REF,wall=(0.58, 0.54, 0.48),roof=(0.48, 0.4, 0.3),trim=(0.72, 0.62, 0.48),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,5.6,hip=False)  # footprint-rooted gable per nomination/photo
panels(b,2,2,1.1,2.0,w=0.95,arch=False,door_at=1)  # edge 2 L=6.2m floor0
panels(b,5,4,1.1,2.0,w=0.95,arch=False,door_at=None)  # edge 5 L=13.5m floor0
panels(b,6,2,1.1,2.0,w=0.95,arch=False,door_at=None)  # edge 6 L=6.0m floor0
panels(b,7,2,1.1,2.0,w=0.95,arch=False,door_at=None)  # edge 7 L=7.9m floor0
panels(b,8,2,1.1,2.0,w=0.95,arch=False,door_at=None)  # edge 8 L=6.7m floor0
panels(b,9,1,1.1,2.0,w=0.95,arch=False,door_at=None)  # edge 9 L=4.6m floor0
panels(b,10,2,1.1,2.0,w=0.95,arch=False,door_at=None)  # edge 10 L=7.6m floor0
panels(b,11,2,1.1,2.0,w=0.95,arch=False,door_at=None)  # edge 11 L=8.5m floor0
panels(b,12,1,1.1,2.0,w=0.95,arch=False,door_at=None)  # edge 12 L=2.8m floor0
panels(b,13,2,1.1,2.0,w=0.95,arch=False,door_at=None)  # edge 13 L=5.8m floor0
panels(b,14,5,1.1,2.0,w=0.95,arch=False,door_at=None)  # edge 14 L=17.4m floor0
panels(b,15,5,1.1,2.0,w=0.95,arch=False,door_at=None)  # edge 15 L=15.9m floor0
panels(b,16,6,1.1,2.0,w=0.95,arch=False,door_at=None)  # edge 16 L=18.8m floor0
panels(b,18,3,1.1,2.0,w=0.95,arch=False,door_at=None)  # edge 18 L=11.7m floor0
# bespoke features from nomination/photo: CCC rustic stone/wood 1-story comfort station 28x16ft, steep shake gable, massive native stone walls buttressed corners, board gable ends
band(b,0.0,1.6,'stone',0.12)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- gablet(b,FRONT,t=0.5,w=2.2,h0=2.6,h=5.8)
gablet(b,FRONT,t=0.5,w=2.2,h0=2.6,h=5.8)
# independent reviewer (tranche26, did not sculpt): azimuth to front; held confirmed (676m2 shared duplicate GERS vs 28x16ft station)
finish(b,EAVE,TOTAL,['CCC rustic stone/wood 1-story comfort station 28x16ft, steep shake gable, massive native stone walls buttressed corners, board gable ends; footprint 676m2 shared duplicate GERS with No.72, Rim Village lodge-scale merged','Queue footprint 676m2 height 11.810019493103027 floors None score 46.7 front edge 2 (285deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W','HELD: footprint-merged-duplicate: 676m2/37x44m same GERS as 88002625 vs station 28x16ft (~42m2)'],materials=None,held=True,held_reason='footprint-merged-duplicate: 676m2/37x44m same GERS as 88002625 vs station 28x16ft (~42m2)',mismatch='footprint-merged-duplicate: 676m2/37x44m same GERS as 88002625 vs station 28x16ft (~42m2)',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
