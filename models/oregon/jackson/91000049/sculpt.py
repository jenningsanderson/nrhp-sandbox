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
 {'gersId':'bc1e02be-6b2f-4019-acef-7edbd7726792','version':3,
  'outline':[[-122.8801808,42.3213777],[-122.880036,42.3213782],[-122.8800368,42.3215051],[-122.8799108,42.3215056],[-122.8799109,42.3215274],[-122.8798573,42.3215276],[-122.8798585,42.3217022],[-122.8800248,42.3217015],[-122.8800236,42.321531],[-122.8800746,42.3215308],[-122.8800744,42.321501],[-122.880136,42.3215008],[-122.8801361,42.3215068],[-122.8801817,42.3215066],[-122.8801808,42.3213777]]},
]
footprints.use(FOOTPRINTS, name='Reames, Alfred Evan, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='91000049'; AZ=320
# Reames, Alfred Evan, House, Medford — bespoke manual sculpt, tranche17
# Evidence read/viewed: Dutch Colonial Revival 1926, 2.5st boxy ~3600sqft cement stem, south front Tenth, gambrel composition long shed dormers N/S, wood shingle above/weatherboard 1st, covered front porch columns small gable. Photos south entry, east bay/gambrel (early, partial)
b=B(REF,wall=(0.84, 0.8, 0.72),roof=(0.42, 0.4, 0.37),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.3, 0.28))
EAVE=4.8; TOTAL=9.6; FRONT=0  # front edge outward normal [0.0, -1.0], L=11.9m
b.walls(EAVE,mat='wall')
gable_prism(b,1.80,3.09,22.16,16.56,EAVE,7.44,axis='x',over=0.4,yaw=1.576)  # gambrel lower slope
gable_prism(b,1.80,3.09,22.16,9.60,7.44,TOTAL,axis='x',over=0.15,yaw=1.576)  # gambrel upper slope
panels(b,0,3,0.85,2.35,w=1.00,arch=False,door_at=1)  # edge 0 L=11.9m floor0
panels(b,0,3,3.25,4.45,w=1.00,arch=False,door_at=None)  # edge 0 L=11.9m floor1
panels(b,1,4,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 1 L=14.0m floor0
panels(b,1,4,3.25,4.45,w=1.00,arch=False,door_at=None)  # edge 1 L=14.0m floor1
panels(b,2,3,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 2 L=10.4m floor0
panels(b,2,3,3.25,4.45,w=1.00,arch=False,door_at=None)  # edge 2 L=10.4m floor1
panels(b,3,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 3 L=2.4m floor0
panels(b,3,1,3.25,4.45,w=1.00,arch=False,door_at=None)  # edge 3 L=2.4m floor1
panels(b,4,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 4 L=4.4m floor0
panels(b,4,1,3.25,4.45,w=1.00,arch=False,door_at=None)  # edge 4 L=4.4m floor1
panels(b,5,5,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 5 L=19.3m floor0
panels(b,5,5,3.25,4.45,w=1.00,arch=False,door_at=None)  # edge 5 L=19.3m floor1
panels(b,6,4,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 6 L=13.7m floor0
panels(b,6,4,3.25,4.45,w=1.00,arch=False,door_at=None)  # edge 6 L=13.7m floor1
panels(b,7,5,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 7 L=18.8m floor0
panels(b,7,5,3.25,4.45,w=1.00,arch=False,door_at=None)  # edge 7 L=18.8m floor1
panels(b,8,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 8 L=4.2m floor0
panels(b,8,1,3.25,4.45,w=1.00,arch=False,door_at=None)  # edge 8 L=4.2m floor1
panels(b,9,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 9 L=3.3m floor0
panels(b,9,1,3.25,4.45,w=1.00,arch=False,door_at=None)  # edge 9 L=3.3m floor1
panels(b,10,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 10 L=5.1m floor0
panels(b,10,1,3.25,4.45,w=1.00,arch=False,door_at=None)  # edge 10 L=5.1m floor1
panels(b,12,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 12 L=3.8m floor0
panels(b,12,1,3.25,4.45,w=1.00,arch=False,door_at=None)  # edge 12 L=3.8m floor1
panels(b,13,4,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 13 L=14.2m floor0
panels(b,13,4,3.25,4.45,w=1.00,arch=False,door_at=None)  # edge 13 L=14.2m floor1
band(b,3.2,3.45,'trim',0.10)  # weatherboard/shingle break
b.porch(FRONT,width_frac=0.34,h=3.3,depth=2.0)  # south front porch
dormer(b,b.cx,b.cy-5.0,6.2,w=5.0,d=1.8,h=1.8,yaw=3.14)  # long shed dormer south
# Independent review fix (tranche17): gambrel prism covered only part of the oversize footprint leaving hollow walls; ear-clipped cap at eave, columned porch and long shed dormer. Still held.
cap(b,EAVE-0.1); porch_cols(b,FRONT,width_frac=0.34,h=3.3,depth=2.0,ncols=3); a,c=b.edges()[FRONT]; n,L=b.outward(a,c); b.box('wall',(a[0]+c[0])/2-n[0]*2.2,(a[1]+c[1])/2-n[1]*2.2,6.0,7.8,6.0,1.9,yaw=math.atan2(c[1]-a[1],c[0]-a[0]))
finish(b,EAVE,TOTAL,['Dutch Colonial Revival 1926, 2.5st boxy ~3600sqft cement stem, south front Tenth, gambrel composition long shed dormers N/S, wood shingle above/weatherboard 1st, covered front porch columns small gable. Photos south entry, east bay/gambrel (early, partial)', 'Queue footprint 467m2 height 6.015788555145264 floors None score 76.7 front edge 0 extents 35.7x26.7m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint 467m2/26.7x35.9m far oversize vs boxy 2.5st house (~3600sqft total); merges adjacent mass/lot structures, needs rematch/split',mismatch='footprint-oversize-merged',az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
