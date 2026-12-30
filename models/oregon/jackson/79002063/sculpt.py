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
 {'gersId':'b4cee3bc-f8ec-445d-aaaf-79179503d79c','version':3,
  'outline':[[-122.7171872,42.1990975],[-122.717,42.199174],[-122.7170602,42.1992548],[-122.7172473,42.1991783],[-122.7171872,42.1990975]]},
]
footprints.use(FOOTPRINTS, name='Atkinson, W. H., House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='79002063'
# Atkinson, W. H., House, Ashland — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 2st Italianate channel siding, pitched roof central gable, east front long veranda+balcony 4 posts, bay windows N/S, bracketed cornice, brick foundation; photo veranda balcony house
b=B(REF,wall=(0.84, 0.8, 0.7),roof=(0.38, 0.35, 0.32),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.26, 0.22))
EAVE=6.8; TOTAL=9.4; FLOORS=2
FRONT=front_edge(b,61)  # principal facade azimuth ~61deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'perp'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=False,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
porch_front(b,FRONT,0.82,2.1,min(3.1,EAVE*0.45),5); balconies_front(b,FRONT,2,EAVE,3)
bay_front(b,FRONT,FLOORS,EAVE,side=0.72,size=2.8)
band(b,EAVE-0.38,EAVE,'trim',0.16)
chimneys(b,1,TOTAL+0.55)
gablet(b,FRONT,0.5,3.0,EAVE*0.62,TOTAL)  # render1 front gable read as pyramid; add documented front gable
# Independent review fix (separate reviewer, did not sculpt): long veranda with arched openings and balcony (photo) read as slab+balconies; veranda posts, arch spandrels and bracketed cornice added per Sec7
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
for _t in (0.12,0.3,0.48,0.66,0.84):
 _x,_y=_fp(_t,1.95); b.box('trim',_x,_y,0,5.9,0.24,0.24)
_x,_y=_fp(0.48,1.98); b.box('trim',_x,_y,2.65,3.05,_L*0.72,0.1,yaw=_yaw); b.box('trim',_x,_y,5.55,5.95,_L*0.72,0.1,yaw=_yaw)
band(b,EAVE-0.55,EAVE-0.2,'trim',0.2)
AZ=(180-61-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 2st Italianate channel siding, pitched roof central gable, east front long veranda+balcony 4 posts, bay windows N/S, bracketed cornice, brick foundation; photo veranda balcony house','Queue footprint 181m2 height 8.874267578125 score 64.6 front azimuth ~61'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
