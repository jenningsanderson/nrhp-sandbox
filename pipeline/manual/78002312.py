import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='78002312'
# Dosch, Henry E., House, Portland — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 2st Rural Vernacular, original 40x33ft + additions, main gable full length, south symmetrical facade central+2 wall dormers, flat full-width porch, balcony, shingle gables/dormers; photo house porch dormers
b=B(REF,wall=(0.82, 0.78, 0.68),roof=(0.42, 0.38, 0.34),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.26, 0.22))
EAVE=6.0; TOTAL=8.8; FLOORS=2
FRONT=front_edge(b,213)  # principal facade azimuth ~213deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=False,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=3.4,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
porch_front(b,FRONT,0.94,2.2,min(3.1,EAVE*0.7),5)
dormers_front(b,FRONT,3,EAVE,TOTAL)
balconies_front(b,FRONT,max(2,FLOORS),EAVE,3)
chimneys(b,1,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): DEMOTED publishable->held: footprint 296m2/bbox 23x25m vs Sec7 original house 40x33ft=122m2 plus one-story wings; render2 is a long bar merging additions/secondary mass, needs rematch/splitting. Large central wall dormer with balcony door and flat full-width porch posts added per Sec7; held flag set
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
gablet(b,FRONT,0.5,3.4,EAVE*0.5,TOTAL+0.2)
_x,_y=_fp(0.5,1.15); b.box('trim',_x,_y,3.15,4.05,3.0,0.1,yaw=_yaw)
for _t in (0.08,0.3,0.7,0.92):
 _x,_y=_fp(_t,2.05); b.box('trim',_x,_y,0,2.9,0.26,0.26)
AZ=(180-213-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 2st Rural Vernacular, original 40x33ft + additions, main gable full length, south symmetrical facade central+2 wall dormers, flat full-width porch, balcony, shingle gables/dormers; photo house porch dormers','Queue footprint 296m2 height 6.1 score 65.1 front azimuth ~213'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=True,held_reason='Footprint 296m2 bbox 23x25m vs nomination original house 40x33ft=122m2 plus one-story wings/sunroom; oversize/merges secondary mass, needs rematch/splitting (independent review demotion)',mismatch='footprint-oversize',az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
