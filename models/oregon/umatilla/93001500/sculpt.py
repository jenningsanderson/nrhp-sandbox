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
 {'gersId':'ac4148c7-541e-468a-bed5-96250ea94c72','version':4,
  'outline':[[-118.3871121,45.932282],[-118.3871554,45.9323541],[-118.3873187,45.9323066],[-118.3872753,45.9322345],[-118.3871121,45.932282]]},
]
footprints.use(FOOTPRINTS, name='Ireland, Sarah E., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='93001500'; AZ=225
# Ireland, Sarah E., House, Milton--Freewater - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Italianate 1st 948sqft weatherboard, flat-top hip, bracketed eaves, west front porch, octagonal bay, brick chimney, belvedere; photos W/S/E
# Footprint rooted: queue area 119m2 height 4.906810760498047 floors None score 76.3 front edge 2 (normal 180deg) GERS ac4148c7-541e-468a-bed5-96250ea94c72
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.25, 0.23, 0.22),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=3.7; TOTAL=5.4; FRONT=2
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
hip_prism(b,-1.60,0.27,13.18,8.30,EAVE,TOTAL,over=0.38,yaw=0.394,ridge_frac=0.5)  # hip roof longest-edge axis 23deg
panels(b,0,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=8.6m floor0
panels(b,1,4,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=13.7m floor0
panels(b,2,2,0.85,2.55,w=1.05,arch=False,door_at=1,doors=None)  # edge 2 L=8.6m floor0
panels(b,3,4,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=13.7m floor0
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
band(b,3.25,3.52,'trim',0.10)  # cornice/stringcourse
b.porch(FRONT,width_frac=0.72,h=3.30,depth=1.9)  # front porch/portico
_x,_y=_fp(0.74,0.55); prism(b,_x,_y,1.45,0,3.70,mat='wall',n=6,phase=fyaw)  # polygonal bay
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,1.05,1.67,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,2.15,2.80,1.0,0.18,yaw=fyaw)
b.chimney(-5.15-b.cx,-1.20-b.cy,6.25)  # chimney 1 on ridge
# Independent review (tranche18, separate agent, did not sculpt): documented belvedere absent and west porch token-sized; belvedere on flat-top hip + columned porch added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
belvedere(b,b.cx,b.cy,w=3.0,d=3.0,h0=EAVE+0.5,h=EAVE+1.7); porch_cols(b,FRONT,width_frac=0.55,h=3.0,depth=2.2,ncols=4)

finish(b,EAVE,TOTAL,['Italianate 1st 948sqft weatherboard, flat-top hip, bracketed eaves, west front porch, octagonal bay, brick chimney, belvedere; photos W/S/E','Queue footprint 119m2 height 4.906810760498047 floors None score 76.3 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 4.906810760498047')
