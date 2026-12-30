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
 {'gersId':'c922e944-3968-410d-ade4-d0c2c8b27ef6','version':2,
  'outline':[[-123.083317,45.218439],[-123.083228,45.218502],[-123.083361,45.218597],[-123.083451,45.218534],[-123.083317,45.218439]]},
]
footprints.use(FOOTPRINTS, name='Berry--Sigler Investment Property')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='87000368'; AZ=45
# Berry--Sigler Investment Property, Dayton - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Bungalow 1st+attic rectangular, gable front with window bank, hip dormer, hip front porch turned Tuscan columns, T&G+shingle siding; photo front+plat
# Footprint rooted: queue area 148m2 height 4.8207502365112305 floors None score 75.8 front edge 1 (normal 0deg) GERS c922e944-3968-410d-ade4-d0c2c8b27ef6
b=B(REF,wall=(0.85, 0.82, 0.74),roof=(0.25, 0.23, 0.22),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=3.6; TOTAL=6.4; FRONT=1
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
gable_prism(b,-0.36,1.74,9.52,14.26,EAVE,TOTAL,axis='x',over=0.38,yaw=0.782)  # gable ridge 45deg
panels(b,0,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=9.9m floor0
panels(b,1,4,0.85,2.55,w=1.05,arch=False,door_at=2,doors=None)  # edge 1 L=14.8m floor0
panels(b,2,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=9.9m floor0
panels(b,3,4,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=14.9m floor0
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
b.porch(FRONT,width_frac=0.72,h=3.20,depth=1.9)  # front porch/portico
_x,_y=_fp(0.50,-1.1); dormer(b,_x,_y,3.95,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 1
b.chimney(-2.32-b.cx,3.70-b.cy,7.25)  # chimney 1 on ridge
# Independent review (tranche18, separate agent, did not sculpt): hip front porch with Tuscan columns token-sized; full columned porch added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
porch_cols(b,FRONT,width_frac=0.86,h=3.05,depth=2.35,ncols=6); band2(b,EAVE-0.35,EAVE,'trim',0.15)

finish(b,EAVE,TOTAL,['Bungalow 1st+attic rectangular, gable front with window bank, hip dormer, hip front porch turned Tuscan columns, T&G+shingle siding; photo front+plat','Queue footprint 148m2 height 4.8207502365112305 floors None score 75.8 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 4.8207502365112305')
