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
 {'gersId':'571c849d-6fcb-49d7-ac54-b4d8f288d016','version':2,
  'outline':[[-122.6974598,45.5420554],[-122.6981464,45.5415165],[-122.6977486,45.5412694],[-122.6973509,45.5415745],[-122.69692,45.5413175],[-122.6968821,45.541349],[-122.6968324,45.5413175],[-122.696624,45.5413407],[-122.6963849,45.5415314],[-122.6969721,45.5418912],[-122.6969247,45.5419294],[-122.6970218,45.5419692],[-122.6970833,45.542009],[-122.6971402,45.5420322],[-122.6972396,45.5420703],[-122.6973035,45.5420206],[-122.6974598,45.5420554]]},
]
footprints.use(FOOTPRINTS, name='Pacific Hardware and Steel Company Warehouse')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='08001263'; AZ=170
# Pacific Hardware and Steel Company Warehouse, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 4st+basement deep red brick warehouse chamfered corner 3st cement entry frame, brick pilasters/quoins, segmental-arch window pairs, parapet belt courses pendants, elevator overruns+chimney; photo SE
b=B(REF,wall=(0.58, 0.28, 0.22),roof=(0.42, 0.4, 0.38),trim=(0.85, 0.78, 0.66),accent=(0.45, 0.3, 0.24))
EAVE=15.0; TOTAL=16.0; FRONT=8  # front edge compass 312deg L=80.1m vs nomination/photo front 135deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.flat_roof(EAVE,mat='roof')
panels(b,0,16,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 0 L=80.1m floor0
panels(b,0,16,4.65,6.30,w=1.15,arch=False,door_at=None)  # edge 0 L=80.1m floor1
panels(b,0,16,8.40,10.05,w=1.15,arch=False,door_at=None)  # edge 0 L=80.1m floor2
panels(b,0,16,12.15,13.80,w=1.15,arch=False,door_at=None)  # edge 0 L=80.1m floor3
panels(b,1,8,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 1 L=41.3m floor0
panels(b,1,8,4.65,6.30,w=1.15,arch=False,door_at=None)  # edge 1 L=41.3m floor1
panels(b,1,8,8.40,10.05,w=1.15,arch=False,door_at=None)  # edge 1 L=41.3m floor2
panels(b,1,8,12.15,13.80,w=1.15,arch=False,door_at=None)  # edge 1 L=41.3m floor3
panels(b,2,9,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 2 L=45.8m floor0
panels(b,2,9,4.65,6.30,w=1.15,arch=False,door_at=None)  # edge 2 L=45.8m floor1
panels(b,2,9,8.40,10.05,w=1.15,arch=False,door_at=None)  # edge 2 L=45.8m floor2
panels(b,2,9,12.15,13.80,w=1.15,arch=False,door_at=None)  # edge 2 L=45.8m floor3
panels(b,3,9,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 3 L=44.0m floor0
panels(b,3,9,4.65,6.30,w=1.15,arch=False,door_at=None)  # edge 3 L=44.0m floor1
panels(b,3,9,8.40,10.05,w=1.15,arch=False,door_at=None)  # edge 3 L=44.0m floor2
panels(b,3,9,12.15,13.80,w=1.15,arch=False,door_at=None)  # edge 3 L=44.0m floor3
panels(b,4,1,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 4 L=4.6m floor0
panels(b,4,1,4.65,6.30,w=1.15,arch=False,door_at=None)  # edge 4 L=4.6m floor1
panels(b,4,1,8.40,10.05,w=1.15,arch=False,door_at=None)  # edge 4 L=4.6m floor2
panels(b,4,1,12.15,13.80,w=1.15,arch=False,door_at=None)  # edge 4 L=4.6m floor3
panels(b,5,1,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 5 L=5.2m floor0
panels(b,5,1,4.65,6.30,w=1.15,arch=False,door_at=None)  # edge 5 L=5.2m floor1
panels(b,5,1,8.40,10.05,w=1.15,arch=False,door_at=None)  # edge 5 L=5.2m floor2
panels(b,5,1,12.15,13.80,w=1.15,arch=False,door_at=None)  # edge 5 L=5.2m floor3
panels(b,6,3,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 6 L=16.4m floor0
panels(b,6,3,4.65,6.30,w=1.15,arch=False,door_at=None)  # edge 6 L=16.4m floor1
panels(b,6,3,8.40,10.05,w=1.15,arch=False,door_at=None)  # edge 6 L=16.4m floor2
panels(b,6,3,12.15,13.80,w=1.15,arch=False,door_at=None)  # edge 6 L=16.4m floor3
panels(b,7,6,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 7 L=28.1m floor0
panels(b,7,6,4.65,6.30,w=1.15,arch=False,door_at=None)  # edge 7 L=28.1m floor1
panels(b,7,6,8.40,10.05,w=1.15,arch=False,door_at=None)  # edge 7 L=28.1m floor2
panels(b,7,6,12.15,13.80,w=1.15,arch=False,door_at=None)  # edge 7 L=28.1m floor3
panels(b,8,12,0.90,2.55,w=1.15,arch=False,door_at=6)  # edge 8 L=60.6m floor0
panels(b,8,12,4.65,6.30,w=1.15,arch=False,door_at=None)  # edge 8 L=60.6m floor1
panels(b,8,12,8.40,10.05,w=1.15,arch=False,door_at=None)  # edge 8 L=60.6m floor2
panels(b,8,12,12.15,13.80,w=1.15,arch=False,door_at=None)  # edge 8 L=60.6m floor3
panels(b,9,1,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 9 L=5.6m floor0
panels(b,9,1,4.65,6.30,w=1.15,arch=False,door_at=None)  # edge 9 L=5.6m floor1
panels(b,9,1,8.40,10.05,w=1.15,arch=False,door_at=None)  # edge 9 L=5.6m floor2
panels(b,9,1,12.15,13.80,w=1.15,arch=False,door_at=None)  # edge 9 L=5.6m floor3
panels(b,10,2,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 10 L=8.8m floor0
panels(b,10,2,4.65,6.30,w=1.15,arch=False,door_at=None)  # edge 10 L=8.8m floor1
panels(b,10,2,8.40,10.05,w=1.15,arch=False,door_at=None)  # edge 10 L=8.8m floor2
panels(b,10,2,12.15,13.80,w=1.15,arch=False,door_at=None)  # edge 10 L=8.8m floor3
panels(b,11,1,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 11 L=6.5m floor0
panels(b,11,1,4.65,6.30,w=1.15,arch=False,door_at=None)  # edge 11 L=6.5m floor1
panels(b,11,1,8.40,10.05,w=1.15,arch=False,door_at=None)  # edge 11 L=6.5m floor2
panels(b,11,1,12.15,13.80,w=1.15,arch=False,door_at=None)  # edge 11 L=6.5m floor3
panels(b,12,1,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 12 L=5.1m floor0
panels(b,12,1,4.65,6.30,w=1.15,arch=False,door_at=None)  # edge 12 L=5.1m floor1
panels(b,12,1,8.40,10.05,w=1.15,arch=False,door_at=None)  # edge 12 L=5.1m floor2
panels(b,12,1,12.15,13.80,w=1.15,arch=False,door_at=None)  # edge 12 L=5.1m floor3
panels(b,13,2,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 13 L=8.8m floor0
panels(b,13,2,4.65,6.30,w=1.15,arch=False,door_at=None)  # edge 13 L=8.8m floor1
panels(b,13,2,8.40,10.05,w=1.15,arch=False,door_at=None)  # edge 13 L=8.8m floor2
panels(b,13,2,12.15,13.80,w=1.15,arch=False,door_at=None)  # edge 13 L=8.8m floor3
panels(b,14,1,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 14 L=7.4m floor0
panels(b,14,1,4.65,6.30,w=1.15,arch=False,door_at=None)  # edge 14 L=7.4m floor1
panels(b,14,1,8.40,10.05,w=1.15,arch=False,door_at=None)  # edge 14 L=7.4m floor2
panels(b,14,1,12.15,13.80,w=1.15,arch=False,door_at=None)  # edge 14 L=7.4m floor3
panels(b,15,3,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 15 L=12.8m floor0
panels(b,15,3,4.65,6.30,w=1.15,arch=False,door_at=None)  # edge 15 L=12.8m floor1
panels(b,15,3,8.40,10.05,w=1.15,arch=False,door_at=None)  # edge 15 L=12.8m floor2
panels(b,15,3,12.15,13.80,w=1.15,arch=False,door_at=None)  # edge 15 L=12.8m floor3
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
band(b,EAVE+0.3,EAVE+1.05,'wall',0.10)
band(b,EAVE+1.05,EAVE+1.25,'trim',0.16)
tx,ty=a[0]+(c[0]-a[0])*0.82,b.cy+(a[1]+(c[1]-a[1])*0.82-b.cy)*0.82
b.tower(tx-b.cx,ty-b.cy,4.0,15.2,roof_h=3.4)
band(b,EAVE-0.65,EAVE-0.15,'trim',0.16)
band(b,3.35,3.65,'trim',0.12)
# Independent review (separate agent, tranche7): DEMOTE held: footprint 6422m2/137x89m vs S7 103,172sf 4st+basement (~1915m2 footprint); includes adjacent non-nominated warehouse/additions
cap(b, EAVE+min(1.25, max(0.15, TOTAL-EAVE-0.05)))  # close hollow parapet with deck inside footprint
band2(b,EAVE-0.7,EAVE,'trim',0.22)
arch_front(b,FRONT,0.5,4.4,0.2,10.5,mat='wall')
finish(b,EAVE,TOTAL,['4st+basement deep red brick warehouse chamfered corner 3st cement entry frame, brick pilasters/quoins, segmental-arch window pairs, parapet belt courses pendants, elevator overruns+chimney; photo SE','Queue footprint 6422m2 height 8.714949607849121 floors None score 100.0 front edge 8'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=True,held_reason='HELD footprint 6422m2/137x89m vs S7 103172sqft 4st+basement (~1915m2 footprint); merged adjacent non-nominated warehouse/additions',mismatch='HELD footprint 6422m2/137x89m vs S7 103172sqft 4st+basement (~1915m2 footprint); merged adjacent non-nominated warehouse/additions',az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
