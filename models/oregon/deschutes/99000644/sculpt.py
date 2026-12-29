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
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='99000644'; AZ=90
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# c1906 American Foursquare 2st, E enclosed shed porch, hip roof wide eaves, drop siding, 1/1 sash, rear kitchen ell; photos viewed. HELD footprint
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.4, 0.37, 0.34),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.92, 0.9, 0.85)
EAVE=6.5; TOTAL=9.5; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); b.gable_roof(EAVE,TOTAL,hip=True)
openings(b,FRONT,2,EAVE,spacing=2.9,w=1.1,win_h=1.5)
porch_front(b,FRONT,0.8,1.8,3.2,4); chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): held confirmed (415m2 merged footprint vs Foursquare+ell); enclosed E porch glass + frieze band strengthened on held model
bay_front(b,FRONT,1,3.4,0.5,7.0)
band(b,5.9,6.5,'trim',0.16)
finish(b,EAVE,TOTAL,['c1906 American Foursquare 2st, E enclosed shed porch, hip roof wide eaves, drop siding, 1/1 sash, rear kitchen ell; photos viewed. HELD footprint','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=True,held_reason='Footprint 415 m2 stepped polygon is far larger than the Foursquare house+porch+ell in nomination/photos; appears merged with outbuilding(s)/yard mass, so model would misstate house size',mismatch='Footprint 415 m2 stepped polygon is far larger than the Foursquare house+porch+ell in nomination/photos; appears merged with outbuilding(s)/yard mass, so model would misstate house size',az=55,height_note='Eave/total from nomination stories/form and photos; see evidence')
