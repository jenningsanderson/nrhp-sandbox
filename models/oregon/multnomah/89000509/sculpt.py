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
 {'gersId':'5c8d7601-7382-4817-a87f-b9835c3cc4bf','version':2,
  'outline':[[-122.7044398,45.528955],[-122.7044399,45.5289932],[-122.7045346,45.5289933],[-122.7045346,45.5289571],[-122.704575,45.5289573],[-122.7045747,45.5289485],[-122.7046554,45.528948],[-122.7046555,45.5288432],[-122.7045706,45.5288429],[-122.7045698,45.5288585],[-122.7045336,45.5288583],[-122.7045331,45.5288455],[-122.704508,45.528846],[-122.7045078,45.5288402],[-122.7043824,45.5288406],[-122.7043832,45.5288611],[-122.7043707,45.5288604],[-122.7043703,45.5288878],[-122.7043355,45.5288875],[-122.7043353,45.5289551],[-122.7044398,45.528955]]},
]
footprints.use(FOOTPRINTS, name='Warren, Frank M., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='89000509'; AZ=315
# Warren, Frank M., House, Portland - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Arts&Crafts 2.5st stucco, clipped-gable roof, shed/gable/eyelid dormers, stone entry bay, bow+rect bays, big south brick chimney; photo main entry
# Footprint rooted: queue area 320m2 height 7.4408979415893555 floors 1 score 76.1 front edge 13 (normal -90deg) GERS 5c8d7601-7382-4817-a87f-b9835c3cc4bf
b=B(REF,wall=(0.8, 0.74, 0.62),roof=(0.25, 0.23, 0.22),trim=(0.45, 0.38, 0.3),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=6.8; TOTAL=10.6; FRONT=13
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
hip_prism(b,-0.57,1.67,14.62,21.57,EAVE,TOTAL,over=0.38,yaw=1.570,ridge_frac=0.38)  # hip roof longest-edge axis 90deg
panels(b,0,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=4.2m floor0
panels(b,0,1,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=4.2m floor1
panels(b,1,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=7.4m floor0
panels(b,1,2,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=7.4m floor1
panels(b,2,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=4.0m floor0
panels(b,2,1,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=4.0m floor1
panels(b,3,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=3.2m floor0
panels(b,3,1,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=3.2m floor1
panels(b,5,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=6.3m floor0
panels(b,5,2,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=6.3m floor1
panels(b,6,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 6 L=11.6m floor0
panels(b,6,3,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 6 L=11.6m floor1
panels(b,7,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=6.6m floor0
panels(b,7,2,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=6.6m floor1
panels(b,9,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 9 L=2.8m floor0
panels(b,9,1,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 9 L=2.8m floor1
panels(b,13,3,0.85,2.55,w=1.05,arch=False,door_at=1,doors=None)  # edge 13 L=9.8m floor0
panels(b,13,3,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 13 L=9.8m floor1
panels(b,16,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 16 L=3.0m floor0
panels(b,16,1,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 16 L=3.0m floor1
panels(b,17,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 17 L=2.7m floor0
panels(b,17,1,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 17 L=2.7m floor1
panels(b,18,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 18 L=7.5m floor0
panels(b,18,2,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 18 L=7.5m floor1
panels(b,19,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 19 L=8.1m floor0
panels(b,19,2,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 19 L=8.1m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
b.porch(FRONT,width_frac=0.72,h=3.40,depth=1.9)  # front porch/portico
_x,_y=_fp(0.74,0.55); prism(b,_x,_y,1.55,0,6.80,mat='wall',n=12)  # round/polygonal bay
_x,_y=_fp(0.74,1.95); b.box('glass',_x,_y,1.1,3.06,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.74,1.95); b.box('glass',_x,_y,3.94,5.90,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.74,0.55); cone(b,_x,_y,1.8,6.80,10.60,mat='roof',n=12)  # bay cap
_x,_y=_fp(0.25,-1.1); dormer(b,_x,_y,7.15,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 1
_x,_y=_fp(0.50,-1.1); dormer(b,_x,_y,7.15,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 2
_x,_y=_fp(0.75,-1.1); dormer(b,_x,_y,7.15,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 3
b.chimney(-0.57-b.cx,-2.60-b.cy,11.45)  # chimney 1 on ridge
b.chimney(-0.57-b.cx,5.93-b.cy,11.45)  # chimney 2 on ridge
# Independent review (tranche18, separate agent, did not sculpt): clipped-gable/dormer/entry-bay composition flattened; front gablet + projecting entry bay added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
gablet(b,FRONT,t=0.55,w=3.2,h0=5.0,h=TOTAL-0.2); bay(b,FRONT,t=0.18,w=2.8,depth=1.0,h0=0.3,h1=5.6)

finish(b,EAVE,TOTAL,['Arts&Crafts 2.5st stucco, clipped-gable roof, shed/gable/eyelid dormers, stone entry bay, bow+rect bays, big south brick chimney; photo main entry','Queue footprint 320m2 height 7.4408979415893555 floors 1 score 76.1 front edge 13'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 7.4408979415893555')
