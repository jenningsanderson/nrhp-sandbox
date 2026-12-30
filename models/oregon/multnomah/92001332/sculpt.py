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
 {'gersId':'76f702a8-9901-47d5-9317-6a309d8305a6','version':2,
  'outline':[[-122.6287769,45.5220176],[-122.6287701,45.5220002],[-122.6288476,45.5219853],[-122.6288254,45.5219284],[-122.6287895,45.5219353],[-122.6287802,45.5219115],[-122.6287228,45.5219225],[-122.6287251,45.5219284],[-122.6286735,45.5219383],[-122.6286694,45.5219277],[-122.6286033,45.5219404],[-122.628607,45.52195],[-122.6285322,45.5219643],[-122.628539,45.5219818],[-122.6284648,45.521996],[-122.6284872,45.5220535],[-122.6285602,45.5220396],[-122.6285673,45.5220578],[-122.6287769,45.5220176]]},
]
footprints.use(FOOTPRINTS, name='Albee, H. Russell, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='92001332'; AZ=135
# Albee, H. Russell, House, Portland - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Colonial Revival brick 2st, hipped roofs 4/12, north symmetrical front, pedimented Doric portico, set-back wings arched openings, Palladian/bow south; photo looking SE
# Footprint rooted: queue area 278m2 height 8.3 floors None score 75.7 front edge 17 (normal 90deg) GERS 76f702a8-9901-47d5-9317-6a309d8305a6
b=B(REF,wall=(0.52, 0.3, 0.22),roof=(0.25, 0.23, 0.22),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=6.8; TOTAL=8.8; FRONT=17
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
hip_prism(b,1.17,1.37,25.16,10.19,EAVE,TOTAL,over=0.38,yaw=0.265,ridge_frac=0.5)  # hip roof longest-edge axis 15deg
panels(b,1,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=6.3m floor0
panels(b,1,2,4.25,5.95,w=1.05,arch=True,door_at=None,doors=None)  # edge 1 L=6.3m floor1
panels(b,2,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=6.5m floor0
panels(b,2,2,4.25,5.95,w=1.05,arch=True,door_at=None,doors=None)  # edge 2 L=6.5m floor1
panels(b,3,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=2.9m floor0
panels(b,3,1,4.25,5.95,w=1.05,arch=True,door_at=None,doors=None)  # edge 3 L=2.9m floor1
panels(b,4,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=2.7m floor0
panels(b,4,1,4.25,5.95,w=1.05,arch=True,door_at=None,doors=None)  # edge 4 L=2.7m floor1
panels(b,5,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=4.6m floor0
panels(b,5,1,4.25,5.95,w=1.05,arch=True,door_at=None,doors=None)  # edge 5 L=4.6m floor1
panels(b,7,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=4.2m floor0
panels(b,7,1,4.25,5.95,w=1.05,arch=True,door_at=None,doors=None)  # edge 7 L=4.2m floor1
panels(b,9,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 9 L=5.3m floor0
panels(b,9,1,4.25,5.95,w=1.05,arch=True,door_at=None,doors=None)  # edge 9 L=5.3m floor1
panels(b,11,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 11 L=6.0m floor0
panels(b,11,2,4.25,5.95,w=1.05,arch=True,door_at=None,doors=None)  # edge 11 L=6.0m floor1
panels(b,13,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 13 L=6.0m floor0
panels(b,13,2,4.25,5.95,w=1.05,arch=True,door_at=None,doors=None)  # edge 13 L=6.0m floor1
panels(b,14,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 14 L=6.6m floor0
panels(b,14,2,4.25,5.95,w=1.05,arch=True,door_at=None,doors=None)  # edge 14 L=6.6m floor1
panels(b,15,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 15 L=5.9m floor0
panels(b,15,2,4.25,5.95,w=1.05,arch=True,door_at=None,doors=None)  # edge 15 L=5.9m floor1
panels(b,17,5,0.85,2.55,w=1.05,arch=False,door_at=2,doors=None)  # edge 17 L=16.9m floor0
panels(b,17,5,4.25,5.95,w=1.05,arch=True,door_at=None,doors=None)  # edge 17 L=16.9m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
band(b,6.35,6.62,'trim',0.10)  # cornice/stringcourse
b.porch(FRONT,width_frac=0.34,h=3.40,depth=1.9)  # front porch/portico
b.chimney(-5.91-b.cx,-0.56-b.cy,9.65)  # chimney 1 on ridge
# Independent review (tranche18, separate agent, did not sculpt): Doric portico token-sized on long front; two-storey columned portico + cornice band added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
porch_cols(b,FRONT,width_frac=0.34,h=5.7,depth=2.7,ncols=4); band2(b,EAVE-0.45,EAVE,'trim',0.17)

finish(b,EAVE,TOTAL,['Colonial Revival brick 2st, hipped roofs 4/12, north symmetrical front, pedimented Doric portico, set-back wings arched openings, Palladian/bow south; photo looking SE','Queue footprint 278m2 height 8.3 floors None score 75.7 front edge 17'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 8.3')
