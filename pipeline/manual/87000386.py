#!/usr/bin/env python3
# 87000386 McNamar Building, Dayton -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 1st red brick McNamar 2-bay asymmetrical storefront, parapet dentil/soldier/corbels cornice, transoms; photo Ferry St/Sportsmans Club.
# Footprint-rooted on Overture GERS b8b16bb9-26c6-4c09-9528-859d21f71ba2 (queue area 1675 m2, height 6.647799491882324, floors None, score 78.4).
import sys,math; sys.path.insert(0,'pipeline/manual')
from _oregon_builder import B
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='87000386'; AZ=50; EAVE=4.6; TOTAL=5.4; FLOORS=1
b=B(REF,wall=(0.62, 0.4, 0.32),roof=(0.4, 0.37, 0.34),trim=(0.85, 0.8, 0.72),accent=(0.25, 0.3, 0.45))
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
flat_roof2(b,EAVE)
openings(b,FRONT,FLOORS,EAVE,spacing=4.0,w=2.0,arch=False,storefront=True,win_h=2.2)
crests(b,FRONT,EAVE,6)
awning_front(b,FRONT,3.4,0.9,1.4)
# independent review fix: held confirmed (1675m2 merged Dayton block, shared-GERS trap); parapet cornice band on held model
band(b,EAVE-0.55,EAVE-0.05,'trim',0.2)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer
finish(b,EAVE,TOTAL,evidence='1st red brick McNamar 2-bay asymmetrical storefront, parapet dentil/soldier/corbels cornice, transoms; photo Ferry St/Sportsmans Club',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=True,held_reason='HELD footprint 1675m2/64x53m merged Dayton block shared with 87000402/87000335/87000363 vs 1st 2-bay store; needs split/rematch',mismatch='footprint-merged-block-shared-gers',materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 6.647799491882324')
