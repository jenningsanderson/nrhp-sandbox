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
 {'gersId':'96e643c0-1e87-40f5-9bb8-49a9d4b2efe1','version':3,
  'outline':[[-123.6503565,42.1968909],[-123.6500322,42.1969196],[-123.6500512,42.197037],[-123.6501901,42.1970246],[-123.6502238,42.1972202],[-123.6504046,42.1972044],[-123.6503946,42.1971372],[-123.6503755,42.1970097],[-123.6503757,42.1970097],[-123.6503565,42.1968909]]},
]
footprints.use(FOOTPRINTS, name='Nauke, William and Nannie, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='99000946'
# Nauke, William and Nannie, House, Kerby — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 2st vernacular I-house T-plan, drop siding, west front full-width 2st screened porch, rear gable ell; photo historic house behind picket fence
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.45, 0.42, 0.4),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.26, 0.22))
EAVE=6.2; TOTAL=8.8; FLOORS=2
FRONT=front_edge(b,264)  # principal facade azimuth ~264deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=False,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=4.5,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
porch_front(b,FRONT,0.82,2.1,min(3.1,EAVE*0.45),5); balconies_front(b,FRONT,2,EAVE,3)
chimneys(b,1,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): held confirmed (687m2 footprint merges house+annex+museum); two-story screened west porch screens/posts per Sec7 added; held flag retained
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
for _lvl in (0,1):
 _x,_y=_fp(0.5,2.12); b.box('glass',_x,_y,_lvl*3.0+0.55,_lvl*3.0+2.65,_L*0.72,0.08,yaw=_yaw)
for _t in (0.16,0.34,0.5,0.66,0.84):
 _x,_y=_fp(_t,2.15); b.box('trim',_x,_y,0,5.85,0.2,0.2)
AZ=(180-264-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 2st vernacular I-house T-plan, drop siding, west front full-width 2st screened porch, rear gable ell; photo historic house behind picket fence','Queue footprint 687m2 height 4.214473247528076 score 65.4 front azimuth ~264'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W', 'HELD: Footprint 687m2 bbox 31x36m merges house+annex+museum buildings, not single house; needs footprint splitting/rematch'],materials=None,held=True,held_reason='Footprint 687m2 bbox 31x36m merges house+annex+museum buildings, not single house; needs footprint splitting/rematch',mismatch='footprint-merges-complex',az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
