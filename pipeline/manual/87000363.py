import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='87000363'; AZ=45
# Harris Building, Dayton - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Commercial brick 2st 60x70ft, symmetrical front 2 bays upper paired sash+transoms, storefront recessed central door, parapet+stringcourse, red painted brick white band; photo front+plat
# Footprint rooted: queue area 1675m2 height 6.647799491882324 floors None score 75.0 front edge 9 (normal 0deg) GERS b8b16bb9-26c6-4c09-9528-859d21f71ba2
# HELD: Footprint 1675m2/64x53m merges whole downtown block vs documented 60x70ft (390m2) Harris Building; modelled on footprint, needs rematch
b=B(REF,wall=(0.45, 0.22, 0.16),roof=(0.25, 0.23, 0.22),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=7.4; TOTAL=8.2; FRONT=9
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
b.flat_roof(EAVE)  # flat roof + parapet/fascia, footprint ear-clipped
panels(b,0,13,0.85,2.55,w=2.4,arch=False,door_at=None,doors=None)  # edge 0 L=61.3m floor0
panels(b,0,7,4.55,6.25,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=61.3m floor1
panels(b,1,4,0.85,2.55,w=2.4,arch=False,door_at=None,doors=None)  # edge 1 L=20.4m floor0
panels(b,1,6,4.55,6.25,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=20.4m floor1
panels(b,2,5,0.85,2.55,w=2.4,arch=False,door_at=None,doors=None)  # edge 2 L=25.0m floor0
panels(b,2,7,4.55,6.25,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=25.0m floor1
panels(b,3,2,0.85,2.55,w=2.4,arch=False,door_at=None,doors=None)  # edge 3 L=8.2m floor0
panels(b,3,2,4.55,6.25,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=8.2m floor1
panels(b,4,2,0.85,2.55,w=2.4,arch=False,door_at=None,doors=None)  # edge 4 L=9.6m floor0
panels(b,4,3,4.55,6.25,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=9.6m floor1
panels(b,5,2,0.85,2.55,w=2.4,arch=False,door_at=None,doors=None)  # edge 5 L=8.3m floor0
panels(b,5,2,4.55,6.25,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=8.3m floor1
panels(b,6,3,0.85,2.55,w=2.4,arch=False,door_at=None,doors=None)  # edge 6 L=17.7m floor0
panels(b,6,5,4.55,6.25,w=1.05,arch=False,door_at=None,doors=None)  # edge 6 L=17.7m floor1
panels(b,7,2,0.85,2.55,w=2.4,arch=False,door_at=None,doors=None)  # edge 7 L=12.3m floor0
panels(b,7,3,4.55,6.25,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=12.3m floor1
panels(b,8,2,0.85,2.55,w=2.4,arch=False,door_at=None,doors=None)  # edge 8 L=9.1m floor0
panels(b,8,3,4.55,6.25,w=1.05,arch=False,door_at=None,doors=None)  # edge 8 L=9.1m floor1
panels(b,9,5,0.85,2.55,w=2.4,arch=False,door_at=2,doors=None)  # edge 9 L=24.7m floor0
panels(b,9,7,4.55,6.25,w=1.05,arch=False,door_at=None,doors=None)  # edge 9 L=24.7m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
band(b,6.95,7.22,'trim',0.10)  # cornice/stringcourse
# Independent review (tranche18, separate agent, did not sculpt): held: storefront/parapet/stringcourse absent on merged block; storefront glazing, stringcourse band and flat cap added, hold retained
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
panels(b,FRONT,7,0.6,3.0,w=1.7,arch=False,door_at=3); band2(b,3.55,3.9,'trim',0.18); cap(b,TOTAL-0.12,'roof',0.10)

finish(b,EAVE,TOTAL,['Commercial brick 2st 60x70ft, symmetrical front 2 bays upper paired sash+transoms, storefront recessed central door, parapet+stringcourse, red painted brick white band; photo front+plat','Queue footprint 1675m2 height 6.647799491882324 floors None score 75.0 front edge 9'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=True,held_reason='Footprint 1675m2/64x53m merges whole downtown block vs documented 60x70ft (390m2) Harris Building; modelled on footprint, needs rematch',mismatch='footprint-merged-block',az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 6.647799491882324')
