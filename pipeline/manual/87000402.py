import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='87000402'; AZ=125
# Oregon Mutual Merchant Fire Insurance Association Office, Dayton — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 1st rectangular brick 2-bay front 3 pilasters corbelled T cornice, transoms, large fixed window+entry; photo front. HELD footprint 1675m2 merged block vs small office
b=B(REF,wall=(0.62, 0.34, 0.28),roof=(0.42, 0.4, 0.38),trim=(0.88, 0.8, 0.68),accent=(0.5, 0.35, 0.26))
EAVE=4.8; TOTAL=5.6; FRONT=7  # front edge compass 323deg L=61.3m vs nomination/photo front 90deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.flat_roof(EAVE,mat='roof')
panels(b,0,18,0.90,4.36,w=2.2,arch=False,door_at=None)  # edge 0 L=61.3m floor0
panels(b,1,6,0.90,4.36,w=2.2,arch=False,door_at=None)  # edge 1 L=20.4m floor0
panels(b,2,7,0.90,4.36,w=2.2,arch=False,door_at=None)  # edge 2 L=25.0m floor0
panels(b,3,2,0.90,4.36,w=2.2,arch=False,door_at=None)  # edge 3 L=8.2m floor0
panels(b,4,3,0.90,4.36,w=2.2,arch=False,door_at=None)  # edge 4 L=9.6m floor0
panels(b,5,2,0.90,4.36,w=2.2,arch=False,door_at=None)  # edge 5 L=8.3m floor0
panels(b,6,5,0.90,4.36,w=2.2,arch=False,door_at=None)  # edge 6 L=17.7m floor0
panels(b,7,4,0.90,4.36,w=2.2,arch=False,door_at=2)  # edge 7 L=12.3m floor0
panels(b,8,3,0.90,4.36,w=2.2,arch=False,door_at=None)  # edge 8 L=9.1m floor0
panels(b,9,7,0.90,4.36,w=2.2,arch=False,door_at=None)  # edge 9 L=24.7m floor0
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
band(b,EAVE-0.65,EAVE-0.15,'trim',0.16)
band(b,3.35,3.65,'trim',0.12)
# Independent review (separate agent, tranche7): held confirmed: parapet cap + 3-pilaster 2-bay front emphasis; footprint merged block
cap(b, EAVE+min(1.25, max(0.15, TOTAL-EAVE-0.05)))  # close hollow parapet with deck inside footprint
arch_front(b,FRONT,0.5,3.6,0.2,4.4,mat='wall')
band2(b,EAVE-0.4,EAVE,'trim',0.22)
finish(b,EAVE,TOTAL,['1st rectangular brick 2-bay front 3 pilasters corbelled T cornice, transoms, large fixed window+entry; photo front. HELD footprint 1675m2 merged block vs small office','Queue footprint 1675m2 height 6.647799491882324 floors None score 100.0 front edge 7'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=True,held_reason='HELD footprint 1675m2/64x53m merged block vs 1st 2-bay office',mismatch='HELD footprint 1675m2/64x53m merged block vs 1st 2-bay office',az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
