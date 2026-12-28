import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='07001377'; AZ=235
# Bowman, John and Ellen, House, Portland — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: Colonial Revival/Craftsman 2.5st hollow clay tile smooth stucco ~50x50ft primary south, double side gables on hipped terra-cotta roof flat centre, north gabled ells, hipped porch pent roof, symmetrical south centred entrance portico Doric columns red brick dados, stucco chimneys east/west; photos south portico stucco hip roof
b=B(REF,wall=(0.9, 0.87, 0.8),roof=(0.56, 0.34, 0.26),trim=(0.95, 0.93, 0.88),accent=(0.52, 0.34, 0.28))
EAVE=7.4; TOTAL=11.0; FRONT=5  # front edge outward azimuth ~180deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=True,axis=[1.000,0.002])  # footprint-following hip (render1 bbox slab overhung irregular plan; fixed)
openings(b,FRONT,2,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
columns_front(b,FRONT,4,3.4,depth=1.5,width_frac=0.4)
chimneys(b,2,TOTAL+0.55)
dormers_front(b,FRONT,2,EAVE,TOTAL)
# Independent review fix (separate reviewer, did not sculpt): held confirmed (oversize/merged footprint); double side gables on hipped roof and pent roof over first story (Sec7/photo) added, held flag retained
from _oregon_review_helpers import gablet as _gablet, arch_front as _arch, bay as _bay2
def _edge_az(_target):
 _best=None
 for _i,(_a,_c) in enumerate(b.edges()):
  _nn,_L=b.outward(_a,_c); _eaz=math.degrees(math.atan2(_nn[0],_nn[1]))%360
  _d=min(abs(_eaz-_target),360-abs(_eaz-_target))
  if _best is None or _d<_best[0]: _best=(_d,_i)
 return _best[1]
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _front_pt(_t,_off=0):
 return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
_gablet(b,FRONT,t=0.22,w=3.0,h0=EAVE-0.5,h=TOTAL-0.4)
_gablet(b,FRONT,t=0.78,w=3.0,h0=EAVE-0.5,h=TOTAL-0.4)
band(b,3.1,3.45,'roof',0.55)
AZ=325  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: Colonial Revival/Craftsman 2.5st hollow clay tile smooth stucco ~50x50ft primary south, double side gables on hipped terra-cotta roof flat centre, north gabled ells, hipped porch pent roof, symmetrical south centred entrance portico Doric columns red brick dados, stucco chimneys east/west; photos south portico stucco hip roof', 'Queue footprint 375m2 height 12.0 score 71.6 front edge 5 (az 180)'],['Side gables simplified hip+dormers', 'Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint 375m2/24x19m vs nomination essentially square ~50x50ft (15.2x15.2m,232m2) main house; merges garage/ells/adjacent mass, needs rematch',mismatch='footprint-oversize-merged',az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
