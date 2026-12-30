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
 {'gersId':'c5b089f4-53a9-4dc6-bb50-9a6a3b4a0124','version':2,
  'outline':[[-122.692707,45.5272604],[-122.6927074,45.5272815],[-122.6927043,45.5272827],[-122.6926963,45.5272885],[-122.6926912,45.5272957],[-122.6926895,45.5273037],[-122.6926915,45.5273117],[-122.6926969,45.5273189],[-122.6927051,45.5273245],[-122.6927073,45.5273253],[-122.6927078,45.52734],[-122.6927096,45.5273934],[-122.6928773,45.5273906],[-122.6928767,45.5273729],[-122.6929235,45.5273722],[-122.6929221,45.5273292],[-122.6929581,45.5273286],[-122.6929579,45.5273237],[-122.6929553,45.5272456],[-122.6928835,45.5272468],[-122.6928837,45.5272537],[-122.6928543,45.5272542],[-122.6928541,45.5272475],[-122.6928027,45.5272484],[-122.6928028,45.5272535],[-122.6927571,45.5272543],[-122.6927567,45.5272529],[-122.6927513,45.5272476],[-122.6927433,45.5272441],[-122.6927325,45.527243],[-122.6927211,45.5272446],[-122.6927135,45.5272484],[-122.6927085,45.5272539],[-122.692707,45.5272604]]},
]
footprints.use(FOOTPRINTS, name='Mackenzie, Dr. K. A. J. and Cora, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='96000625'; AZ=225
# Mackenzie, Dr. K. A. J. and Cora, House, Portland - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Richardsonian Romanesque 3st stone/shingle 50x65ft, main gable N-S ridge, hip ell, slate dormers, round tower by west entrance, Roman arches/loggia, stone chimneys; photos front/tower
# Footprint rooted: queue area 287m2 height 7.812077522277832 floors 2 score 75.2 front edge 15 (normal 180deg) GERS c5b089f4-53a9-4dc6-bb50-9a6a3b4a0124
b=B(REF,wall=(0.56, 0.5, 0.44),roof=(0.34, 0.32, 0.34),trim=(0.72, 0.68, 0.6),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=9.6; TOTAL=14.6; FRONT=15
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
gable_prism(b,-3.33,2.98,18.04,14.32,EAVE,TOTAL,axis='x',over=0.38,yaw=0.024)  # gable ridge 1deg
panels(b,8,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 8 L=5.9m floor0
panels(b,8,2,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 8 L=5.9m floor1
panels(b,8,2,7.25,8.95,w=1.05,arch=True,door_at=None,doors=None)  # edge 8 L=5.9m floor2
panels(b,9,4,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 9 L=13.1m floor0
panels(b,9,4,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 9 L=13.1m floor1
panels(b,9,4,7.25,8.95,w=1.05,arch=True,door_at=None,doors=None)  # edge 9 L=13.1m floor2
panels(b,11,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 11 L=3.7m floor0
panels(b,11,1,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 11 L=3.7m floor1
panels(b,11,1,7.25,8.95,w=1.05,arch=True,door_at=None,doors=None)  # edge 11 L=3.7m floor2
panels(b,12,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 12 L=4.8m floor0
panels(b,12,1,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 12 L=4.8m floor1
panels(b,12,1,7.25,8.95,w=1.05,arch=True,door_at=None,doors=None)  # edge 12 L=4.8m floor2
panels(b,13,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 13 L=2.8m floor0
panels(b,13,1,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 13 L=2.8m floor1
panels(b,13,1,7.25,8.95,w=1.05,arch=True,door_at=None,doors=None)  # edge 13 L=2.8m floor2
panels(b,15,2,0.85,2.55,w=1.05,arch=False,door_at=1,doors=None)  # edge 15 L=8.6m floor0
panels(b,15,2,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 15 L=8.6m floor1
panels(b,15,2,7.25,8.95,w=1.05,arch=True,door_at=None,doors=None)  # edge 15 L=8.6m floor2
panels(b,16,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 16 L=5.6m floor0
panels(b,16,2,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 16 L=5.6m floor1
panels(b,16,2,7.25,8.95,w=1.05,arch=True,door_at=None,doors=None)  # edge 16 L=5.6m floor2
panels(b,20,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 20 L=4.0m floor0
panels(b,20,1,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 20 L=4.0m floor1
panels(b,20,1,7.25,8.95,w=1.05,arch=True,door_at=None,doors=None)  # edge 20 L=4.0m floor2
panels(b,22,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 22 L=3.6m floor0
panels(b,22,1,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 22 L=3.6m floor1
panels(b,22,1,7.25,8.95,w=1.05,arch=True,door_at=None,doors=None)  # edge 22 L=3.6m floor2
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
_x,_y=_fp(0.82,0.7); prism(b,_x,_y,1.9,0,12.80,mat='wall',n=14)  # entry/round tower
_x,_y=_fp(0.82,0.7); cone(b,_x,_y,2.25,12.80,15.20,mat='roof',n=14)  # conical tower roof
_x,_y=_fp(0.82,2.45); b.box('glass',_x,_y,10.00,11.80,0.9,0.18,yaw=fyaw)
_x,_y=_fp(0.33,-1.1); dormer(b,_x,_y,9.95,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 1
_x,_y=_fp(0.67,-1.1); dormer(b,_x,_y,9.95,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 2
b.chimney(-8.59-b.cx,2.86-b.cy,15.45)  # chimney 1 on ridge
b.chimney(1.93-b.cx,3.11-b.cy,15.45)  # chimney 2 on ridge
# Independent review (tranche18, separate agent, did not sculpt): round tower by entrance and Roman-arch loggia weak; turret + arched loggia front added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
_x,_y=_fp(0.86,0.5); turret(b,_x,_y,r=1.95,h=TOTAL-1.0,spire=2.7,n=12); arch_front(b,FRONT,t=0.38,w=3.4,h1=7.8)

finish(b,EAVE,TOTAL,['Richardsonian Romanesque 3st stone/shingle 50x65ft, main gable N-S ridge, hip ell, slate dormers, round tower by west entrance, Roman arches/loggia, stone chimneys; photos front/tower','Queue footprint 287m2 height 7.812077522277832 floors 2 score 75.2 front edge 15'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 7.812077522277832')
