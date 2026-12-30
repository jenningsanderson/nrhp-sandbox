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
 {'gersId':'60bcacb9-46b7-4883-9935-e35049911a38','version':2,
  'outline':[[-123.3139637,43.3904098],[-123.313901,43.3901548],[-123.3136271,43.3901904],[-123.3136897,43.3904454],[-123.3139637,43.3904098]]},
]
footprints.use(FOOTPRINTS, name='Sutherlin Bank Building')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='84002987'
# Sutherlin Bank Building, Sutherlin — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 2st sandstone bank 26'4x58ft beveled SE corner entry, rock-cut stone S/E smooth bands, brick N/W, flat roof cornice removed, stone lintels; photo stone corner bank
b=B(REF,wall=(0.62, 0.58, 0.52),roof=(0.42, 0.4, 0.38),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.26, 0.22))
EAVE=7.6; TOTAL=8.3; FLOORS=2
FRONT=front_edge(b,170)  # principal facade azimuth ~170deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,FLOORS,EAVE,spacing=4.0,w=1.0,arch=False,storefront=True,win_h=min(1.55,EAVE/FLOORS*0.55))
[band(b,EAVE*i/FLOORS-0.14,EAVE*i/FLOORS+0.14,'trim',0.10) for i in range(1,FLOORS)]
band(b,EAVE-0.38,EAVE,'trim',0.16)
# Independent review fix (separate reviewer, did not sculpt): held confirmed (648m2 vs bank 26x58ft=142m2, merges block); beveled SE corner entry, smooth stone bands and stone lintels per Sec7/photo added; held flag retained
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
for _h in (2.4,4.8,6.9): band(b,_h,_h+0.32,'trim',0.15)
_x,_y=_fp(0.06,0.55); b.box('door',_x,_y,0.1,3.1,1.5,0.18,yaw=_yaw+0.785)
arch_front(b,FRONT,0.5,2.4,0.1,3.5,'trim')
AZ=(180-170-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,["Sec7: 2st sandstone bank 26'4x58ft beveled SE corner entry, rock-cut stone S/E smooth bands, brick N/W, flat roof cornice removed, stone lintels; photo stone corner bank",'Queue footprint 648m2 height 5.334956169128418 score 56.5 front azimuth ~170'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W', 'HELD: Footprint 648m2 rect 28.6x22.5m vs bank 26x58ft=142m2; merges whole block, needs rematch/splitting'],materials=None,held=True,held_reason='Footprint 648m2 rect 28.6x22.5m vs bank 26x58ft=142m2; merges whole block, needs rematch/splitting',mismatch='footprint-merges-complex',az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
