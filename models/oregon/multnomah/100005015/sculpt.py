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
 {'gersId':'b793cade-c51e-40d3-9e1e-ec8e1a0f6561','version':1,
  'outline':[[-122.6825052,45.5182015],[-122.6828697,45.5182989],[-122.682884,45.5183027],[-122.6830219,45.5180494],[-122.6828398,45.5180007],[-122.682762,45.5181436],[-122.6827129,45.5181305],[-122.6827909,45.5179871],[-122.6826433,45.5179477],[-122.6826387,45.5179561],[-122.6825052,45.5182015]]},
]
footprints.use(FOOTPRINTS, name='Wheeldon Annex')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='100005015'; AZ=9
# Wheeldon Annex, Portland — bespoke manual sculpt, tranche9
# Evidence read/viewed: SUBSTITUTE Oregon SHPO nomination PDF (NPS Text/Photos not digitized): 5st+basement buff brick Italian Renaissance U-plan south entry court, rusticated ground banding, corbeled belt course, panelized frieze bracketed sheet-metal cornice, tripartite/paired multi-pane sash, arched courtyard entry; substitute photos south/west/courtyard viewed
b=B(REF,wall=(0.76, 0.66, 0.52),roof=(0.4, 0.38, 0.36),trim=(0.88, 0.82, 0.72),accent=(0.25, 0.3, 0.28))
EAVE=20.2; TOTAL=21.6; FRONT=7
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.walls(TOTAL,EAVE,mat='wall'); b.flat_roof(TOTAL-0.25,mat='roof')  # indep review: parapet to TOTAL, roof seated below parapet (was hollow inset slab)
panels(b,0,12,0.8,4.0,w=1.25,arch=False,door_at=None)  # edge 0 L=30.4m floor0
panels(b,0,12,5.2,7.8,w=1.1,arch=False,door_at=None)  # edge 0 L=30.4m floor1
panels(b,0,12,9.0,11.6,w=1.1,arch=False,door_at=None)  # edge 0 L=30.4m floor2
panels(b,0,12,12.8,15.4,w=1.1,arch=False,door_at=None)  # edge 0 L=30.4m floor3
panels(b,0,12,16.6,19.4,w=1.1,arch=False,door_at=None)  # edge 0 L=30.4m floor4
panels(b,2,12,0.8,4.0,w=1.25,arch=False,door_at=None)  # edge 2 L=30.0m floor0
panels(b,2,12,5.2,7.8,w=1.1,arch=False,door_at=None)  # edge 2 L=30.0m floor1
panels(b,2,12,9.0,11.6,w=1.1,arch=False,door_at=None)  # edge 2 L=30.0m floor2
panels(b,2,12,12.8,15.4,w=1.1,arch=False,door_at=None)  # edge 2 L=30.0m floor3
panels(b,2,12,16.6,19.4,w=1.1,arch=False,door_at=None)  # edge 2 L=30.0m floor4
panels(b,3,6,0.8,4.0,w=1.25,arch=False,door_at=None)  # edge 3 L=15.2m floor0
panels(b,3,6,5.2,7.8,w=1.1,arch=False,door_at=None)  # edge 3 L=15.2m floor1
panels(b,3,6,9.0,11.6,w=1.1,arch=False,door_at=None)  # edge 3 L=15.2m floor2
panels(b,3,6,12.8,15.4,w=1.1,arch=False,door_at=None)  # edge 3 L=15.2m floor3
panels(b,3,6,16.6,19.4,w=1.1,arch=False,door_at=None)  # edge 3 L=15.2m floor4
panels(b,4,7,0.8,4.0,w=1.25,arch=False,door_at=None)  # edge 4 L=16.9m floor0
panels(b,4,7,5.2,7.8,w=1.1,arch=False,door_at=None)  # edge 4 L=16.9m floor1
panels(b,4,7,9.0,11.6,w=1.1,arch=False,door_at=None)  # edge 4 L=16.9m floor2
panels(b,4,7,12.8,15.4,w=1.1,arch=False,door_at=None)  # edge 4 L=16.9m floor3
panels(b,4,7,16.6,19.4,w=1.1,arch=False,door_at=None)  # edge 4 L=16.9m floor4
panels(b,5,2,0.8,4.0,w=1.25,arch=False,door_at=None)  # edge 5 L=4.1m floor0
panels(b,5,2,5.2,7.8,w=1.1,arch=False,door_at=None)  # edge 5 L=4.1m floor1
panels(b,5,2,9.0,11.6,w=1.1,arch=False,door_at=None)  # edge 5 L=4.1m floor2
panels(b,5,2,12.8,15.4,w=1.1,arch=False,door_at=None)  # edge 5 L=4.1m floor3
panels(b,5,2,16.6,19.4,w=1.1,arch=False,door_at=None)  # edge 5 L=4.1m floor4
panels(b,6,7,0.8,4.0,w=1.25,arch=False,door_at=None)  # edge 6 L=17.0m floor0
panels(b,6,7,5.2,7.8,w=1.1,arch=False,door_at=None)  # edge 6 L=17.0m floor1
panels(b,6,7,9.0,11.6,w=1.1,arch=False,door_at=None)  # edge 6 L=17.0m floor2
panels(b,6,7,12.8,15.4,w=1.1,arch=False,door_at=None)  # edge 6 L=17.0m floor3
panels(b,6,7,16.6,19.4,w=1.1,arch=False,door_at=None)  # edge 6 L=17.0m floor4
panels(b,7,5,0.8,4.0,w=1.25,arch=False,door_at=2)  # edge 7 L=12.3m floor0
panels(b,7,5,5.2,7.8,w=1.1,arch=False,door_at=None)  # edge 7 L=12.3m floor1
panels(b,7,5,9.0,11.6,w=1.1,arch=False,door_at=None)  # edge 7 L=12.3m floor2
panels(b,7,5,12.8,15.4,w=1.1,arch=False,door_at=None)  # edge 7 L=12.3m floor3
panels(b,7,5,16.6,19.4,w=1.1,arch=False,door_at=None)  # edge 7 L=12.3m floor4
panels(b,9,11,0.8,4.0,w=1.25,arch=False,door_at=None)  # edge 9 L=29.1m floor0
panels(b,9,11,5.2,7.8,w=1.1,arch=False,door_at=None)  # edge 9 L=29.1m floor1
panels(b,9,11,9.0,11.6,w=1.1,arch=False,door_at=None)  # edge 9 L=29.1m floor2
panels(b,9,11,12.8,15.4,w=1.1,arch=False,door_at=None)  # edge 9 L=29.1m floor3
panels(b,9,11,16.6,19.4,w=1.1,arch=False,door_at=None)  # edge 9 L=29.1m floor4
band(b,0,4.4,'stone',0.08); band(b,15.9,16.4,'trim',0.18); band(b,19.8,20.9,'trim',0.38)
b.porch(FRONT,width_frac=0.3,h=4.2,depth=1.5)
finish(b,EAVE,TOTAL,['SUBSTITUTE Oregon SHPO nomination PDF (NPS Text/Photos not digitized): 5st+basement buff brick Italian Renaissance U-plan south entry court, rusticated ground banding, corbeled belt course, panelized frieze bracketed sheet-metal cornice, tripartite/paired multi-pane sash, arched courtyard entry; substitute photos south/west/courtyard viewed', 'Queue footprint 885m2 height 23.0 floors 6 score 100.0 front edge 7'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=['SUBSTITUTE Oregon SHPO nomination PDF https://www.oregon.gov/oprd/OH/Documents/OR_MultnomahCounty_WheeldonAnnex.pdf cached conflation/oregon/cache/100005015-substitute-SHPO.pdf (NPS Text/Photos PDFs are not-digitized placeholders)', 'Overture footprint/height/GERS from conflation/oregon/queue.json'],held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
