#!/usr/bin/env python3
# 87000400 Nichols House, Dayton -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 1.5st rectangular Nichols house shiplap gable wide bargeboard, hip front porch turned posts, shed rear addition; photo front.
# Footprint-rooted on Overture GERS a28cd932-aa40-474b-80da-2b95208637fc (queue area 505 m2, height 5.010599136352539, floors None, score 78.3).
import sys,math; sys.path.insert(0,'pipeline/manual')
from _oregon_builder import B
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='87000400'; AZ=90; EAVE=4.4; TOTAL=6.8; FLOORS=1
b=B(REF,wall=(0.8, 0.74, 0.64),roof=(0.38, 0.35, 0.32),trim=(0.92, 0.89, 0.82),accent=(0.4, 0.35, 0.3))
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
b.gable_roof(EAVE,TOTAL,axis=NORM)
openings(b,FRONT,FLOORS,EAVE,spacing=3.0,w=1.0,arch=False,storefront=False,win_h=1.45)
porch_front(b,FRONT,0.88,2.3,2.9,4)
chimneys(b,1,TOTAL)
# independent review fix: held confirmed (505m2 shared GERS with 87000340 church, merges house+church); porch widened on held model
pediment_front(b,FRONT,EAVE,TOTAL-0.5,0.5,0.7)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer
finish(b,EAVE,TOTAL,evidence='1.5st rectangular Nichols house shiplap gable wide bargeboard, hip front porch turned posts, shed rear addition; photo front',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=True,held_reason='HELD footprint 505m2/28x42m shared GERS with 87000340 Dayton Methodist Church, merges house+church/block vs small house; needs split/rematch',mismatch='footprint-merged-shared-gers',materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 5.010599136352539')
