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
 {'gersId':'a168165a-ab1e-478c-be43-ecc168981f70','version':2,
  'outline':[[-116.9949243,43.8760028],[-116.9948514,43.8760027],[-116.9948514,43.8760026],[-116.9946679,43.8760023],[-116.9946674,43.876142],[-116.9947997,43.8761423],[-116.9947992,43.8762567],[-116.9949234,43.8762569],[-116.9949243,43.8760028]]},
]
footprints.use(FOOTPRINTS, name='Vinsonhaler Blacksmith Shop')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='96000983'; AZ=30
# Vinsonhaler Blacksmith Shop, Nyssa — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 1st vernacular industrial shop 30x50ft concrete lower/brick upper, stepped wood false front south with signage, large swinging doors, gable comp shingles, 2 brick chimneys; separate 20x20 brick garage; photos south/north/garage
b=B(REF,wall=(0.6, 0.39, 0.29),roof=(0.42, 0.4, 0.38),trim=(0.88, 0.85, 0.8),accent=(0.25, 0.3, 0.28))
EAVE=3.7; TOTAL=5.8; FRONT=0
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.gable_roof(EAVE,TOTAL,hip=False)
panels(b,0,2,1.0,2.9,w=1.3,arch=False,door_at=1)  # edge 0 L=5.8m floor0
panels(b,1,4,1.0,2.9,w=1.3,arch=False,door_at=None)  # edge 1 L=14.7m floor0
panels(b,2,4,1.0,2.9,w=1.3,arch=False,door_at=None)  # edge 2 L=15.4m floor0
panels(b,3,3,1.0,2.9,w=1.3,arch=False,door_at=None)  # edge 3 L=10.6m floor0
panels(b,4,3,1.0,2.9,w=1.3,arch=False,door_at=None)  # edge 4 L=12.6m floor0
panels(b,5,2,1.0,2.9,w=1.3,arch=False,door_at=None)  # edge 5 L=10.0m floor0
panels(b,6,7,1.0,2.9,w=1.3,arch=False,door_at=None)  # edge 6 L=28.1m floor0
a,c=b.edges()[1]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
b.box('trim',-4.5,-10.0,3.2,6.4,9.5,0.35,yaw=0)
b.box('trim',-4.5,-10.0,6.4,7.3,5.5,0.35,yaw=0)
band(b,0,1.0,'stone',0.08)
b.chimney(9,0,6.4); b.chimney(9,-6,6.4)
prism(b,10.5,3,0.16,4.5,8.2,mat='accent',n=8)
# Independent review fix: gable prism overshot the merged shop+garage footprint; rebuilt footprint-following. Stepped false front retained. Still held.
finish(b,EAVE,TOTAL,['Nomination: 1st vernacular industrial shop 30x50ft concrete lower/brick upper, stepped wood false front south with signage, large swinging doors, gable comp shingles, 2 brick chimneys; separate 20x20 brick garage; photos south/north/garage', 'Queue footprint 449m2 height 4.449613094329834 floors None score 100.0 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint 449m2 merges 30x50ft shop (139m2)+20x20 garage (37m2) with adjacent mass/yard; modelled on footprint, needs rematch',mismatch='footprint-merged-shop-garage-adjacent',az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
