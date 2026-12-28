#!/usr/bin/env python3
# 90000839 Ducey, Elizabeth, House, Portland -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: English Cottage stucco 28x42ft steep hip to 1st ceiling, large front gable, garage notch low hip, brick chimney, small dormers, rear octagonal towers; photo west/side.
# Footprint-rooted on Overture GERS 2a876780-ead0-4dd1-a0f3-55f22163b447 (queue area 193 m2, height 6.1, floors 2, score 78.2).
import sys,math; sys.path.insert(0,'pipeline/manual')
from _oregon_builder import B
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='90000839'; AZ=270; EAVE=5.6; TOTAL=9.0; FLOORS=2
b=B(REF,wall=(0.88, 0.84, 0.76),roof=(0.36, 0.32, 0.28),trim=(0.7, 0.62, 0.52),accent=(0.4, 0.34, 0.28))
FRONT=front_edge(b,AZ)
# longest edge facing within 60deg of AZ (segmented facade fix)
cands=[]
for i,(a,c) in enumerate(b.edges()):
 L=math.hypot(c[0]-a[0],c[1]-a[1]); n,_=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
 d=min(abs(eaz-AZ),360-abs(eaz-AZ))
 if d<60 and L>2.5: cands.append((L,i))
if cands: FRONT=max(cands)[1]
a,c=b.edges()[FRONT]; NORM,_=b.outward(a,c); _L=math.hypot(c[0]-a[0],c[1]-a[1]); EDGE_DIR=[(c[0]-a[0])/_L,(c[1]-a[1])/_L]
b.walls(EAVE)
band(b,0,0.45,'stone',0.1)
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR,hip=True)
openings(b,FRONT,FLOORS,EAVE,spacing=3.0,w=1.05,arch=False,storefront=False,win_h=1.45)
dormers_front(b,FRONT,2,EAVE,TOTAL)
bay_front(b,FRONT,1,EAVE,0.5,2.8)
chimneys(b,1,TOTAL)
# independent review fix: DEMOTED publishable->held: footprint 193m2/19x16m vs Sec7 28x42ft (109m2) rectangle, oversize/merged; front gable pediment added to held model
pediment_front(b,FRONT,EAVE,TOTAL-0.3,0.6,0.9)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer
finish(b,EAVE,TOTAL,evidence='English Cottage stucco 28x42ft steep hip to 1st ceiling, large front gable, garage notch low hip, brick chimney, small dormers, rear octagonal towers; photo west/side',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=True,held_reason='HELD footprint 193m2/19x16m vs nomination 28x42ft house (109m2) merges oversize mass; needs rematch/split',mismatch='footprint-oversize-vs-nomination-dimensions',materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 6.1')
