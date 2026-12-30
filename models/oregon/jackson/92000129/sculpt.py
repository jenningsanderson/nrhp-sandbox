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
 {'gersId':'51a8576e-0489-40ae-bd18-c023be9f56f5','version':2,
  'outline':[[-122.9169665,42.3744856],[-122.916905,42.3745172],[-122.9170482,42.3746667],[-122.9170998,42.3747205],[-122.9171019,42.3747228],[-122.9171861,42.3746786],[-122.91707,42.3745579],[-122.9170475,42.3745697],[-122.9169665,42.3744856]]},
]
footprints.use(FOOTPRINTS, name='Merritt, John W., House and Store')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='92000129'; AZ=315
# Merritt, John W., House and Store, Central Point - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Frame store 15x40ft false-front parapet gable, recessed entry/display windows, 27x51ft residence cross-gable behind, shiplap; photos S+W
# Footprint rooted: queue area 211m2 height 4.688270568847656 floors None score 76.3 front edge 0 (normal -90deg) GERS 51a8576e-0489-40ae-bd18-c023be9f56f5
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.55, 0.52, 0.48),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=3.9; TOTAL=6.2; FRONT=0
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
gable_prism(b,-0.17,-0.29,26.83,8.13,EAVE,TOTAL,axis='x',over=0.38,yaw=-0.952)  # gable ridge -55deg
panels(b,0,2,0.85,2.55,w=2.4,arch=False,door_at=1,doors=None)  # edge 0 L=6.1m floor0
panels(b,1,4,0.85,2.55,w=2.4,arch=False,door_at=None,doors=None)  # edge 1 L=20.3m floor0
panels(b,2,2,0.85,2.55,w=2.4,arch=False,door_at=None,doors=None)  # edge 2 L=7.3m floor0
panels(b,3,2,0.85,2.55,w=2.4,arch=False,door_at=None,doors=None)  # edge 3 L=8.5m floor0
panels(b,4,3,0.85,2.55,w=2.4,arch=False,door_at=None,doors=None)  # edge 4 L=16.4m floor0
panels(b,6,2,0.85,2.55,w=2.4,arch=False,door_at=None,doors=None)  # edge 6 L=11.4m floor0
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
_x,_y=_fp(0.5,0.18); b.box('wall',_x,_y,EAVE-0.4,TOTAL+1.3,L*0.92,0.35,yaw=fyaw)  # false-front parapet
_x,_y=_fp(0.5,0.42); b.box('trim',_x,_y,TOTAL+1.15,TOTAL+1.45,L*0.96,0.3,yaw=fyaw)
b.porch(FRONT,width_frac=0.72,h=3.40,depth=1.9)  # front porch/portico
# Independent review (tranche18, separate agent, did not sculpt): false-front parapet gable and display storefront missing; parapet panel + tall display glazing added on front
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
_x,_y=_fp(0.5,0.25); b.box('trim',_x,_y,EAVE-0.2,TOTAL+0.4,_L*0.92,0.35,yaw=_fyaw); panels(b,FRONT,3,0.6,2.8,w=1.4,arch=False,door_at=1)

finish(b,EAVE,TOTAL,['Frame store 15x40ft false-front parapet gable, recessed entry/display windows, 27x51ft residence cross-gable behind, shiplap; photos S+W','Queue footprint 211m2 height 4.688270568847656 floors None score 76.3 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 4.688270568847656')
