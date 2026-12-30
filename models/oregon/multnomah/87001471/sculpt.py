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
 {'gersId':'40afb83d-ffab-4a77-bfdd-8b109b075a91','version':1,
  'outline':[[-122.6950722,45.5204283],[-122.6950722,45.5204396],[-122.6952075,45.5204393],[-122.6952074,45.5203963],[-122.6952323,45.5203963],[-122.6952321,45.5203606],[-122.6952027,45.5203606],[-122.6952026,45.5203225],[-122.6950768,45.5203228],[-122.6950771,45.5203994],[-122.6950522,45.5203995],[-122.6950523,45.5204283],[-122.6950722,45.5204283]]},
]
footprints.use(FOOTPRINTS, name='King, Samuel W., House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='87001471'
# King, Samuel W., House, Portland — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 2.5st Colonial Revival yellow weatherboard white trim, hip roof 4 pedimented dormers, west front Doric porch+deck, modillion cornice, brick chimney; photo yellow house dormer porch balcony
b=B(REF,wall=(0.85, 0.74, 0.45),roof=(0.38, 0.36, 0.34),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.26, 0.22))
EAVE=7.0; TOTAL=9.8; FLOORS=3
FRONT=front_edge(b,270)  # principal facade azimuth ~270deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=True,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
porch_front(b,FRONT,0.82,2.1,min(3.1,EAVE*0.45),5); balconies_front(b,FRONT,2,EAVE,3)
dormers_front(b,FRONT,1,EAVE,TOTAL)
band(b,EAVE-0.38,EAVE,'trim',0.16)
chimneys(b,1,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): only one tiny dormer: Sec7/photo show large pedimented dormer(s) and Doric porch with deck/balcony; large pedimented dormer, porch columns and modillion cornice added
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
_x,_y=_fp(0.5,-1.35); dormer(b,_x,_y,EAVE+0.1,w=3.0,d=2.0,h=2.1,yaw=math.atan2(-_n[0],-_n[1]))
for _t in (0.34,0.5,0.66):
 _x,_y=_fp(_t,1.95); b.box('trim',_x,_y,0,3.05,0.34,0.34)
band(b,EAVE-0.6,EAVE-0.25,'trim',0.22)
AZ=(180-270-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 2.5st Colonial Revival yellow weatherboard white trim, hip roof 4 pedimented dormers, west front Doric porch+deck, modillion cornice, brick chimney; photo yellow house dormer porch balcony','Queue footprint 145m2 height 8.7 score 63.2 front azimuth ~270'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
