#!/usr/bin/env python3
# 07000842 Costanzo Family House, Portland -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 2.5st American Foursquare Craftsman 34x28ft, SE front hip wide eaves hip dormers, concrete basement; photos distant/garage wall.
# Footprint-rooted on Overture GERS 6bc212f2-e10b-46c6-8999-618f1735a1f5 (queue area 157 m2, height 5.1, floors 1, score 78.4).
import sys,math; sys.path.insert(0,'pipeline/manual')
from _oregon_builder import B
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='07000842'; AZ=135; EAVE=7.0; TOTAL=9.6; FLOORS=2
b=B(REF,wall=(0.82, 0.76, 0.66),roof=(0.38, 0.35, 0.32),trim=(0.92, 0.89, 0.82),accent=(0.4, 0.35, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.0,w=1.05,arch=False,storefront=False,win_h=1.6)
porch_front(b,FRONT,0.6,2.0,3.2,4)
dormers_front(b,FRONT,2,EAVE,TOTAL)
chimneys(b,1,TOTAL)
# independent review fix: held confirmed (footprint merges garage/terrace vs 34x28ft house); concrete basement band on held model
band(b,0,1.1,'stone',0.15)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer
finish(b,EAVE,TOTAL,evidence='2.5st American Foursquare Craftsman 34x28ft, SE front hip wide eaves hip dormers, concrete basement; photos distant/garage wall',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=True,held_reason='HELD footprint 157m2 vs 34x28ft house (89m2) merges hillside double garage/terrace; needs rematch/split',mismatch='footprint-merged-garage',materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 5.1')
