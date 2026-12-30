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
 {'gersId':'b09df23d-54e0-4519-a216-6ddf82f0d416','version':1,
  'outline':[[-122.7259303,45.3580357],[-122.7259302,45.3580528],[-122.7260883,45.3580532],[-122.7260886,45.3579874],[-122.726113,45.3579875],[-122.7261132,45.3579332],[-122.7259308,45.3579328],[-122.7259307,45.3579642],[-122.7257969,45.3579639],[-122.7257965,45.3580353],[-122.7259303,45.3580357]]},
]
footprints.use(FOOTPRINTS, name='Robbins--Melcher--Schatz Farmstead')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='93000017'; AZ=320
# Robbins--Melcher--Schatz Farmstead, Tualatin — bespoke manual sculpt, tranche17
# Evidence read/viewed: Farmstead 7 contributing; matched footprint 24.8x13.3m/260m2 matches BARN 78x46ft (23.8x14m), 2st, eaves19ft, ridge41ft, gothic gambrel roof, hipped louvered cupola+rooster vane, board siding red paint evident, wagon doors opposite long sides; house is separate 41x17ft. Photos: barn gambrel/cupola, house hip porch
b=B(REF,wall=(0.52, 0.34, 0.26),roof=(0.42, 0.38, 0.34),trim=(0.82, 0.78, 0.7),accent=(0.25, 0.3, 0.28))
EAVE=5.8; TOTAL=12.5; FRONT=5  # front edge outward normal [-0.0, -1.0], L=14.3m
b.walls(EAVE,mat='wall')
gable_prism(b,1.04,-0.60,24.74,13.27,EAVE,9.48,axis='x',over=0.4,yaw=-0.003)  # gambrel lower slope
gable_prism(b,1.04,-0.60,24.74,7.70,9.48,TOTAL,axis='x',over=0.15,yaw=-0.003)  # gambrel upper slope
panels(b,1,2,0.85,2.35,w=0.90,arch=False,door_at=None)  # edge 1 L=12.4m floor0
panels(b,1,2,3.75,5.25,w=0.90,arch=False,door_at=None)  # edge 1 L=12.4m floor1
panels(b,2,1,0.85,2.35,w=0.90,arch=False,door_at=None)  # edge 2 L=7.3m floor0
panels(b,2,1,3.75,5.25,w=0.90,arch=False,door_at=None)  # edge 2 L=7.3m floor1
panels(b,4,1,0.85,2.35,w=0.90,arch=False,door_at=None)  # edge 4 L=6.0m floor0
panels(b,4,1,3.75,5.25,w=0.90,arch=False,door_at=None)  # edge 4 L=6.0m floor1
panels(b,5,3,0.85,2.35,w=0.90,arch=False,door_at=None)  # edge 5 L=14.3m floor0
panels(b,5,3,3.75,5.25,w=0.90,arch=False,door_at=None)  # edge 5 L=14.3m floor1
panels(b,6,1,0.85,2.35,w=0.90,arch=False,door_at=None)  # edge 6 L=3.5m floor0
panels(b,6,1,3.75,5.25,w=0.90,arch=False,door_at=None)  # edge 6 L=3.5m floor1
panels(b,7,2,0.85,2.35,w=0.90,arch=False,door_at=None)  # edge 7 L=10.5m floor0
panels(b,7,2,3.75,5.25,w=0.90,arch=False,door_at=None)  # edge 7 L=10.5m floor1
panels(b,8,1,0.85,2.35,w=0.90,arch=False,door_at=None)  # edge 8 L=7.9m floor0
panels(b,8,1,3.75,5.25,w=0.90,arch=False,door_at=None)  # edge 8 L=7.9m floor1
panels(b,9,2,0.85,2.35,w=0.90,arch=False,door_at=None)  # edge 9 L=10.5m floor0
panels(b,9,2,3.75,5.25,w=0.90,arch=False,door_at=None)  # edge 9 L=10.5m floor1
b.box('trim',b.cx,b.cy,TOTAL-0.2,TOTAL+1.1,1.8,1.8)  # cupola
cone(b,b.cx,b.cy,1.5,TOTAL+1.1,TOTAL+2.0)  # cupola hipped cap approx
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); mx,my=(a[0]+c[0])/2,(a[1]+c[1])/2; b.box('door',mx+n[0]*0.12,my+n[1]*0.12,0,4.2,4.6,0.18,yaw=math.atan2(c[1]-a[1],c[0]-a[0]))  # south wagon door
# Independent review fix (tranche17): cupola was a token box on the gambrel ridge; enlarged louvered cupola with hipped cap and added the opposite long-side wagon door documented in Section 7.
b.box('trim',b.cx,b.cy,TOTAL-0.3,TOTAL+1.5,2.3,2.3); b.box('glass',b.cx,b.cy,TOTAL+0.3,TOTAL+1.2,2.45,2.45); cone(b,b.cx,b.cy,1.9,TOTAL+1.5,TOTAL+2.6)
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c)
 if _L>10 and _n[1]>0.8: b.box('door',(_a[0]+_c[0])/2+_n[0]*0.12,(_a[1]+_c[1])/2+_n[1]*0.12,0,4.2,4.6,0.18,yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]))
finish(b,EAVE,TOTAL,['Farmstead 7 contributing; matched footprint 24.8x13.3m/260m2 matches BARN 78x46ft (23.8x14m), 2st, eaves19ft, ridge41ft, gothic gambrel roof, hipped louvered cupola+rooster vane, board siding red paint evident, wagon doors opposite long sides; house is separate 41x17ft. Photos: barn gambrel/cupola, house hip porch', 'Queue footprint 260m2 height 7.0 floors None score 77.4 front edge 5 extents 24.7x13.3m'],['Footprint identified as barn by dimensions, not farmhouse; other 6 contributing buildings not in this packet', 'Unseen elevations undocumented'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination barn eaves 19ft/ridge 41ft override Overture 7m')
