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
 {'gersId':'fecd738e-f8bc-4fbe-8400-2fad94ec3171','version':2,
  'outline':[[-123.1090483,44.0559786],[-123.1094104,44.0559771],[-123.1094097,44.0558926],[-123.1092166,44.0558934],[-123.1092161,44.0558357],[-123.1090471,44.0558364],[-123.1090483,44.0559786]]},
]
footprints.use(FOOTPRINTS, name='Hayse Blacksmith Shop')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='80003335'; AZ=225
# Hayse Blacksmith Shop, Eugene - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Red Barn blacksmith 23x50ft rounded laminated roof, red shiplap, rolling doors N+W, 6/6 windows, rear shallow-gable+shed additions in footprint; photos aerial+W 1914
# Footprint rooted: queue area 359m2 height 5.117125034332275 floors 1 score 76.2 front edge 1 (normal 180deg) GERS fecd738e-f8bc-4fbe-8400-2fad94ec3171
b=B(REF,wall=(0.62, 0.24, 0.18),roof=(0.4, 0.36, 0.34),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=3.5; TOTAL=7.4; FRONT=1
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
# rounded barn roof: segmented barrel along longest axis 0deg over 29.0x15.7m
for _k in range(7):
 _a0=math.pi*_k/7; _a1=math.pi*(_k+1)/7
 _cx,_cy,_sx,_sy,_th=-2.34,-0.71,25.50,13.83,0.006
 def _bp(_u,_v,_h): return [_cx+math.cos(_th)*_u-math.sin(_th)*_v,_h,-(_cy+math.sin(_th)*_u+math.cos(_th)*_v)]
 _v0,_h0=math.cos(_a0)*_sy/2,EAVE+math.sin(_a0)*(TOTAL-EAVE); _v1,_h1=math.cos(_a1)*_sy/2,EAVE+math.sin(_a1)*(TOTAL-EAVE)
 b.quad('roof',_bp(-_sx/2,_v0,_h0),_bp(_sx/2,_v0,_h0),_bp(_sx/2,_v1,_h1),_bp(-_sx/2,_v1,_h1))
 b.tri('trim',_bp(-_sx/2,0,EAVE),_bp(-_sx/2,_v1,_h1),_bp(-_sx/2,_v0,_h0))
 b.tri('trim',_bp(_sx/2,0,EAVE),_bp(_sx/2,_v0,_h0),_bp(_sx/2,_v1,_h1))
panels(b,0,6,0.85,2.55,w=2.4,arch=False,door_at=None,doors=None)  # edge 0 L=29.0m floor0
panels(b,1,2,0.85,2.55,w=2.4,arch=False,door_at=1,doors=None)  # edge 1 L=9.3m floor0
panels(b,2,3,0.85,2.55,w=2.4,arch=False,door_at=None,doors=None)  # edge 2 L=15.4m floor0
panels(b,3,2,0.85,2.55,w=2.4,arch=False,door_at=None,doors=None)  # edge 3 L=6.4m floor0
panels(b,4,3,0.85,2.55,w=2.4,arch=False,door_at=None,doors=None)  # edge 4 L=13.5m floor0
panels(b,5,3,0.85,2.55,w=2.4,arch=False,door_at=None,doors=None)  # edge 5 L=15.7m floor0
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
band(b,3.05,3.32,'trim',0.10)  # cornice/stringcourse
# Independent review (tranche18, separate agent, did not sculpt): rolling-door front read as small windows; large rolling door + eave trim band added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
_x,_y=_fp(0.5,0.18); b.box('door',_x,_y,0.05,3.1,3.6,0.22,yaw=_fyaw); band2(b,EAVE-0.35,EAVE,'trim',0.16)

finish(b,EAVE,TOTAL,['Red Barn blacksmith 23x50ft rounded laminated roof, red shiplap, rolling doors N+W, 6/6 windows, rear shallow-gable+shed additions in footprint; photos aerial+W 1914','Queue footprint 359m2 height 5.117125034332275 floors 1 score 76.2 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 5.117125034332275')
