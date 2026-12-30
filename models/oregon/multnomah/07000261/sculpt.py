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
 {'gersId':'4a665f4b-7657-4067-b786-eae9e9eaaacc','version':1,
  'outline':[[-122.7166444,45.5028706],[-122.7166454,45.5029313],[-122.7166315,45.5029315],[-122.716632,45.5029824],[-122.7167643,45.5029828],[-122.716763,45.5029133],[-122.7167909,45.5029138],[-122.7167899,45.5028169],[-122.716808,45.5028165],[-122.7168064,45.5027774],[-122.7167786,45.5027769],[-122.7167775,45.5027496],[-122.7167914,45.5027493],[-122.716791,45.502668],[-122.7167841,45.5026682],[-122.7167835,45.5026182],[-122.7167418,45.5026191],[-122.7167416,45.5026151],[-122.7167347,45.5026153],[-122.7167342,45.5026026],[-122.7166966,45.5026023],[-122.7166957,45.502615],[-122.7166414,45.5026151],[-122.7166424,45.5026778],[-122.7166104,45.5026784],[-122.7166119,45.5027508],[-122.7165938,45.5027511],[-122.716595,45.5028549],[-122.7166215,45.5028554],[-122.7166221,45.502871],[-122.7166444,45.5028706]]},
]
footprints.use(FOOTPRINTS, name='Goldsmith, Alan and Barbara, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='07000261'
# Goldsmith, Alan and Barbara, House, Portland — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 1st PNW Regional/Japanese, cedar T&G + stone, low pagoda hip central pavilion N-S ridges, flanking lower hip forms, glass, stone chimneys; photo house hidden in landscape, form from text
b=B(REF,wall=(0.58, 0.46, 0.36),roof=(0.42, 0.38, 0.34),trim=(0.3, 0.26, 0.22),accent=(0.62, 0.58, 0.52))
EAVE=3.3; TOTAL=5.4; FLOORS=1
FRONT=front_edge(b,270)  # principal facade azimuth ~270deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'perp'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=True,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=3.6,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
[band(b,EAVE*i/FLOORS-0.14,EAVE*i/FLOORS+0.14,'trim',0.10) for i in range(1,FLOORS)]
chimneys(b,2,TOTAL+0.55)
bay_front(b,FRONT,1,EAVE,side=0.5,size=4.2)
# Independent review fix (separate reviewer, did not sculpt): central pagoda pavilion was missing (render2 one long low hip); raised stepped pagoda central pavilion with flared eaves, entry telescope and stone chimneys emphasized per Sec7
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
_x,_y=_fp(0.5,-2.2); hip_prism(b,_x,_y,15,10,EAVE+0.9,TOTAL+1.9,yaw=_yaw); hip_prism(b,_x,_y,18,12.5,EAVE+0.25,EAVE+1.15,yaw=_yaw); b.box('wall',_x,_y,EAVE-0.4,EAVE+0.95,12,8.5,yaw=_yaw)
_x,_y=_fp(0.5,1.3); b.box('glass',_x,_y,0.35,2.75,3.2,2.4,yaw=_yaw); b.box('roof',_x,_y,2.75,3.0,4.0,3.0,yaw=_yaw)
band(b,0,0.6,'stone',0.16)
AZ=(180-270-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 1st PNW Regional/Japanese, cedar T&G + stone, low pagoda hip central pavilion N-S ridges, flanking lower hip forms, glass, stone chimneys; photo house hidden in landscape, form from text','Queue footprint 529m2 height 4.2 score 63.8 front azimuth ~270'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
