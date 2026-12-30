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
 {'gersId':'a06bc78b-e0a2-49d1-93f3-b2bbecb53501','version':1,
  'outline':[[-122.6803308,45.5206784],[-122.6805202,45.5207292],[-122.6806607,45.520472],[-122.680497,45.5204281],[-122.6804712,45.5204212],[-122.6803308,45.5206784]]},
]
footprints.use(FOOTPRINTS, name='Woodlark Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='14000482'; AZ=99
# Woodlark Building, Portland — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 9st 50x100ft cream face brick/terra-cotta 3-part base-mezzanine/shaft/arched top floor, belt cornice, pilaster bays paired windows, dentil cornice entablature, arched terra-cotta SE entry; embedded photos in Text (Photos PDF not digitized) ext/entry viewed
b=B(REF,wall=(0.78, 0.72, 0.62),roof=(0.38, 0.36, 0.34),trim=(0.88, 0.84, 0.76),accent=(0.25, 0.3, 0.28))
EAVE=36.8; TOTAL=38.2; FRONT=4
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.walls(TOTAL,EAVE,mat='wall'); b.flat_roof(TOTAL-0.25,mat='roof')  # indep review: parapet to TOTAL, roof seated below parapet (was hollow inset slab at EAVE)
panels(b,0,5,0.6,6.4,w=1.7,arch=False,door_at=None)  # edge 0 L=15.8m floor0
panels(b,0,5,7.6,10.2,w=1.1,arch=False,door_at=None)  # edge 0 L=15.8m floor1
panels(b,0,5,11.4,13.8,w=1.0,arch=False,door_at=None)  # edge 0 L=15.8m floor2
panels(b,0,5,15.0,17.4,w=1.0,arch=False,door_at=None)  # edge 0 L=15.8m floor3
panels(b,0,5,18.6,21.0,w=1.0,arch=False,door_at=None)  # edge 0 L=15.8m floor4
panels(b,0,5,22.2,24.6,w=1.0,arch=False,door_at=None)  # edge 0 L=15.8m floor5
panels(b,0,5,25.8,28.2,w=1.0,arch=False,door_at=None)  # edge 0 L=15.8m floor6
panels(b,0,5,29.4,31.8,w=1.0,arch=False,door_at=None)  # edge 0 L=15.8m floor7
panels(b,0,5,33.0,35.8,w=1.05,arch=True,door_at=None)  # edge 0 L=15.8m floor8
panels(b,1,10,0.6,6.4,w=1.7,arch=False,door_at=None)  # edge 1 L=30.5m floor0
panels(b,1,10,7.6,10.2,w=1.1,arch=False,door_at=None)  # edge 1 L=30.5m floor1
panels(b,1,10,11.4,13.8,w=1.0,arch=False,door_at=None)  # edge 1 L=30.5m floor2
panels(b,1,10,15.0,17.4,w=1.0,arch=False,door_at=None)  # edge 1 L=30.5m floor3
panels(b,1,10,18.6,21.0,w=1.0,arch=False,door_at=None)  # edge 1 L=30.5m floor4
panels(b,1,10,22.2,24.6,w=1.0,arch=False,door_at=None)  # edge 1 L=30.5m floor5
panels(b,1,10,25.8,28.2,w=1.0,arch=False,door_at=None)  # edge 1 L=30.5m floor6
panels(b,1,10,29.4,31.8,w=1.0,arch=False,door_at=None)  # edge 1 L=30.5m floor7
panels(b,1,10,33.0,35.8,w=1.05,arch=True,door_at=None)  # edge 1 L=30.5m floor8
panels(b,2,5,0.6,6.4,w=1.7,arch=False,door_at=None)  # edge 2 L=13.7m floor0
panels(b,2,5,7.6,10.2,w=1.1,arch=False,door_at=None)  # edge 2 L=13.7m floor1
panels(b,2,5,11.4,13.8,w=1.0,arch=False,door_at=None)  # edge 2 L=13.7m floor2
panels(b,2,5,15.0,17.4,w=1.0,arch=False,door_at=None)  # edge 2 L=13.7m floor3
panels(b,2,5,18.6,21.0,w=1.0,arch=False,door_at=None)  # edge 2 L=13.7m floor4
panels(b,2,5,22.2,24.6,w=1.0,arch=False,door_at=None)  # edge 2 L=13.7m floor5
panels(b,2,5,25.8,28.2,w=1.0,arch=False,door_at=None)  # edge 2 L=13.7m floor6
panels(b,2,5,29.4,31.8,w=1.0,arch=False,door_at=None)  # edge 2 L=13.7m floor7
panels(b,2,5,33.0,35.8,w=1.05,arch=True,door_at=None)  # edge 2 L=13.7m floor8
panels(b,4,10,0.6,6.4,w=1.7,arch=False,door_at=5)  # edge 4 L=30.5m floor0
panels(b,4,10,7.6,10.2,w=1.1,arch=False,door_at=None)  # edge 4 L=30.5m floor1
panels(b,4,10,11.4,13.8,w=1.0,arch=False,door_at=None)  # edge 4 L=30.5m floor2
panels(b,4,10,15.0,17.4,w=1.0,arch=False,door_at=None)  # edge 4 L=30.5m floor3
panels(b,4,10,18.6,21.0,w=1.0,arch=False,door_at=None)  # edge 4 L=30.5m floor4
panels(b,4,10,22.2,24.6,w=1.0,arch=False,door_at=None)  # edge 4 L=30.5m floor5
panels(b,4,10,25.8,28.2,w=1.0,arch=False,door_at=None)  # edge 4 L=30.5m floor6
panels(b,4,10,29.4,31.8,w=1.0,arch=False,door_at=None)  # edge 4 L=30.5m floor7
panels(b,4,10,33.0,35.8,w=1.05,arch=True,door_at=None)  # edge 4 L=30.5m floor8
band(b,6.7,7.3,'trim',0.24); band(b,32.5,33.1,'trim',0.2); band(b,36.4,37.4,'trim',0.42)
b.porch(FRONT,width_frac=0.14,h=5.2,depth=1.4)
# Independent review fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).
finish(b,EAVE,TOTAL,['Nomination: 9st 50x100ft cream face brick/terra-cotta 3-part base-mezzanine/shaft/arched top floor, belt cornice, pilaster bays paired windows, dentil cornice entablature, arched terra-cotta SE entry; embedded photos in Text (Photos PDF not digitized) ext/entry viewed', 'Queue footprint 485m2 height 36.8 floors 8 score 116.7 front edge 4'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
