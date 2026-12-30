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
 {'gersId':'98e11ff1-76ec-4b44-8374-a7ad814f54ef','version':2,
  'outline':[[-122.8471202,42.3284777],[-122.8469297,42.3284781],[-122.8469299,42.3285269],[-122.8469568,42.3285268],[-122.846957,42.3285852],[-122.8468873,42.3285853],[-122.8468875,42.3286519],[-122.8470243,42.3286516],[-122.847024,42.328583],[-122.8471206,42.3285828],[-122.8471202,42.3284777]]},
]
footprints.use(FOOTPRINTS, name='Clark, Frank Chamberlain, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='82001504'; AZ=315
# Clark, Frank Chamberlain, House, Medford - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Colonial Revival 2.5st shingle 30x45ft+ell+garage wing in footprint, south 5-bay facade, Ionic pedimented portico, rubble chimney west; photos S+E/S
# Footprint rooted: queue area 254m2 height 6.106525421142578 floors None score 75.8 front edge 0 (normal -90deg) GERS 98e11ff1-76ec-4b44-8374-a7ad814f54ef
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.25, 0.23, 0.22),trim=(0.25, 0.28, 0.26),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=6.5; TOTAL=9.4; FRONT=0
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
gable_prism(b,-0.63,0.86,18.44,18.43,EAVE,TOTAL,axis='x',over=0.38,yaw=0.003)  # gable ridge 0deg
panels(b,0,4,0.85,2.55,w=1.05,arch=False,door_at=2,doors=None)  # edge 0 L=15.7m floor0
panels(b,0,4,4.10,5.80,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=15.7m floor1
panels(b,1,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=5.4m floor0
panels(b,1,1,4.10,5.80,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=5.4m floor1
panels(b,3,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=6.5m floor0
panels(b,3,2,4.10,5.80,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=6.5m floor1
panels(b,4,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=5.7m floor0
panels(b,4,2,4.10,5.80,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=5.7m floor1
panels(b,5,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=7.4m floor0
panels(b,5,2,4.10,5.80,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=7.4m floor1
panels(b,6,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 6 L=11.3m floor0
panels(b,6,3,4.10,5.80,w=1.05,arch=False,door_at=None,doors=None)  # edge 6 L=11.3m floor1
panels(b,7,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=7.6m floor0
panels(b,7,2,4.10,5.80,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=7.6m floor1
panels(b,8,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 8 L=8.0m floor0
panels(b,8,2,4.10,5.80,w=1.05,arch=False,door_at=None,doors=None)  # edge 8 L=8.0m floor1
panels(b,9,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 9 L=11.6m floor0
panels(b,9,3,4.10,5.80,w=1.05,arch=False,door_at=None,doors=None)  # edge 9 L=11.6m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
b.porch(FRONT,width_frac=0.34,h=3.40,depth=1.9)  # front porch/portico
_x,_y=_fp(0.33,-1.1); dormer(b,_x,_y,6.85,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 1
_x,_y=_fp(0.67,-1.1); dormer(b,_x,_y,6.85,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 2
b.chimney(-6.01-b.cx,0.85-b.cy,10.25)  # chimney 1 on ridge
# Independent review (tranche18, separate agent, did not sculpt): Ionic pedimented portico read as door hood; two-storey columned portico + cornice band added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
porch_cols(b,FRONT,width_frac=0.42,h=5.9,depth=2.5,ncols=4); band2(b,EAVE-0.45,EAVE,'trim',0.17)

finish(b,EAVE,TOTAL,['Colonial Revival 2.5st shingle 30x45ft+ell+garage wing in footprint, south 5-bay facade, Ionic pedimented portico, rubble chimney west; photos S+E/S','Queue footprint 254m2 height 6.106525421142578 floors None score 75.8 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 6.106525421142578')
