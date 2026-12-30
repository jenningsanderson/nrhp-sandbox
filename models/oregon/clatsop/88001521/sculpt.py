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
 {'gersId':'1c89096c-8fea-436a-bad3-f241da07d689','version':2,
  'outline':[[-123.9220533,46.1685061],[-123.9220562,46.1684233],[-123.9219393,46.1684213],[-123.9219396,46.168412],[-123.9218886,46.1684112],[-123.9218882,46.1684208],[-123.9218033,46.1684194],[-123.9218009,46.1684854],[-123.9218003,46.168503],[-123.9218877,46.1685045],[-123.921887,46.1685239],[-123.9219715,46.1685248],[-123.9219687,46.168505],[-123.9220533,46.1685061]]},
]
footprints.use(FOOTPRINTS, name='Warren, Daniel Knight, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='88001521'
# Warren, Daniel Knight, House, Warrenton — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 2.5st Queen Anne/Eastlake shiplap 24x60ft, east front narrow gable vergeboard, wrap veranda, polygonal side bays, tall corbelled chimneys, segmental windows; photo tall gabled house veranda bay
b=B(REF,wall=(0.78, 0.72, 0.62),roof=(0.36, 0.33, 0.3),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.26, 0.22))
EAVE=7.4; TOTAL=10.6; FLOORS=3
FRONT=front_edge(b,91)  # principal facade azimuth ~91deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'perp'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=False,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=True,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
porch_front(b,FRONT,0.72,2.0,min(3.0,EAVE*0.62),4)
bay_front(b,FRONT,FLOORS,EAVE,side=0.72,size=2.8)
gablet(b,FRONT,0.50,2.4,EAVE*0.55,TOTAL)
chimneys(b,2,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): narrow east front gable/vergeboard and wrap veranda read as side block; enlarged front gablet, veranda posts and polygonal bay mullions added per Sec7/photo
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
gablet(b,FRONT,0.5,3.6,EAVE*0.4,TOTAL+0.4)
for _t in (0.14,0.32,0.68,0.86):
 _x,_y=_fp(_t,1.9); b.box('trim',_x,_y,0,3.1,0.22,0.22)
_x,_y=_fp(0.72,1.28); b.box('trim',_x,_y,0.9,6.4,0.16,0.14,yaw=_yaw)
AZ=(180-91-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 2.5st Queen Anne/Eastlake shiplap 24x60ft, east front narrow gable vergeboard, wrap veranda, polygonal side bays, tall corbelled chimneys, segmental windows; photo tall gabled house veranda bay','Queue footprint 199m2 height 8.072770118713379 score 62.1 front azimuth ~91'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
