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
 {'gersId':'e5ce45bb-c40f-4ef2-90a4-f60be9ea0b71','version':1,
  'outline':[[-122.6760032,45.5315699],[-122.6766212,45.5312069],[-122.6761896,45.530844],[-122.6755191,45.5312206],[-122.6760032,45.5315699]]},
]
footprints.use(FOOTPRINTS, name='Albers Brothers Milling Company')
from _t10_helpers import *
from _oregon_finish import finish
REF='84000480'; AZ=315
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# 6st brick/RC utilitarian mill 1909-11 flat roofs,W facade 8 bays+large end bay,3st office wing left,loading dock sliding doors shed roof,3/3 sash+side lights,corbelled frieze,photo NW + E river elevation water tower frame
b=B(REF,wall=(0.58, 0.4, 0.33),roof=(0.32, 0.3, 0.28),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=19; TOTAL=20; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,6,EAVE,spacing=4.5,w=1.05,arch=False,storefront=True,win_h=1.5)
awning_front(b,FRONT,3.6,0.9,2.0)
band(b,17.8,18.6,'trim',0.12)
b.box('accent',b.cx,b.cy,20,23,4,4)
# Independent review (separate agent, did not sculpt): held confirmed: merged mill/office/additions; added water-tower tank from E photo
b.box('accent',b.cx+10,b.cy+8,20,24,3.2,3.2)
finish(b,EAVE,TOTAL,['6st brick/RC utilitarian mill 1909-11 flat roofs,W facade 8 bays+large end bay,3st office wing left,loading dock sliding doors shed roof,3/3 sash+side lights,corbelled frieze,photo NW + E river elevation water tower frame','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 315'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour', 'Footprint mismatch: merged mill complex'],materials=None,held=True,held_reason='HELD footprint 3459m2/86x80m merges main mill,office wing,east concrete/wood additions over river; uniform 6st extrusion misstates stepped massing',mismatch='merged mill complex',az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
