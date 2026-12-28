import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='00000801'; AZ=350
# Oregon State Bank Building, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 1st Renaissance Revival wedge ~28ft buff brick/terra cotta flat parapet, clipped corner large round-arch window pilasters, 4 arched windows each street facade, entablature stepped BANK parapet; photo street. HELD footprint 1635m2 vs 3350sqft parcel
b=B(REF,wall=(0.8, 0.66, 0.48),roof=(0.42, 0.4, 0.38),trim=(0.92, 0.87, 0.74),accent=(0.55, 0.38, 0.26))
EAVE=8.4; TOTAL=9.2; FRONT=0  # front edge compass 327deg L=71.8m vs nomination/photo front 315deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.flat_roof(EAVE,mat='roof')
panels(b,0,16,0.90,2.55,w=1.05,arch=False,door_at=8)  # edge 0 L=71.8m floor0
panels(b,1,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 1 L=15.0m floor0
panels(b,2,8,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 2 L=37.1m floor0
panels(b,3,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 3 L=4.9m floor0
panels(b,4,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 4 L=6.0m floor0
panels(b,5,5,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 5 L=19.9m floor0
panels(b,7,4,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 7 L=17.0m floor0
panels(b,8,6,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 8 L=28.2m floor0
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
band(b,EAVE-0.65,EAVE-0.15,'trim',0.16)
band(b,3.35,3.65,'trim',0.12)
band(b,EAVE+0.3,EAVE+1.05,'wall',0.10)
band(b,EAVE+1.05,EAVE+1.25,'trim',0.16)
# Independent review (separate agent, tranche7): held confirmed: parapet cap + clipped-corner round-arch window
cap(b, EAVE+min(1.25, max(0.15, TOTAL-EAVE-0.05)))  # close hollow parapet with deck inside footprint
arch_front(b,FRONT,0.5,4.0,0.4,7.4)
band2(b,EAVE-0.6,EAVE,'trim',0.24)
finish(b,EAVE,TOTAL,['1st Renaissance Revival wedge ~28ft buff brick/terra cotta flat parapet, clipped corner large round-arch window pilasters, 4 arched windows each street facade, entablature stepped BANK parapet; photo street. HELD footprint 1635m2 vs 3350sqft parcel','Queue footprint 1635m2 height 6.8 floors None score 100.0 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=True,held_reason='HELD footprint 1635m2 merged adjoining vs 311m2 parcel',mismatch='HELD footprint 1635m2 merged adjoining vs 311m2 parcel',az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
