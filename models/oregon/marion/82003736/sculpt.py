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
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='82003736'; AZ=-60
# Queen of Angels Priory, Mount Angel — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 4st brick convent 37x120ft high stuccoed basement, Mansard attic dormers, west front symmetrical 5 bays each side central hip pavilion, segmental 2nd/round-arch 3rd sash, porch deck, square louvered belfry spire cross, 1902/1913 U wings; photos historic west front + north/west
b=B(REF,wall=(0.62, 0.42, 0.34),roof=(0.36, 0.34, 0.32),trim=(0.88, 0.84, 0.76),accent=(0.25, 0.3, 0.28))
EAVE=13.5; TOTAL=16.5; FRONT=42
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.gable_roof(EAVE,TOTAL,hip=True)  # indep review: Mansard attic roof, not flat
panels(b,0,1,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 0 L=3.2m floor0
panels(b,0,1,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 0 L=3.2m floor1
panels(b,0,1,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 0 L=3.2m floor2
panels(b,1,1,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 1 L=4.7m floor0
panels(b,1,1,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 1 L=4.7m floor1
panels(b,1,1,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 1 L=4.7m floor2
panels(b,2,1,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 2 L=4.7m floor0
panels(b,2,1,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 2 L=4.7m floor1
panels(b,2,1,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 2 L=4.7m floor2
panels(b,3,1,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 3 L=3.7m floor0
panels(b,3,1,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 3 L=3.7m floor1
panels(b,3,1,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 3 L=3.7m floor2
panels(b,4,1,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 4 L=4.4m floor0
panels(b,4,1,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 4 L=4.4m floor1
panels(b,4,1,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 4 L=4.4m floor2
panels(b,5,9,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 5 L=32.1m floor0
panels(b,5,9,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 5 L=32.1m floor1
panels(b,5,9,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 5 L=32.1m floor2
panels(b,6,4,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 6 L=13.6m floor0
panels(b,6,4,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 6 L=13.6m floor1
panels(b,6,4,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 6 L=13.6m floor2
panels(b,7,7,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 7 L=22.4m floor0
panels(b,7,7,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 7 L=22.4m floor1
panels(b,7,7,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 7 L=22.4m floor2
panels(b,8,1,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 8 L=2.5m floor0
panels(b,8,1,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 8 L=2.5m floor1
panels(b,8,1,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 8 L=2.5m floor2
panels(b,9,2,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 9 L=6.4m floor0
panels(b,9,2,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 9 L=6.4m floor1
panels(b,9,2,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 9 L=6.4m floor2
panels(b,10,4,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 10 L=14.9m floor0
panels(b,10,4,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 10 L=14.9m floor1
panels(b,10,4,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 10 L=14.9m floor2
panels(b,12,3,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 12 L=8.6m floor0
panels(b,12,3,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 12 L=8.6m floor1
panels(b,12,3,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 12 L=8.6m floor2
panels(b,13,2,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 13 L=8.4m floor0
panels(b,13,2,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 13 L=8.4m floor1
panels(b,13,2,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 13 L=8.4m floor2
panels(b,14,14,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 14 L=46.5m floor0
panels(b,14,14,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 14 L=46.5m floor1
panels(b,14,14,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 14 L=46.5m floor2
panels(b,15,2,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 15 L=7.9m floor0
panels(b,15,2,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 15 L=7.9m floor1
panels(b,15,2,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 15 L=7.9m floor2
panels(b,16,1,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 16 L=3.1m floor0
panels(b,16,1,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 16 L=3.1m floor1
panels(b,16,1,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 16 L=3.1m floor2
panels(b,17,2,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 17 L=6.0m floor0
panels(b,17,2,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 17 L=6.0m floor1
panels(b,17,2,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 17 L=6.0m floor2
panels(b,18,3,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 18 L=9.7m floor0
panels(b,18,3,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 18 L=9.7m floor1
panels(b,18,3,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 18 L=9.7m floor2
panels(b,19,2,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 19 L=8.5m floor0
panels(b,19,2,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 19 L=8.5m floor1
panels(b,19,2,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 19 L=8.5m floor2
panels(b,20,7,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 20 L=23.5m floor0
panels(b,20,7,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 20 L=23.5m floor1
panels(b,20,7,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 20 L=23.5m floor2
panels(b,21,3,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 21 L=10.4m floor0
panels(b,21,3,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 21 L=10.4m floor1
panels(b,21,3,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 21 L=10.4m floor2
panels(b,23,1,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 23 L=4.4m floor0
panels(b,23,1,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 23 L=4.4m floor1
panels(b,23,1,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 23 L=4.4m floor2
panels(b,25,2,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 25 L=5.3m floor0
panels(b,25,2,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 25 L=5.3m floor1
panels(b,25,2,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 25 L=5.3m floor2
panels(b,27,2,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 27 L=6.4m floor0
panels(b,27,2,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 27 L=6.4m floor1
panels(b,27,2,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 27 L=6.4m floor2
panels(b,28,1,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 28 L=2.4m floor0
panels(b,28,1,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 28 L=2.4m floor1
panels(b,28,1,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 28 L=2.4m floor2
panels(b,29,3,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 29 L=10.0m floor0
panels(b,29,3,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 29 L=10.0m floor1
panels(b,29,3,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 29 L=10.0m floor2
panels(b,30,4,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 30 L=13.0m floor0
panels(b,30,4,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 30 L=13.0m floor1
panels(b,30,4,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 30 L=13.0m floor2
panels(b,32,3,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 32 L=10.5m floor0
panels(b,32,3,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 32 L=10.5m floor1
panels(b,32,3,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 32 L=10.5m floor2
panels(b,34,4,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 34 L=14.7m floor0
panels(b,34,4,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 34 L=14.7m floor1
panels(b,34,4,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 34 L=14.7m floor2
panels(b,36,3,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 36 L=9.9m floor0
panels(b,36,3,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 36 L=9.9m floor1
panels(b,36,3,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 36 L=9.9m floor2
panels(b,38,5,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 38 L=15.5m floor0
panels(b,38,5,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 38 L=15.5m floor1
panels(b,38,5,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 38 L=15.5m floor2
panels(b,39,1,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 39 L=3.6m floor0
panels(b,39,1,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 39 L=3.6m floor1
panels(b,39,1,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 39 L=3.6m floor2
panels(b,40,2,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 40 L=8.5m floor0
panels(b,40,2,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 40 L=8.5m floor1
panels(b,40,2,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 40 L=8.5m floor2
panels(b,41,6,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 41 L=21.2m floor0
panels(b,41,6,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 41 L=21.2m floor1
panels(b,41,6,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 41 L=21.2m floor2
panels(b,42,5,0.8,2.6,w=0.9,arch=False,door_at=2)  # edge 42 L=15.5m floor0
panels(b,42,5,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 42 L=15.5m floor1
panels(b,42,5,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 42 L=15.5m floor2
panels(b,44,2,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 44 L=6.2m floor0
panels(b,44,2,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 44 L=6.2m floor1
panels(b,44,2,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 44 L=6.2m floor2
panels(b,45,1,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 45 L=3.9m floor0
panels(b,45,1,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 45 L=3.9m floor1
panels(b,45,1,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 45 L=3.9m floor2
panels(b,46,2,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 46 L=6.0m floor0
panels(b,46,2,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 46 L=6.0m floor1
panels(b,46,2,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 46 L=6.0m floor2
panels(b,47,1,0.8,2.6,w=0.9,arch=False,door_at=None)  # edge 47 L=3.9m floor0
panels(b,47,1,4.2,7.2,w=1.0,arch=True,door_at=None)  # edge 47 L=3.9m floor1
panels(b,47,1,8.6,11.4,w=1.0,arch=True,door_at=None)  # edge 47 L=3.9m floor2
band(b,0,3.2,'stone',0.08); band(b,12.8,13.4,'trim',0.24)
prism(b,bcx-14,bcy,2.6,13.0,17.5,mat='wall',n=4); cone(b,bcx-14,bcy,3.1,17.5,21.5,mat='roof',n=4)
for dy in range(-36,40,9): dormer(b,bcx-18,bcy+dy,14.2,w=1.1,d=1.1,h=1.3,yaw=4.71)
# Independent review fix: Section 7/photo: Mansard attic with dormers and a louvered belfry spire, not a flat roof; roof rebuilt as footprint hip (Mansard read) and belfry spire shortened from 24.5 m. Still held (complex footprint).
finish(b,EAVE,TOTAL,['Nomination: 4st brick convent 37x120ft high stuccoed basement, Mansard attic dormers, west front symmetrical 5 bays each side central hip pavilion, segmental 2nd/round-arch 3rd sash, porch deck, square louvered belfry spire cross, 1902/1913 U wings; photos historic west front + north/west', 'Queue footprint 2311m2 height None floors None score 99.9 front edge 42'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint 2311m2/58x107m spans whole priory complex beyond 37x120ft main block + U wings; modelled on footprint, needs rematch',mismatch='footprint-merged-complex',az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
