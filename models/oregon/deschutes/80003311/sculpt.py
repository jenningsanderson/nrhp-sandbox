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
 {'gersId':'4e457d6d-8929-46af-84bd-84854419e5ef','version':1,
  'outline':[[-121.3197648,44.0565917],[-121.3196512,44.0566967],[-121.3197681,44.0567619],[-121.3198816,44.0566569],[-121.3197648,44.0565917]]},
]
footprints.use(FOOTPRINTS, name='McCann, Thomas, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='80003311'
# McCann, Thomas, House, Bend — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 2.5st Georgian Revival clapboard, cedar gable roof, 3 oversized pedimented dormers west front, 3-bay west facade, side columned porches with decks, shutters; photo white house dormers
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.4, 0.36, 0.32),trim=(0.92, 0.9, 0.84),accent=(0.25, 0.3, 0.28))
EAVE=7.0; TOTAL=10.0; FLOORS=3
FRONT=front_edge(b,308)  # principal facade azimuth ~308deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=False,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=3.6,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
dormers_front(b,FRONT,3,EAVE,TOTAL)
porch_front(b,front_edge(b,38),0.5,1.9,3.0,4); porch_front(b,front_edge(b,218),0.5,1.9,3.0,4)
chimneys(b,2,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): front columned portico was wrong: Sec7/photo show side columned porches with Chippendale-railed decks and three OVERSIZED pedimented dormers; front columns removed, large pedimented dormers and consoled entry gable added
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
for _t in (0.22,0.5,0.78):
 _x,_y=_fp(_t,-1.3); dormer(b,_x,_y,EAVE+0.15,w=2.3,d=1.9,h=1.9,yaw=math.atan2(-_n[0],-_n[1]))
_x,_y=_fp(0.5,0.75); b.box('trim',_x,_y,2.9,3.15,2.6,1.5,yaw=_yaw); b.box('glass',_x+_n[0]*0.8,_y+_n[1]*0.8,3.25,3.85,0.8,0.12,yaw=_yaw)
AZ=(180-308-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 2.5st Georgian Revival clapboard, cedar gable roof, 3 oversized pedimented dormers west front, 3-bay west facade, side columned porches with decks, shutters; photo white house dormers','Queue footprint 175m2 height None score 65.9 front azimuth ~308'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
