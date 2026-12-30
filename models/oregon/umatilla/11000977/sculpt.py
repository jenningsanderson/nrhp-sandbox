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
 {'gersId':'a49eacfc-38c3-4c8d-bb91-740402535eec','version':4,
  'outline':[[-118.4061473,45.8408847],[-118.4060845,45.8408825],[-118.4060893,45.8408136],[-118.4059862,45.8408101],[-118.4059734,45.8409937],[-118.4061152,45.8409985],[-118.4061198,45.8409332],[-118.4061439,45.840934],[-118.4061473,45.8408847]]},
]
footprints.use(FOOTPRINTS, name='Winn Barn')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='11000977'; AZ=27
# Winn Barn, Weston — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 1916 2st gothic-arch barn 40x60ft barn-red shiplap white trim, wood-shingle curved roof flared eaves, 2 metal ventilators weathervanes ridge, east shed dormer, south diamond window Dutch doors; embedded photos in Text (Photos PDF not digitized) color ext viewed
b=B(REF,wall=(0.62, 0.2, 0.16),roof=(0.45, 0.4, 0.34),trim=(0.94, 0.93, 0.9),accent=(0.25, 0.3, 0.28))
EAVE=4.0; TOTAL=10.8; FRONT=2
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
gable_prism(b,bcx,bcy,12.5,19.5,EAVE,TOTAL,axis='y',over=0.35,yaw=0)
panels(b,0,1,0.9,2.5,w=0.95,arch=False,door_at=None)  # edge 0 L=4.9m floor0
panels(b,0,1,4.6,6.2,w=0.95,arch=False,door_at=None)  # edge 0 L=4.9m floor1
panels(b,1,2,0.9,2.5,w=0.95,arch=False,door_at=None)  # edge 1 L=7.6m floor0
panels(b,1,2,4.6,6.2,w=0.95,arch=False,door_at=None)  # edge 1 L=7.6m floor1
panels(b,2,3,0.9,2.5,w=0.95,arch=False,door_at=1)  # edge 2 L=8.0m floor0
panels(b,2,3,4.6,6.2,w=0.95,arch=False,door_at=None)  # edge 2 L=8.0m floor1
panels(b,3,6,0.9,2.5,w=0.95,arch=False,door_at=None)  # edge 3 L=20.3m floor0
panels(b,4,3,0.9,2.5,w=0.95,arch=False,door_at=None)  # edge 4 L=11.0m floor0
panels(b,5,2,0.9,2.5,w=0.95,arch=False,door_at=None)  # edge 5 L=7.2m floor0
panels(b,5,2,4.6,6.2,w=0.95,arch=False,door_at=None)  # edge 5 L=7.2m floor1
panels(b,7,2,0.9,2.5,w=0.95,arch=False,door_at=None)  # edge 7 L=5.5m floor0
panels(b,7,2,4.6,6.2,w=0.95,arch=False,door_at=None)  # edge 7 L=5.5m floor1
gable_prism(b,bcx,bcy,8.5,19.5,7.2,10.8,axis='y',over=0.25)
band(b,0,0.85,'stone',0.1)
for dy in (-5,5): prism(b,bcx,bcy+dy,0.75,10.2,11.4,mat='trim',n=10); cone(b,bcx,bcy+dy,0.95,11.4,12.4,mat='accent',n=10)
shed(b,bcx+4.6,bcy,2.6,4.2,6.8,5.8,1,0)
b.box('trim',bcx,bcy-10.15,8.6,9.7,1.1,0.18,yaw=0.785)
# Independent review fix: embedded photos: long barn sides have only low windows under the gothic-arch roof (upper windows are in the gable ends/dormer); removed the floating upper panel rows from both long sides.
finish(b,EAVE,TOTAL,['Nomination: 1916 2st gothic-arch barn 40x60ft barn-red shiplap white trim, wood-shingle curved roof flared eaves, 2 metal ventilators weathervanes ridge, east shed dormer, south diamond window Dutch doors; embedded photos in Text (Photos PDF not digitized) color ext viewed', 'Queue footprint 213m2 height 5.539402484893799 floors None score 116.6 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
