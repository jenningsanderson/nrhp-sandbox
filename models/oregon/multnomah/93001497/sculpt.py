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
 {'gersId':'3f846484-ff93-4ce8-9c38-beaad8fb9ff7','version':1,
  'outline':[[-122.6767263,45.5197168],[-122.6769066,45.5197646],[-122.6769286,45.5197238],[-122.6769387,45.5197051],[-122.6770481,45.5195024],[-122.6766797,45.5194047],[-122.6765381,45.5196669],[-122.6767263,45.5197168]]},
]
footprints.use(FOOTPRINTS, name='Yeon Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='93001497'; AZ=-81
# Yeon Building, Portland — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 15st white glazed terra-cotta Commercial skyscraper 100x100ft U-plan, rusticated 2nd, smooth shaft widely separated sash medallions, giant-order cornice, 15th dentil course (original cornice removed 1938), fronts 5th west/Alder south; photos SW/south elevation
b=B(REF,wall=(0.88, 0.86, 0.8),roof=(0.4, 0.38, 0.36),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.3, 0.28))
EAVE=60.0; TOTAL=61.6; FRONT=3
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.walls(TOTAL,EAVE,mat='wall'); b.flat_roof(TOTAL-0.25,mat='roof')  # indep review: parapet to TOTAL, roof seated below parapet (was hollow inset slab at EAVE)
panels(b,0,5,0.6,6.8,w=1.5,arch=False,door_at=None)  # edge 0 L=15.0m floor0
panels(b,0,5,8.0,10.6,w=1.05,arch=False,door_at=None)  # edge 0 L=15.0m floor1
panels(b,0,5,12.0,14.6,w=1.0,arch=False,door_at=None)  # edge 0 L=15.0m floor2
panels(b,0,5,16.0,18.6,w=1.0,arch=False,door_at=None)  # edge 0 L=15.0m floor3
panels(b,0,5,20.0,22.6,w=1.0,arch=False,door_at=None)  # edge 0 L=15.0m floor4
panels(b,0,5,24.0,26.6,w=1.0,arch=False,door_at=None)  # edge 0 L=15.0m floor5
panels(b,0,5,28.0,30.6,w=1.0,arch=False,door_at=None)  # edge 0 L=15.0m floor6
panels(b,0,5,32.0,34.6,w=1.0,arch=False,door_at=None)  # edge 0 L=15.0m floor7
panels(b,0,5,36.0,38.6,w=1.0,arch=False,door_at=None)  # edge 0 L=15.0m floor8
panels(b,0,5,40.0,42.6,w=1.0,arch=False,door_at=None)  # edge 0 L=15.0m floor9
panels(b,0,5,44.0,46.6,w=1.0,arch=False,door_at=None)  # edge 0 L=15.0m floor10
panels(b,0,5,48.0,50.6,w=1.0,arch=False,door_at=None)  # edge 0 L=15.0m floor11
panels(b,0,5,52.0,54.6,w=1.0,arch=False,door_at=None)  # edge 0 L=15.0m floor12
panels(b,0,5,56.2,59.2,w=1.05,arch=False,door_at=None)  # edge 0 L=15.0m floor13
panels(b,1,2,0.6,6.8,w=1.5,arch=False,door_at=None)  # edge 1 L=4.8m floor0
panels(b,1,2,8.0,10.6,w=1.05,arch=False,door_at=None)  # edge 1 L=4.8m floor1
panels(b,1,2,12.0,14.6,w=1.0,arch=False,door_at=None)  # edge 1 L=4.8m floor2
panels(b,1,2,16.0,18.6,w=1.0,arch=False,door_at=None)  # edge 1 L=4.8m floor3
panels(b,1,2,20.0,22.6,w=1.0,arch=False,door_at=None)  # edge 1 L=4.8m floor4
panels(b,1,2,24.0,26.6,w=1.0,arch=False,door_at=None)  # edge 1 L=4.8m floor5
panels(b,1,2,28.0,30.6,w=1.0,arch=False,door_at=None)  # edge 1 L=4.8m floor6
panels(b,1,2,32.0,34.6,w=1.0,arch=False,door_at=None)  # edge 1 L=4.8m floor7
panels(b,1,2,36.0,38.6,w=1.0,arch=False,door_at=None)  # edge 1 L=4.8m floor8
panels(b,1,2,40.0,42.6,w=1.0,arch=False,door_at=None)  # edge 1 L=4.8m floor9
panels(b,1,2,44.0,46.6,w=1.0,arch=False,door_at=None)  # edge 1 L=4.8m floor10
panels(b,1,2,48.0,50.6,w=1.0,arch=False,door_at=None)  # edge 1 L=4.8m floor11
panels(b,1,2,52.0,54.6,w=1.0,arch=False,door_at=None)  # edge 1 L=4.8m floor12
panels(b,1,2,56.2,59.2,w=1.05,arch=False,door_at=None)  # edge 1 L=4.8m floor13
panels(b,3,8,0.6,6.8,w=1.5,arch=False,door_at=4)  # edge 3 L=24.0m floor0
panels(b,3,8,8.0,10.6,w=1.05,arch=False,door_at=None)  # edge 3 L=24.0m floor1
panels(b,3,8,12.0,14.6,w=1.0,arch=False,door_at=None)  # edge 3 L=24.0m floor2
panels(b,3,8,16.0,18.6,w=1.0,arch=False,door_at=None)  # edge 3 L=24.0m floor3
panels(b,3,8,20.0,22.6,w=1.0,arch=False,door_at=None)  # edge 3 L=24.0m floor4
panels(b,3,8,24.0,26.6,w=1.0,arch=False,door_at=None)  # edge 3 L=24.0m floor5
panels(b,3,8,28.0,30.6,w=1.0,arch=False,door_at=None)  # edge 3 L=24.0m floor6
panels(b,3,8,32.0,34.6,w=1.0,arch=False,door_at=None)  # edge 3 L=24.0m floor7
panels(b,3,8,36.0,38.6,w=1.0,arch=False,door_at=None)  # edge 3 L=24.0m floor8
panels(b,3,8,40.0,42.6,w=1.0,arch=False,door_at=None)  # edge 3 L=24.0m floor9
panels(b,3,8,44.0,46.6,w=1.0,arch=False,door_at=None)  # edge 3 L=24.0m floor10
panels(b,3,8,48.0,50.6,w=1.0,arch=False,door_at=None)  # edge 3 L=24.0m floor11
panels(b,3,8,52.0,54.6,w=1.0,arch=False,door_at=None)  # edge 3 L=24.0m floor12
panels(b,3,8,56.2,59.2,w=1.05,arch=False,door_at=None)  # edge 3 L=24.0m floor13
panels(b,4,10,0.6,6.8,w=1.5,arch=False,door_at=None)  # edge 4 L=30.7m floor0
panels(b,4,10,8.0,10.6,w=1.05,arch=False,door_at=None)  # edge 4 L=30.7m floor1
panels(b,4,10,12.0,14.6,w=1.0,arch=False,door_at=None)  # edge 4 L=30.7m floor2
panels(b,4,10,16.0,18.6,w=1.0,arch=False,door_at=None)  # edge 4 L=30.7m floor3
panels(b,4,10,20.0,22.6,w=1.0,arch=False,door_at=None)  # edge 4 L=30.7m floor4
panels(b,4,10,24.0,26.6,w=1.0,arch=False,door_at=None)  # edge 4 L=30.7m floor5
panels(b,4,10,28.0,30.6,w=1.0,arch=False,door_at=None)  # edge 4 L=30.7m floor6
panels(b,4,10,32.0,34.6,w=1.0,arch=False,door_at=None)  # edge 4 L=30.7m floor7
panels(b,4,10,36.0,38.6,w=1.0,arch=False,door_at=None)  # edge 4 L=30.7m floor8
panels(b,4,10,40.0,42.6,w=1.0,arch=False,door_at=None)  # edge 4 L=30.7m floor9
panels(b,4,10,44.0,46.6,w=1.0,arch=False,door_at=None)  # edge 4 L=30.7m floor10
panels(b,4,10,48.0,50.6,w=1.0,arch=False,door_at=None)  # edge 4 L=30.7m floor11
panels(b,4,10,52.0,54.6,w=1.0,arch=False,door_at=None)  # edge 4 L=30.7m floor12
panels(b,4,10,56.2,59.2,w=1.05,arch=False,door_at=None)  # edge 4 L=30.7m floor13
panels(b,5,10,0.6,6.8,w=1.5,arch=False,door_at=None)  # edge 5 L=31.0m floor0
panels(b,5,10,8.0,10.6,w=1.05,arch=False,door_at=None)  # edge 5 L=31.0m floor1
panels(b,5,10,12.0,14.6,w=1.0,arch=False,door_at=None)  # edge 5 L=31.0m floor2
panels(b,5,10,16.0,18.6,w=1.0,arch=False,door_at=None)  # edge 5 L=31.0m floor3
panels(b,5,10,20.0,22.6,w=1.0,arch=False,door_at=None)  # edge 5 L=31.0m floor4
panels(b,5,10,24.0,26.6,w=1.0,arch=False,door_at=None)  # edge 5 L=31.0m floor5
panels(b,5,10,28.0,30.6,w=1.0,arch=False,door_at=None)  # edge 5 L=31.0m floor6
panels(b,5,10,32.0,34.6,w=1.0,arch=False,door_at=None)  # edge 5 L=31.0m floor7
panels(b,5,10,36.0,38.6,w=1.0,arch=False,door_at=None)  # edge 5 L=31.0m floor8
panels(b,5,10,40.0,42.6,w=1.0,arch=False,door_at=None)  # edge 5 L=31.0m floor9
panels(b,5,10,44.0,46.6,w=1.0,arch=False,door_at=None)  # edge 5 L=31.0m floor10
panels(b,5,10,48.0,50.6,w=1.0,arch=False,door_at=None)  # edge 5 L=31.0m floor11
panels(b,5,10,52.0,54.6,w=1.0,arch=False,door_at=None)  # edge 5 L=31.0m floor12
panels(b,5,10,56.2,59.2,w=1.05,arch=False,door_at=None)  # edge 5 L=31.0m floor13
panels(b,6,5,0.6,6.8,w=1.5,arch=False,door_at=None)  # edge 6 L=15.7m floor0
panels(b,6,5,8.0,10.6,w=1.05,arch=False,door_at=None)  # edge 6 L=15.7m floor1
panels(b,6,5,12.0,14.6,w=1.0,arch=False,door_at=None)  # edge 6 L=15.7m floor2
panels(b,6,5,16.0,18.6,w=1.0,arch=False,door_at=None)  # edge 6 L=15.7m floor3
panels(b,6,5,20.0,22.6,w=1.0,arch=False,door_at=None)  # edge 6 L=15.7m floor4
panels(b,6,5,24.0,26.6,w=1.0,arch=False,door_at=None)  # edge 6 L=15.7m floor5
panels(b,6,5,28.0,30.6,w=1.0,arch=False,door_at=None)  # edge 6 L=15.7m floor6
panels(b,6,5,32.0,34.6,w=1.0,arch=False,door_at=None)  # edge 6 L=15.7m floor7
panels(b,6,5,36.0,38.6,w=1.0,arch=False,door_at=None)  # edge 6 L=15.7m floor8
panels(b,6,5,40.0,42.6,w=1.0,arch=False,door_at=None)  # edge 6 L=15.7m floor9
panels(b,6,5,44.0,46.6,w=1.0,arch=False,door_at=None)  # edge 6 L=15.7m floor10
panels(b,6,5,48.0,50.6,w=1.0,arch=False,door_at=None)  # edge 6 L=15.7m floor11
panels(b,6,5,52.0,54.6,w=1.0,arch=False,door_at=None)  # edge 6 L=15.7m floor12
panels(b,6,5,56.2,59.2,w=1.05,arch=False,door_at=None)  # edge 6 L=15.7m floor13
band(b,7.1,7.8,'trim',0.26); band(b,55.4,56.2,'trim',0.3); band(b,59.5,60.5,'trim',0.4)
b.porch(FRONT,width_frac=0.18,h=6.4,depth=1.5)
# Independent review fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).
finish(b,EAVE,TOTAL,['Nomination: 15st white glazed terra-cotta Commercial skyscraper 100x100ft U-plan, rusticated 2nd, smooth shaft widely separated sash medallions, giant-order cornice, 15th dentil course (original cornice removed 1938), fronts 5th west/Alder south; photos SW/south elevation', 'Queue footprint 958m2 height 60.0 floors 15 score 140.0 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
