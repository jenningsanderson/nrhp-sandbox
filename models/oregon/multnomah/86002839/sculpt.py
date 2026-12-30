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
 {'gersId':'b0311ee2-fdc4-441d-9dc3-af617baf1bcb','version':1,
  'outline':[[-122.6777136,45.5218072],[-122.6778592,45.5215392],[-122.6775316,45.5214518],[-122.6774857,45.5214396],[-122.6773401,45.5217075],[-122.6777136,45.5218072]]},
]
footprints.use(FOOTPRINTS, name='Wells Fargo Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='86002839'; AZ=-35
# Wells Fargo Building, Portland — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 12st+basement Italian Renaissance steel/masonry, 100x100ft, polychrome terra-cotta, 2st 5-bay semicircular arcade E/N, buff brick shaft triple-window modules, 2st capital, copper cornice+parapet; photos SW historic
b=B(REF,wall=(0.72, 0.6, 0.45),roof=(0.35, 0.45, 0.42),trim=(0.85, 0.78, 0.64),accent=(0.25, 0.3, 0.28))
EAVE=47.8; TOTAL=49.2; FRONT=3
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.walls(TOTAL,EAVE,mat='wall'); b.flat_roof(TOTAL-0.25,mat='roof')  # indep review: parapet to TOTAL, roof seated below parapet (was hollow inset slab at EAVE); band(b,EAVE-0.5,EAVE+0.35,'trim',0.18)
panels(b,0,14,0.6,6.2,w=1.7,arch=True,door_at=None)  # edge 0 L=31.7m floor0
panels(b,0,14,8.6,10.6,w=0.95,arch=False,door_at=None)  # edge 0 L=31.7m floor1
panels(b,0,14,11.9,13.9,w=0.95,arch=False,door_at=None)  # edge 0 L=31.7m floor2
panels(b,0,14,15.2,17.2,w=0.95,arch=False,door_at=None)  # edge 0 L=31.7m floor3
panels(b,0,14,18.5,20.5,w=0.95,arch=False,door_at=None)  # edge 0 L=31.7m floor4
panels(b,0,14,21.8,23.8,w=0.95,arch=False,door_at=None)  # edge 0 L=31.7m floor5
panels(b,0,14,25.1,27.1,w=0.95,arch=False,door_at=None)  # edge 0 L=31.7m floor6
panels(b,0,14,28.4,30.4,w=0.95,arch=False,door_at=None)  # edge 0 L=31.7m floor7
panels(b,0,14,31.7,33.7,w=0.95,arch=False,door_at=None)  # edge 0 L=31.7m floor8
panels(b,0,14,35.0,37.0,w=0.95,arch=False,door_at=None)  # edge 0 L=31.7m floor9
panels(b,0,14,38.3,40.3,w=0.95,arch=False,door_at=None)  # edge 0 L=31.7m floor10
panels(b,0,14,41.6,43.6,w=0.95,arch=False,door_at=None)  # edge 0 L=31.7m floor11
panels(b,0,14,44.6,46.6,w=0.95,arch=False,door_at=None)  # edge 0 L=31.7m floor12
panels(b,1,12,0.6,6.2,w=1.7,arch=True,door_at=None)  # edge 1 L=27.3m floor0
panels(b,1,12,8.6,10.6,w=0.95,arch=False,door_at=None)  # edge 1 L=27.3m floor1
panels(b,1,12,11.9,13.9,w=0.95,arch=False,door_at=None)  # edge 1 L=27.3m floor2
panels(b,1,12,15.2,17.2,w=0.95,arch=False,door_at=None)  # edge 1 L=27.3m floor3
panels(b,1,12,18.5,20.5,w=0.95,arch=False,door_at=None)  # edge 1 L=27.3m floor4
panels(b,1,12,21.8,23.8,w=0.95,arch=False,door_at=None)  # edge 1 L=27.3m floor5
panels(b,1,12,25.1,27.1,w=0.95,arch=False,door_at=None)  # edge 1 L=27.3m floor6
panels(b,1,12,28.4,30.4,w=0.95,arch=False,door_at=None)  # edge 1 L=27.3m floor7
panels(b,1,12,31.7,33.7,w=0.95,arch=False,door_at=None)  # edge 1 L=27.3m floor8
panels(b,1,12,35.0,37.0,w=0.95,arch=False,door_at=None)  # edge 1 L=27.3m floor9
panels(b,1,12,38.3,40.3,w=0.95,arch=False,door_at=None)  # edge 1 L=27.3m floor10
panels(b,1,12,41.6,43.6,w=0.95,arch=False,door_at=None)  # edge 1 L=27.3m floor11
panels(b,1,12,44.6,46.6,w=0.95,arch=False,door_at=None)  # edge 1 L=27.3m floor12
panels(b,2,2,0.6,6.2,w=1.7,arch=True,door_at=None)  # edge 2 L=3.8m floor0
panels(b,2,2,8.6,10.6,w=0.95,arch=False,door_at=None)  # edge 2 L=3.8m floor1
panels(b,2,2,11.9,13.9,w=0.95,arch=False,door_at=None)  # edge 2 L=3.8m floor2
panels(b,2,2,15.2,17.2,w=0.95,arch=False,door_at=None)  # edge 2 L=3.8m floor3
panels(b,2,2,18.5,20.5,w=0.95,arch=False,door_at=None)  # edge 2 L=3.8m floor4
panels(b,2,2,21.8,23.8,w=0.95,arch=False,door_at=None)  # edge 2 L=3.8m floor5
panels(b,2,2,25.1,27.1,w=0.95,arch=False,door_at=None)  # edge 2 L=3.8m floor6
panels(b,2,2,28.4,30.4,w=0.95,arch=False,door_at=None)  # edge 2 L=3.8m floor7
panels(b,2,2,31.7,33.7,w=0.95,arch=False,door_at=None)  # edge 2 L=3.8m floor8
panels(b,2,2,35.0,37.0,w=0.95,arch=False,door_at=None)  # edge 2 L=3.8m floor9
panels(b,2,2,38.3,40.3,w=0.95,arch=False,door_at=None)  # edge 2 L=3.8m floor10
panels(b,2,2,41.6,43.6,w=0.95,arch=False,door_at=None)  # edge 2 L=3.8m floor11
panels(b,2,2,44.6,46.6,w=0.95,arch=False,door_at=None)  # edge 2 L=3.8m floor12
panels(b,3,15,0.6,6.2,w=1.7,arch=True,door_at=7)  # edge 3 L=31.7m floor0
panels(b,3,15,8.6,10.6,w=0.95,arch=False,door_at=None)  # edge 3 L=31.7m floor1
panels(b,3,15,11.9,13.9,w=0.95,arch=False,door_at=None)  # edge 3 L=31.7m floor2
panels(b,3,15,15.2,17.2,w=0.95,arch=False,door_at=None)  # edge 3 L=31.7m floor3
panels(b,3,15,18.5,20.5,w=0.95,arch=False,door_at=None)  # edge 3 L=31.7m floor4
panels(b,3,15,21.8,23.8,w=0.95,arch=False,door_at=None)  # edge 3 L=31.7m floor5
panels(b,3,15,25.1,27.1,w=0.95,arch=False,door_at=None)  # edge 3 L=31.7m floor6
panels(b,3,15,28.4,30.4,w=0.95,arch=False,door_at=None)  # edge 3 L=31.7m floor7
panels(b,3,15,31.7,33.7,w=0.95,arch=False,door_at=None)  # edge 3 L=31.7m floor8
panels(b,3,15,35.0,37.0,w=0.95,arch=False,door_at=None)  # edge 3 L=31.7m floor9
panels(b,3,15,38.3,40.3,w=0.95,arch=False,door_at=None)  # edge 3 L=31.7m floor10
panels(b,3,15,41.6,43.6,w=0.95,arch=False,door_at=None)  # edge 3 L=31.7m floor11
panels(b,3,15,44.6,46.6,w=0.95,arch=False,door_at=None)  # edge 3 L=31.7m floor12
panels(b,4,14,0.6,6.2,w=1.7,arch=True,door_at=None)  # edge 4 L=31.1m floor0
panels(b,4,14,8.6,10.6,w=0.95,arch=False,door_at=None)  # edge 4 L=31.1m floor1
panels(b,4,14,11.9,13.9,w=0.95,arch=False,door_at=None)  # edge 4 L=31.1m floor2
panels(b,4,14,15.2,17.2,w=0.95,arch=False,door_at=None)  # edge 4 L=31.1m floor3
panels(b,4,14,18.5,20.5,w=0.95,arch=False,door_at=None)  # edge 4 L=31.1m floor4
panels(b,4,14,21.8,23.8,w=0.95,arch=False,door_at=None)  # edge 4 L=31.1m floor5
panels(b,4,14,25.1,27.1,w=0.95,arch=False,door_at=None)  # edge 4 L=31.1m floor6
panels(b,4,14,28.4,30.4,w=0.95,arch=False,door_at=None)  # edge 4 L=31.1m floor7
panels(b,4,14,31.7,33.7,w=0.95,arch=False,door_at=None)  # edge 4 L=31.1m floor8
panels(b,4,14,35.0,37.0,w=0.95,arch=False,door_at=None)  # edge 4 L=31.1m floor9
panels(b,4,14,38.3,40.3,w=0.95,arch=False,door_at=None)  # edge 4 L=31.1m floor10
panels(b,4,14,41.6,43.6,w=0.95,arch=False,door_at=None)  # edge 4 L=31.1m floor11
panels(b,4,14,44.6,46.6,w=0.95,arch=False,door_at=None)  # edge 4 L=31.1m floor12
band(b,7.3,7.9,'trim',0.22); band(b,40.6,41.2,'trim',0.2); band(b,47.4,48.4,'accent',0.42)
b.porch(FRONT,width_frac=0.22,h=7.4,depth=1.6)
# Independent review fix: roof was a mis-yawed 32.5 m box smaller than the 100x100 ft footprint, rendering as a green pyramid cap; replaced with footprint flat roof + parapet to TOTAL (copper cornice band retained).
finish(b,EAVE,TOTAL,['Nomination: 12st+basement Italian Renaissance steel/masonry, 100x100ft, polychrome terra-cotta, 2st 5-bay semicircular arcade E/N, buff brick shaft triple-window modules, 2st capital, copper cornice+parapet; photos SW historic', 'Queue footprint 994m2 height 47.8 floors 12 score 140.0 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
