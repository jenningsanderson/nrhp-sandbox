# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys,math
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'cf26a724-59da-4a1f-b421-0810ed775d69','version':2,
  'outline':[[-123.3347689,42.4402228],[-123.3346901,42.4402227],[-123.33469,42.4402793],[-123.3347527,42.4402794],[-123.3347527,42.4403],[-123.3348385,42.4403],[-123.3348386,42.4401883],[-123.3348859,42.4401884],[-123.3348859,42.4401714],[-123.3347689,42.4401713],[-123.3347689,42.4402228]]},
]
footprints.use(FOOTPRINTS, name='Newell, Edwin, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='79002078'; AZ=135
# Newell, Edwin, House, Grants Pass - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Frame 2st T-plan drop siding, shingled gables, north front, porch+upper balcony inside corner, tall paired windows, kitchen ell+lean-to rear, 2 stove flues; photo N
# Footprint rooted: queue area 133m2 height 6.533694744110107 floors None score 75.0 front edge 4 (normal 90deg) GERS cf26a724-59da-4a1f-b421-0810ed775d69
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.25, 0.23, 0.22),trim=(0.28, 0.3, 0.28),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=6.8; TOTAL=10.0; FRONT=4
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
gable_prism(b,-0.20,0.46,13.37,15.12,EAVE,TOTAL,axis='x',over=0.38,yaw=1.570)  # main gable longest-edge axis 90deg
gable_prism(b,-0.20,0.46,8.37,6.26,EAVE-0.15,TOTAL-0.95,axis='x',over=0.32,yaw=3.141)  # cross gable
panels(b,0,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=6.5m floor0
panels(b,0,2,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=6.5m floor1
panels(b,1,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=6.3m floor0
panels(b,1,2,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=6.3m floor1
panels(b,2,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=5.2m floor0
panels(b,2,1,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=5.2m floor1
panels(b,4,2,0.85,2.55,w=1.05,arch=False,door_at=1,doors=None)  # edge 4 L=7.0m floor0
panels(b,4,2,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=7.0m floor1
panels(b,5,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=12.3m floor0
panels(b,5,3,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=12.3m floor1
panels(b,6,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 6 L=3.9m floor0
panels(b,6,1,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 6 L=3.9m floor1
panels(b,8,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 8 L=9.6m floor0
panels(b,8,3,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 8 L=9.6m floor1
panels(b,9,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 9 L=5.7m floor0
panels(b,9,2,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 9 L=5.7m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
b.porch(FRONT,width_frac=0.72,h=3.40,depth=1.9)  # front porch/portico
_x,_y=_fp(0.5,0.65); b.box('trim',_x,_y,3.54,3.76,min(L*0.55,6.0),1.3,yaw=fyaw)  # balcony slab
_x,_y=_fp(0.5,1.25); b.box('accent',_x,_y,3.76,4.59,min(L*0.55,6.0),0.09,yaw=fyaw)  # balcony rail
b.chimney(-0.20-b.cx,-3.52-b.cy,10.85)  # chimney 1 on ridge
b.chimney(-0.19-b.cx,4.44-b.cy,10.85)  # chimney 2 on ridge
# Independent review (tranche18, separate agent, did not sculpt): porch with upper balcony inside T corner token-sized; two-tier wide porch/balcony added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
porch_cols(b,FRONT,width_frac=1.4,h=3.2,depth=2.3,ncols=5); porch_cols(b,FRONT,width_frac=1.4,h=6.15,depth=1.6,ncols=5)

finish(b,EAVE,TOTAL,['Frame 2st T-plan drop siding, shingled gables, north front, porch+upper balcony inside corner, tall paired windows, kitchen ell+lean-to rear, 2 stove flues; photo N','Queue footprint 133m2 height 6.533694744110107 floors None score 75.0 front edge 4'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 6.533694744110107')
