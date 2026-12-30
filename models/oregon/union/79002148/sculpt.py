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
from footprint_builder import B,record
import footprints
FOOTPRINTS=[
 {'gersId':'045acfb0-5b15-4988-9705-92445c47f870','version':2,
  'outline':[[-117.958927,45.2435513],[-117.9589603,45.2431338],[-117.9581693,45.2431025],[-117.958136,45.24352],[-117.958927,45.2435513]]},
]
footprints.use(FOOTPRINTS, name='Hot Lake Resort')
from _t10_helpers import *
from _oregon_finish import finish
REF='79002148'; AZ=0
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# 3st U brick/concrete 216x148ft Free Classic hipped ribbed metal,bracket eaves,corner+central pavilions quoining,full-length 1st solarium paired columns small panes,2st portico 4 Tuscan cols,photo historic pre-1906 frame (not brick sanatorium)
b=B(REF,wall=(0.62, 0.42, 0.34),roof=(0.45, 0.47, 0.48),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=10.5; TOTAL=13.5; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,3,EAVE,spacing=4.2,w=1.05,arch=False,storefront=False,win_h=1.5)
columns_front(b,FRONT,4,7.0,2.2,0.22)
porch_front(b,FRONT,0.95,2.4,3.4,14)
band(b,10.2,10.7,'trim',0.12)
# Independent review (separate agent, did not sculpt): held confirmed: U courtyard filled by footprint; added solarium glass band + corner pavilions to held model
band(b,0.4,3.3,'glass',0.17)
tower_corner(b,FRONT,1,5.0,11.2,1.2)
tower_corner(b,FRONT,-1,5.0,11.2,1.2)
finish(b,EAVE,TOTAL,['3st U brick/concrete 216x148ft Free Classic hipped ribbed metal,bracket eaves,corner+central pavilions quoining,full-length 1st solarium paired columns small panes,2st portico 4 Tuscan cols,photo historic pre-1906 frame (not brick sanatorium)','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour', 'Footprint mismatch: footprint fills U court'],materials=None,held=True,held_reason='HELD footprint rectangle 2899m2 fills U courtyard and includes solarium/Georgian residence; single-volume model would misrepresent plan',mismatch='footprint fills U court',az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
