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
 {'gersId':'eedcb2c3-904c-4d35-bdce-dd6a96c7ac95','version':1,
  'outline':[[-122.6775016,45.5200644],[-122.6774228,45.52021],[-122.6777966,45.5203093],[-122.6778754,45.5201638],[-122.6775016,45.5200644]]},
]
footprints.use(FOOTPRINTS, name='Wilcox Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='89000058'; AZ=-81
# Wilcox Building, Portland — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 12st white brick/terra-cotta Sullivan column composition, 2st glazed terra-cotta base, near-white brick shaft paired sash, terra-cotta capital/frieze + projecting cornice, fronts SW 6th west + Washington north; photos NW corner + west elevation
b=B(REF,wall=(0.84, 0.8, 0.72),roof=(0.4, 0.38, 0.35),trim=(0.92, 0.89, 0.82),accent=(0.25, 0.3, 0.28))
EAVE=48.0; TOTAL=49.6; FRONT=2
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.walls(TOTAL,EAVE,mat='wall'); b.flat_roof(TOTAL-0.25,mat='roof')  # indep review: parapet to TOTAL, roof seated below parapet (was hollow inset slab at EAVE)
panels(b,0,7,0.6,6.8,w=1.6,arch=False,door_at=None)  # edge 0 L=17.2m floor0
panels(b,0,7,8.2,10.4,w=1.0,arch=False,door_at=None)  # edge 0 L=17.2m floor1
panels(b,0,7,11.6,13.8,w=1.0,arch=False,door_at=None)  # edge 0 L=17.2m floor2
panels(b,0,7,15.0,17.2,w=1.0,arch=False,door_at=None)  # edge 0 L=17.2m floor3
panels(b,0,7,18.4,20.6,w=1.0,arch=False,door_at=None)  # edge 0 L=17.2m floor4
panels(b,0,7,21.8,24.0,w=1.0,arch=False,door_at=None)  # edge 0 L=17.2m floor5
panels(b,0,7,25.2,27.4,w=1.0,arch=False,door_at=None)  # edge 0 L=17.2m floor6
panels(b,0,7,28.6,30.8,w=1.0,arch=False,door_at=None)  # edge 0 L=17.2m floor7
panels(b,0,7,32.0,34.2,w=1.0,arch=False,door_at=None)  # edge 0 L=17.2m floor8
panels(b,0,7,35.4,37.6,w=1.0,arch=False,door_at=None)  # edge 0 L=17.2m floor9
panels(b,0,7,38.8,41.0,w=1.0,arch=False,door_at=None)  # edge 0 L=17.2m floor10
panels(b,0,7,42.4,44.8,w=1.0,arch=False,door_at=None)  # edge 0 L=17.2m floor11
panels(b,0,7,45.6,47.6,w=1.0,arch=False,door_at=None)  # edge 0 L=17.2m floor12
panels(b,1,12,0.6,6.8,w=1.6,arch=False,door_at=None)  # edge 1 L=31.2m floor0
panels(b,1,12,8.2,10.4,w=1.0,arch=False,door_at=None)  # edge 1 L=31.2m floor1
panels(b,1,12,11.6,13.8,w=1.0,arch=False,door_at=None)  # edge 1 L=31.2m floor2
panels(b,1,12,15.0,17.2,w=1.0,arch=False,door_at=None)  # edge 1 L=31.2m floor3
panels(b,1,12,18.4,20.6,w=1.0,arch=False,door_at=None)  # edge 1 L=31.2m floor4
panels(b,1,12,21.8,24.0,w=1.0,arch=False,door_at=None)  # edge 1 L=31.2m floor5
panels(b,1,12,25.2,27.4,w=1.0,arch=False,door_at=None)  # edge 1 L=31.2m floor6
panels(b,1,12,28.6,30.8,w=1.0,arch=False,door_at=None)  # edge 1 L=31.2m floor7
panels(b,1,12,32.0,34.2,w=1.0,arch=False,door_at=None)  # edge 1 L=31.2m floor8
panels(b,1,12,35.4,37.6,w=1.0,arch=False,door_at=None)  # edge 1 L=31.2m floor9
panels(b,1,12,38.8,41.0,w=1.0,arch=False,door_at=None)  # edge 1 L=31.2m floor10
panels(b,1,12,42.4,44.8,w=1.0,arch=False,door_at=None)  # edge 1 L=31.2m floor11
panels(b,1,12,45.6,47.6,w=1.0,arch=False,door_at=None)  # edge 1 L=31.2m floor12
panels(b,2,6,0.6,6.8,w=1.6,arch=False,door_at=3)  # edge 2 L=17.2m floor0
panels(b,2,6,8.2,10.4,w=1.0,arch=False,door_at=None)  # edge 2 L=17.2m floor1
panels(b,2,6,11.6,13.8,w=1.0,arch=False,door_at=None)  # edge 2 L=17.2m floor2
panels(b,2,6,15.0,17.2,w=1.0,arch=False,door_at=None)  # edge 2 L=17.2m floor3
panels(b,2,6,18.4,20.6,w=1.0,arch=False,door_at=None)  # edge 2 L=17.2m floor4
panels(b,2,6,21.8,24.0,w=1.0,arch=False,door_at=None)  # edge 2 L=17.2m floor5
panels(b,2,6,25.2,27.4,w=1.0,arch=False,door_at=None)  # edge 2 L=17.2m floor6
panels(b,2,6,28.6,30.8,w=1.0,arch=False,door_at=None)  # edge 2 L=17.2m floor7
panels(b,2,6,32.0,34.2,w=1.0,arch=False,door_at=None)  # edge 2 L=17.2m floor8
panels(b,2,6,35.4,37.6,w=1.0,arch=False,door_at=None)  # edge 2 L=17.2m floor9
panels(b,2,6,38.8,41.0,w=1.0,arch=False,door_at=None)  # edge 2 L=17.2m floor10
panels(b,2,6,42.4,44.8,w=1.0,arch=False,door_at=None)  # edge 2 L=17.2m floor11
panels(b,2,6,45.6,47.6,w=1.0,arch=False,door_at=None)  # edge 2 L=17.2m floor12
panels(b,3,12,0.6,6.8,w=1.6,arch=False,door_at=None)  # edge 3 L=31.2m floor0
panels(b,3,12,8.2,10.4,w=1.0,arch=False,door_at=None)  # edge 3 L=31.2m floor1
panels(b,3,12,11.6,13.8,w=1.0,arch=False,door_at=None)  # edge 3 L=31.2m floor2
panels(b,3,12,15.0,17.2,w=1.0,arch=False,door_at=None)  # edge 3 L=31.2m floor3
panels(b,3,12,18.4,20.6,w=1.0,arch=False,door_at=None)  # edge 3 L=31.2m floor4
panels(b,3,12,21.8,24.0,w=1.0,arch=False,door_at=None)  # edge 3 L=31.2m floor5
panels(b,3,12,25.2,27.4,w=1.0,arch=False,door_at=None)  # edge 3 L=31.2m floor6
panels(b,3,12,28.6,30.8,w=1.0,arch=False,door_at=None)  # edge 3 L=31.2m floor7
panels(b,3,12,32.0,34.2,w=1.0,arch=False,door_at=None)  # edge 3 L=31.2m floor8
panels(b,3,12,35.4,37.6,w=1.0,arch=False,door_at=None)  # edge 3 L=31.2m floor9
panels(b,3,12,38.8,41.0,w=1.0,arch=False,door_at=None)  # edge 3 L=31.2m floor10
panels(b,3,12,42.4,44.8,w=1.0,arch=False,door_at=None)  # edge 3 L=31.2m floor11
panels(b,3,12,45.6,47.6,w=1.0,arch=False,door_at=None)  # edge 3 L=31.2m floor12
band(b,7.0,7.7,'trim',0.24); band(b,41.8,42.5,'trim',0.22); band(b,47.7,48.7,'trim',0.45)
# Independent review fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).
finish(b,EAVE,TOTAL,['Nomination: 12st white brick/terra-cotta Sullivan column composition, 2st glazed terra-cotta base, near-white brick shaft paired sash, terra-cotta capital/frieze + projecting cornice, fronts SW 6th west + Washington north; photos NW corner + west elevation', 'Queue footprint 540m2 height 48.0 floors 12 score 140.0 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
