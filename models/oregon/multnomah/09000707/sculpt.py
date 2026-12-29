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
from _oregon_builder import B,record
from _t10_helpers import *
from _oregon_finish import finish
REF='09000707'; AZ=322
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Memorial Coliseum 1960 International Style flat-roof square glass box 360ft/side 80-100ft high,glass 50ft 6 panels vertical +96 horizontal anodized aluminum,white acrylic plywood fascia 22ft above,concrete base,oval seating bowl visible,embedded photos glass curtain + fascia
b=B(REF,wall=(0.62, 0.72, 0.76),roof=(0.88, 0.88, 0.86),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=24.5; TOTAL=25.0; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,1,EAVE,spacing=3.6,w=1.05,arch=False,storefront=False,win_h=15.5)
band(b,17.8,24.5,'trim',0.18)
band(b,0,1.2,'stone',0.15)
# Independent review (separate agent, did not sculpt): glass wall raised to 50ft/15.2m with 22ft/6.7m fascia above (EAVE 22->24.5 total), concrete base band
finish(b,EAVE,TOTAL,['Memorial Coliseum 1960 International Style flat-roof square glass box 360ft/side 80-100ft high,glass 50ft 6 panels vertical +96 horizontal anodized aluminum,white acrylic plywood fascia 22ft above,concrete base,oval seating bowl visible,embedded photos glass curtain + fascia','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 322'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
