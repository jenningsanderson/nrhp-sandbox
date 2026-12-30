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
 {'gersId':'99181c43-8276-4186-af45-ba52df9c3e8b','version':3,
  'outline':[[-122.7141833,42.1981821],[-122.7141684,42.1982163],[-122.7144286,42.1982782],[-122.7144754,42.1981701],[-122.7142056,42.1981059],[-122.7141735,42.1981798],[-122.7141833,42.1981821]]},
]
footprints.use(FOOTPRINTS, name='McCall, John, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='81000488'
# McCall, John, House, Ashland — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 2st Italianate channel siding 52x38ft, low hip roof, facade 2 ornate polygonal bays + central balconette, bracketed cornice segmental arches; photo bays balconette
b=B(REF,wall=(0.84, 0.8, 0.7),roof=(0.38, 0.35, 0.32),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.26, 0.22))
EAVE=7.0; TOTAL=8.8; FLOORS=2
FRONT=front_edge(b,288)  # principal facade azimuth ~288deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=True,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=3.4,w=1.0,arch=True,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
balconies_front(b,FRONT,max(2,FLOORS),EAVE,3)
band(b,EAVE-0.38,EAVE,'trim',0.16)
# Independent review fix (separate reviewer, did not sculpt): held confirmed (292m2 vs 52x38ft=184m2 + rear ell); two ornate polygonal bays and central balconette per Sec7/photo added (render2 had none); held flag retained
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
bay_front(b,FRONT,2,EAVE,side=0.24,size=3.0); bay_front(b,FRONT,2,EAVE,side=0.76,size=3.0)
_x,_y=_fp(0.5,0.85); b.box('trim',_x,_y,3.55,3.75,2.2,1.5,yaw=_yaw); b.box('trim',_x,_y,4.45,4.65,2.2,0.1,yaw=_yaw)
band(b,EAVE-0.65,EAVE-0.3,'trim',0.22)
AZ=(180-288-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 2st Italianate channel siding 52x38ft, low hip roof, facade 2 ornate polygonal bays + central balconette, bracketed cornice segmental arches; photo bays balconette','Queue footprint 292m2 height None score 62.6 front azimuth ~288'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W', 'HELD: Footprint 292m2 vs main 52x38ft=184m2 + rear ell; oversize, needs rematch/splitting check'],materials=None,held=True,held_reason='Footprint 292m2 vs main 52x38ft=184m2 + rear ell; oversize, needs rematch/splitting check',mismatch='footprint-oversize',az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
