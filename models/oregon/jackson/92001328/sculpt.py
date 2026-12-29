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
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='92001328'
# Peerless Rooms Building, Ashland — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 2st vernacular brick commercial 25x65ft, flat roof cornice band, dual storefront transoms, paired arch-top 2nd windows main facade; photo brick block arch windows
b=B(REF,wall=(0.55, 0.32, 0.24),roof=(0.38, 0.36, 0.34),trim=(0.92, 0.9, 0.84),accent=(0.2, 0.32, 0.26))
EAVE=7.2; TOTAL=7.9; FLOORS=2
FRONT=front_edge(b,104)  # principal facade azimuth ~104deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=True,storefront=True,win_h=min(1.55,EAVE/FLOORS*0.55))
band(b,EAVE-0.38,EAVE,'trim',0.16)
# Independent review fix (separate reviewer, did not sculpt): held confirmed (207m2/25.7m length vs 25x65ft=151m2); dual storefront transoms, paired arch-top second windows and cornice band per Sec7/photo emphasized; held flag retained
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
band(b,3.35,3.75,'accent',0.16); band(b,EAVE-0.7,EAVE-0.35,'trim',0.18)
for _t in (0.28,0.72):
 _x,_y=_fp(_t,0.34); b.box('glass',_x,_y,4.35,6.55,1.7,0.12,yaw=_yaw); b.box('trim',_x,_y,5.35,6.55,0.14,0.14,yaw=_yaw)
AZ=(180-104-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 2st vernacular brick commercial 25x65ft, flat roof cornice band, dual storefront transoms, paired arch-top 2nd windows main facade; photo brick block arch windows','Queue footprint 207m2 height 7.246707439422607 score 61.7 front azimuth ~104'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W', 'HELD: Footprint 207m2 rect 25.7x8m vs nomination 25x65ft=151m2; length oversize/merges rear addition, needs rematch'],materials=None,held=True,held_reason='Footprint 207m2 rect 25.7x8m vs nomination 25x65ft=151m2; length oversize/merges rear addition, needs rematch',mismatch='footprint-oversize',az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
