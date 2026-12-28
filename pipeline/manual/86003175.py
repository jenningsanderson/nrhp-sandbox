#!/usr/bin/env python3
# 86003175 Benson Hotel, Portland -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 12st French Renaissance Benson Hotel 1913, red brick/off-white terra cotta, elaborate copper/green-tile mansard, V-plan light court, Broadway entrance; historic rendering east/north
# Footprint-rooted on Overture GERS 6b6bd3c3-57ed-4c65-b8dc-f9dc702b1f02 (queue area 1834 m2, height 47.0, floors 2, score 65.0). Front edge 1 (E, 61.4 m).
import sys,math
sys.path.insert(0,'pipeline/manual')
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='86003175'; AZ=125; EAVE=38.0; TOTAL=47.0; FRONT=1
b=B(REF,wall=(0.55, 0.34, 0.28),roof=(0.3, 0.42, 0.36),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)  # footprint-rooted hip (render1 prism overhung on diagonal plans)
panels(b,0,5,0.85,2.69,w=0.95,arch=False,door_at=None)  # edge 0 L=18.7m floor0
panels(b,0,5,4.02,5.85,w=0.95,arch=False,door_at=None)  # edge 0 L=18.7m floor1
panels(b,0,5,7.18,9.02,w=0.95,arch=False,door_at=None)  # edge 0 L=18.7m floor2
panels(b,0,5,10.35,12.19,w=0.95,arch=False,door_at=None)  # edge 0 L=18.7m floor3
panels(b,0,5,13.52,15.35,w=0.95,arch=False,door_at=None)  # edge 0 L=18.7m floor4
panels(b,0,5,16.68,18.52,w=0.95,arch=False,door_at=None)  # edge 0 L=18.7m floor5
panels(b,0,5,19.85,21.69,w=0.95,arch=False,door_at=None)  # edge 0 L=18.7m floor6
panels(b,0,5,23.02,24.85,w=0.95,arch=False,door_at=None)  # edge 0 L=18.7m floor7
panels(b,0,5,26.18,28.02,w=0.95,arch=False,door_at=None)  # edge 0 L=18.7m floor8
panels(b,0,5,29.35,31.19,w=0.95,arch=False,door_at=None)  # edge 0 L=18.7m floor9
panels(b,0,5,32.52,34.35,w=0.95,arch=False,door_at=None)  # edge 0 L=18.7m floor10
panels(b,0,5,35.68,37.52,w=0.95,arch=True,door_at=None)  # edge 0 L=18.7m floor11
panels(b,1,11,0.85,2.69,w=1.35,arch=False,door_at=5)  # edge 1 L=61.4m floor0
panels(b,1,11,4.02,5.85,w=0.95,arch=False,door_at=None)  # edge 1 L=61.4m floor1
panels(b,1,11,7.18,9.02,w=0.95,arch=False,door_at=None)  # edge 1 L=61.4m floor2
panels(b,1,11,10.35,12.19,w=0.95,arch=False,door_at=None)  # edge 1 L=61.4m floor3
panels(b,1,11,13.52,15.35,w=0.95,arch=False,door_at=None)  # edge 1 L=61.4m floor4
panels(b,1,11,16.68,18.52,w=0.95,arch=False,door_at=None)  # edge 1 L=61.4m floor5
panels(b,1,11,19.85,21.69,w=0.95,arch=False,door_at=None)  # edge 1 L=61.4m floor6
panels(b,1,11,23.02,24.85,w=0.95,arch=False,door_at=None)  # edge 1 L=61.4m floor7
panels(b,1,11,26.18,28.02,w=0.95,arch=False,door_at=None)  # edge 1 L=61.4m floor8
panels(b,1,11,29.35,31.19,w=0.95,arch=False,door_at=None)  # edge 1 L=61.4m floor9
panels(b,1,11,32.52,34.35,w=0.95,arch=False,door_at=None)  # edge 1 L=61.4m floor10
panels(b,1,11,35.68,37.52,w=0.95,arch=True,door_at=None)  # edge 1 L=61.4m floor11
panels(b,2,9,0.85,2.69,w=0.95,arch=False,door_at=None)  # edge 2 L=29.7m floor0
panels(b,2,9,4.02,5.85,w=0.95,arch=False,door_at=None)  # edge 2 L=29.7m floor1
panels(b,2,9,7.18,9.02,w=0.95,arch=False,door_at=None)  # edge 2 L=29.7m floor2
panels(b,2,9,10.35,12.19,w=0.95,arch=False,door_at=None)  # edge 2 L=29.7m floor3
panels(b,2,9,13.52,15.35,w=0.95,arch=False,door_at=None)  # edge 2 L=29.7m floor4
panels(b,2,9,16.68,18.52,w=0.95,arch=False,door_at=None)  # edge 2 L=29.7m floor5
panels(b,2,9,19.85,21.69,w=0.95,arch=False,door_at=None)  # edge 2 L=29.7m floor6
panels(b,2,9,23.02,24.85,w=0.95,arch=False,door_at=None)  # edge 2 L=29.7m floor7
panels(b,2,9,26.18,28.02,w=0.95,arch=False,door_at=None)  # edge 2 L=29.7m floor8
panels(b,2,9,29.35,31.19,w=0.95,arch=False,door_at=None)  # edge 2 L=29.7m floor9
panels(b,2,9,32.52,34.35,w=0.95,arch=False,door_at=None)  # edge 2 L=29.7m floor10
panels(b,2,9,35.68,37.52,w=0.95,arch=True,door_at=None)  # edge 2 L=29.7m floor11
panels(b,3,4,0.85,2.69,w=0.95,arch=False,door_at=None)  # edge 3 L=13.8m floor0
panels(b,3,4,4.02,5.85,w=0.95,arch=False,door_at=None)  # edge 3 L=13.8m floor1
panels(b,3,4,7.18,9.02,w=0.95,arch=False,door_at=None)  # edge 3 L=13.8m floor2
panels(b,3,4,10.35,12.19,w=0.95,arch=False,door_at=None)  # edge 3 L=13.8m floor3
panels(b,3,4,13.52,15.35,w=0.95,arch=False,door_at=None)  # edge 3 L=13.8m floor4
panels(b,3,4,16.68,18.52,w=0.95,arch=False,door_at=None)  # edge 3 L=13.8m floor5
panels(b,3,4,19.85,21.69,w=0.95,arch=False,door_at=None)  # edge 3 L=13.8m floor6
panels(b,3,4,23.02,24.85,w=0.95,arch=False,door_at=None)  # edge 3 L=13.8m floor7
panels(b,3,4,26.18,28.02,w=0.95,arch=False,door_at=None)  # edge 3 L=13.8m floor8
panels(b,3,4,29.35,31.19,w=0.95,arch=False,door_at=None)  # edge 3 L=13.8m floor9
panels(b,3,4,32.52,34.35,w=0.95,arch=False,door_at=None)  # edge 3 L=13.8m floor10
panels(b,3,4,35.68,37.52,w=0.95,arch=True,door_at=None)  # edge 3 L=13.8m floor11
panels(b,4,5,0.85,2.69,w=0.95,arch=False,door_at=None)  # edge 4 L=17.3m floor0
panels(b,4,5,4.02,5.85,w=0.95,arch=False,door_at=None)  # edge 4 L=17.3m floor1
panels(b,4,5,7.18,9.02,w=0.95,arch=False,door_at=None)  # edge 4 L=17.3m floor2
panels(b,4,5,10.35,12.19,w=0.95,arch=False,door_at=None)  # edge 4 L=17.3m floor3
panels(b,4,5,13.52,15.35,w=0.95,arch=False,door_at=None)  # edge 4 L=17.3m floor4
panels(b,4,5,16.68,18.52,w=0.95,arch=False,door_at=None)  # edge 4 L=17.3m floor5
panels(b,4,5,19.85,21.69,w=0.95,arch=False,door_at=None)  # edge 4 L=17.3m floor6
panels(b,4,5,23.02,24.85,w=0.95,arch=False,door_at=None)  # edge 4 L=17.3m floor7
panels(b,4,5,26.18,28.02,w=0.95,arch=False,door_at=None)  # edge 4 L=17.3m floor8
panels(b,4,5,29.35,31.19,w=0.95,arch=False,door_at=None)  # edge 4 L=17.3m floor9
panels(b,4,5,32.52,34.35,w=0.95,arch=False,door_at=None)  # edge 4 L=17.3m floor10
panels(b,4,5,35.68,37.52,w=0.95,arch=True,door_at=None)  # edge 4 L=17.3m floor11
panels(b,5,9,0.85,2.69,w=0.95,arch=False,door_at=None)  # edge 5 L=30.3m floor0
panels(b,5,9,4.02,5.85,w=0.95,arch=False,door_at=None)  # edge 5 L=30.3m floor1
panels(b,5,9,7.18,9.02,w=0.95,arch=False,door_at=None)  # edge 5 L=30.3m floor2
panels(b,5,9,10.35,12.19,w=0.95,arch=False,door_at=None)  # edge 5 L=30.3m floor3
panels(b,5,9,13.52,15.35,w=0.95,arch=False,door_at=None)  # edge 5 L=30.3m floor4
panels(b,5,9,16.68,18.52,w=0.95,arch=False,door_at=None)  # edge 5 L=30.3m floor5
panels(b,5,9,19.85,21.69,w=0.95,arch=False,door_at=None)  # edge 5 L=30.3m floor6
panels(b,5,9,23.02,24.85,w=0.95,arch=False,door_at=None)  # edge 5 L=30.3m floor7
panels(b,5,9,26.18,28.02,w=0.95,arch=False,door_at=None)  # edge 5 L=30.3m floor8
panels(b,5,9,29.35,31.19,w=0.95,arch=False,door_at=None)  # edge 5 L=30.3m floor9
panels(b,5,9,32.52,34.35,w=0.95,arch=False,door_at=None)  # edge 5 L=30.3m floor10
panels(b,5,9,35.68,37.52,w=0.95,arch=True,door_at=None)  # edge 5 L=30.3m floor11
panels(b,6,3,0.85,2.69,w=0.95,arch=False,door_at=None)  # edge 6 L=11.0m floor0
panels(b,6,3,4.02,5.85,w=0.95,arch=False,door_at=None)  # edge 6 L=11.0m floor1
panels(b,6,3,7.18,9.02,w=0.95,arch=False,door_at=None)  # edge 6 L=11.0m floor2
panels(b,6,3,10.35,12.19,w=0.95,arch=False,door_at=None)  # edge 6 L=11.0m floor3
panels(b,6,3,13.52,15.35,w=0.95,arch=False,door_at=None)  # edge 6 L=11.0m floor4
panels(b,6,3,16.68,18.52,w=0.95,arch=False,door_at=None)  # edge 6 L=11.0m floor5
panels(b,6,3,19.85,21.69,w=0.95,arch=False,door_at=None)  # edge 6 L=11.0m floor6
panels(b,6,3,23.02,24.85,w=0.95,arch=False,door_at=None)  # edge 6 L=11.0m floor7
panels(b,6,3,26.18,28.02,w=0.95,arch=False,door_at=None)  # edge 6 L=11.0m floor8
panels(b,6,3,29.35,31.19,w=0.95,arch=False,door_at=None)  # edge 6 L=11.0m floor9
panels(b,6,3,32.52,34.35,w=0.95,arch=False,door_at=None)  # edge 6 L=11.0m floor10
panels(b,6,3,35.68,37.52,w=0.95,arch=True,door_at=None)  # edge 6 L=11.0m floor11
# render1 fix: mansard hip and terra-cotta bands strengthened; merged-addition held flag retained
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
band2(b,37.45,37.88,'trim',0.20)
band2(b,2.99,3.35,'accent',0.16)
# reviewer: floating awning removed
arch_front(b,FRONT,t=0.5,w=3.00,h0=0.15,h1=6.00)
# Independent reviewer fix (tranche25, separate agent): held confirmed; 50m floating awning removed, entry arch reduced, terra-cotta capital/base bands added
band2(b,5.80,6.40,'trim',0.18)  # reviewer: 2-story terra-cotta base belt (Sec7)
band2(b,35.80,36.60,'trim',0.18)  # reviewer: capital/entablature below mansard
finish(b,EAVE,TOTAL,['12st French Renaissance Benson Hotel 1913, red brick/off-white terra cotta, elaborate copper/green-tile mansard, V-plan light court, Broadway entrance; historic rendering east/north','Queue footprint 1834m2 height 47.0 floors 2 score 65.0 front edge 1 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Footprint 1834m2 includes 1959 southern addition on 100x200ft parcel; 1913 nominated block is 100x100ft V-plan, merged mass needs split/rematch'],materials=None,held=True,held_reason='Footprint 1834m2 includes 1959 southern addition on 100x200ft parcel; 1913 nominated block is 100x100ft V-plan, merged mass needs split/rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
