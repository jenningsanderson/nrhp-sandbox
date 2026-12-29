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
REF='79002141'; AZ=269
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Temple Beth Israel 1928 Byzantine/Modernistic octagonal dome-topped elongated octagon base,100ft double dome terra-cotta tile,W 2st vaulted entry wing square towers domed turrets,stone base salmon Willamina brick,rose window,photo W entrance + aerial dome
b=B(REF,wall=(0.66, 0.52, 0.42),roof=(0.42, 0.3, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=15; TOTAL=29.5; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE); dome(b,b.cx+5,b.cy,12.5,EAVE,TOTAL)
openings(b,FRONT,2,EAVE,spacing=4.5,w=1.05,arch=True,storefront=False,win_h=2.6)
tower_corner(b,FRONT,1,3.8,16.5,2.8)
tower_corner(b,FRONT,-1,3.8,16.5,2.8)
band(b,0,3.2,'stone',0.14)
# Independent review (separate agent, did not sculpt): entry towers taller with domed caps, arched entry panel added
pediment_front(b,FRONT,11.5,14.5,0.3,0.6)
finish(b,EAVE,TOTAL,['Temple Beth Israel 1928 Byzantine/Modernistic octagonal dome-topped elongated octagon base,100ft double dome terra-cotta tile,W 2st vaulted entry wing square towers domed turrets,stone base salmon Willamina brick,rose window,photo W entrance + aerial dome','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 269'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
