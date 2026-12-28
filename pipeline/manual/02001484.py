#!/usr/bin/env python3
# 02001484 Clarke--Mossman House, Portland -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: c1893 Colonial Revival Classic Box 2st symmetrical square volume, full-width/wraparound porch, dormers, decorative entrance pediment, paired double-hung sash, weatherboard half-timber/stucco, brick foundation; photo porch + hip + dormer
# Footprint-rooted on Overture GERS 6c458e43-a305-4ab0-bbe7-30b36b754d2a (queue area 305 m2, height 3.1, floors 1, score 45.0). Front edge 17 (E, 10.3 m).
import sys,math
sys.path.insert(0,'pipeline/manual')
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='02001484'; AZ=90; EAVE=6.4; TOTAL=9.6; FRONT=17
b=B(REF,wall=(0.86, 0.82, 0.72),roof=(0.4, 0.36, 0.32),trim=(0.94, 0.92, 0.86),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)  # footprint-rooted hipped roof
panels(b,0,2,0.85,2.51,w=0.95,arch=False,door_at=None)  # edge 0 L=5.4m floor0
panels(b,0,2,4.05,5.71,w=0.95,arch=False,door_at=None)  # edge 0 L=5.4m floor1
panels(b,1,3,0.85,2.51,w=0.95,arch=False,door_at=None)  # edge 1 L=8.6m floor0
panels(b,1,3,4.05,5.71,w=0.95,arch=False,door_at=None)  # edge 1 L=8.6m floor1
panels(b,2,2,0.85,2.51,w=0.95,arch=False,door_at=None)  # edge 2 L=6.2m floor0
panels(b,2,2,4.05,5.71,w=0.95,arch=False,door_at=None)  # edge 2 L=6.2m floor1
panels(b,3,1,0.85,2.51,w=1.25,arch=False,door_at=None)  # edge 3 L=4.6m floor0
panels(b,3,1,4.05,5.71,w=1.25,arch=False,door_at=None)  # edge 3 L=4.6m floor1
panels(b,6,2,0.85,2.51,w=0.95,arch=False,door_at=None)  # edge 6 L=5.5m floor0
panels(b,6,2,4.05,5.71,w=0.95,arch=False,door_at=None)  # edge 6 L=5.5m floor1
panels(b,7,2,0.85,2.51,w=0.95,arch=False,door_at=None)  # edge 7 L=6.0m floor0
panels(b,7,2,4.05,5.71,w=0.95,arch=False,door_at=None)  # edge 7 L=6.0m floor1
panels(b,8,2,0.85,2.51,w=0.95,arch=False,door_at=None)  # edge 8 L=6.9m floor0
panels(b,8,2,4.05,5.71,w=0.95,arch=False,door_at=None)  # edge 8 L=6.9m floor1
panels(b,9,1,0.85,2.51,w=0.95,arch=False,door_at=None)  # edge 9 L=2.8m floor0
panels(b,9,1,4.05,5.71,w=0.95,arch=False,door_at=None)  # edge 9 L=2.8m floor1
panels(b,10,2,0.85,2.51,w=0.95,arch=False,door_at=None)  # edge 10 L=5.4m floor0
panels(b,10,2,4.05,5.71,w=0.95,arch=False,door_at=None)  # edge 10 L=5.4m floor1
panels(b,12,2,0.85,2.51,w=0.95,arch=False,door_at=None)  # edge 12 L=5.9m floor0
panels(b,12,2,4.05,5.71,w=0.95,arch=False,door_at=None)  # edge 12 L=5.9m floor1
panels(b,14,1,0.85,2.51,w=1.25,arch=False,door_at=None)  # edge 14 L=4.6m floor0
panels(b,14,1,4.05,5.71,w=1.25,arch=False,door_at=None)  # edge 14 L=4.6m floor1
panels(b,17,3,0.85,2.51,w=0.95,arch=False,door_at=1)  # edge 17 L=10.3m floor0
panels(b,17,3,4.05,5.71,w=0.95,arch=False,door_at=None)  # edge 17 L=10.3m floor1
panels(b,18,3,0.85,2.51,w=0.95,arch=False,door_at=None)  # edge 18 L=11.1m floor0
panels(b,18,3,4.05,5.71,w=0.95,arch=False,door_at=None)  # edge 18 L=11.1m floor1
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.75,h=3.0,depth=2.1,ncols=5)
dormer(b,b.cx+3.5,b.cy,7.4,w=1.4,d=1.4,h=1.3,yaw=1.57)
band2(b,0.0,0.6,'brick',0.12)
gablet(b,FRONT,t=0.5,w=2.8,h0=6.2,h=9.3)  # render1 fix: entrance pediment over porch centre
# Independent reviewer fix (tranche27, separate agent): held confirmed; buried low gablet raised to pedimented hip dormer per Sec7/photo, porch narrowed
finish(b,EAVE,TOTAL,['c1893 Colonial Revival Classic Box 2st symmetrical square volume, full-width/wraparound porch, dormers, decorative entrance pediment, paired double-hung sash, weatherboard half-timber/stucco, brick foundation; photo porch + hip + dormer','Queue footprint 305m2 height 3.1 floors 1 score 45.0 front edge 17 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Footprint 305m2 bbox24.6x19.4m vs Classic Box house+porch (~150m2); merges later garage/master-suite addition; needs rematch/split'],materials=None,held=True,held_reason='Footprint 305m2 bbox24.6x19.4m vs Classic Box house+porch (~150m2); merges later garage/master-suite addition; needs rematch/split',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
