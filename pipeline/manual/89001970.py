#!/usr/bin/env python3
# 89001970 Gedamke, William, House, Gresham -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: 2-story Queen Anne cottage tri-gabled ell 25x40ft, patterned shingles 2nd story, beveled bays jetties brackets, front porch in ell angle, central brick chimney octagonal window; footprint 704m2 merged
# Footprint-rooted on Overture GERS 9477ef93-4cd7-4efb-9fa3-c39ba3b24705 (queue area 704 m2, height 11.6, floors None, score 45.8). Front edge 3 (198deg, 19.2 m).
import sys,math
sys.path.insert(0,'pipeline/manual')
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='89001970'; AZ=335; EAVE=6.4; TOTAL=11.0; FRONT=3
b=B(REF,wall=(0.76, 0.66, 0.52),roof=(0.4, 0.36, 0.32),trim=(0.9, 0.86, 0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,10.2,hip=False)  # footprint-rooted gable per nomination/photo
panels(b,0,2,0.9,2.5,w=0.95,arch=False,door_at=None)  # edge 0 L=8.4m floor0
panels(b,0,2,3.9,5.5,w=0.95,arch=False,door_at=None)  # edge 0 L=8.4m floor1
panels(b,1,6,0.9,2.5,w=0.95,arch=False,door_at=None)  # edge 1 L=21.3m floor0
panels(b,1,6,3.9,5.5,w=0.95,arch=False,door_at=None)  # edge 1 L=21.3m floor1
panels(b,2,10,0.9,2.5,w=1.1,arch=False,door_at=None)  # edge 2 L=34.6m floor0
panels(b,2,10,3.9,5.5,w=1.1,arch=False,door_at=None)  # edge 2 L=34.6m floor1
panels(b,3,6,0.9,2.5,w=0.95,arch=False,door_at=3)  # edge 3 L=19.2m floor0
panels(b,3,6,3.9,5.5,w=0.95,arch=False,door_at=None)  # edge 3 L=19.2m floor1
panels(b,4,3,0.9,2.5,w=0.95,arch=False,door_at=None)  # edge 4 L=8.9m floor0
panels(b,4,3,3.9,5.5,w=0.95,arch=False,door_at=None)  # edge 4 L=8.9m floor1
panels(b,6,5,0.9,2.5,w=0.95,arch=False,door_at=None)  # edge 6 L=17.3m floor0
panels(b,6,5,3.9,5.5,w=0.95,arch=False,door_at=None)  # edge 6 L=17.3m floor1
# bespoke features from nomination/photo: 2-story Queen Anne cottage tri-gabled ell 25x40ft, patterned shingles 2nd story, beveled bays jetties brackets, front porch in ell angle, central brick chimney octagonal window
porch_cols(b,FRONT,width_frac=0.45,h=3.0,depth=1.9,ncols=4); bay(b,FRONT,t=0.75,w=2.4,depth=0.9,h0=0.3,h1=3.2); bay(b,FRONT,t=0.75,w=2.4,depth=0.9,h0=3.55,h1=6.0)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- gablet(b,FRONT,t=0.35,w=3.2,h0=6.0,h=10.0); chimney_at(b,b.cx,b.cy,11.0)
gablet(b,FRONT,t=0.35,w=3.2,h0=6.0,h=10.0); chimney_at(b,b.cx,b.cy,11.0)
# independent reviewer (tranche26, did not sculpt): beveled bay narrowed, chimney total corrected, azimuth to front; held confirmed (704m2 vs 25x40ft house)
finish(b,EAVE,TOTAL,['2-story Queen Anne cottage tri-gabled ell 25x40ft, patterned shingles 2nd story, beveled bays jetties brackets, front porch in ell angle, central brick chimney octagonal window; footprint 704m2 merged','Queue footprint 704m2 height 11.6 floors None score 45.8 front edge 3 (198deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W','HELD: footprint-merged-or-wrong: 704m2/21.5x34.8m vs house 25x40ft (~93m2)'],materials=None,held=True,held_reason='footprint-merged-or-wrong: 704m2/21.5x34.8m vs house 25x40ft (~93m2)',mismatch='footprint-merged-or-wrong: 704m2/21.5x34.8m vs house 25x40ft (~93m2)',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
