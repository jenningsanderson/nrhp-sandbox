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
 {'gersId':'8a79b5d4-c954-45db-b8ac-bb4a0707ad28','version':2,
  'outline':[[-123.0758628,44.0452543],[-123.0759179,44.0452544],[-123.075918,44.0452351],[-123.0759992,44.0452352],[-123.0759996,44.0451245],[-123.0759997,44.045109],[-123.0759998,44.0450922],[-123.0760004,44.0450171],[-123.075961,44.0450169],[-123.0758238,44.0450167],[-123.0755912,44.0450163],[-123.0755909,44.0451028],[-123.0755909,44.0451115],[-123.0755901,44.0452344],[-123.0756707,44.0452347],[-123.0756706,44.0452534],[-123.075723,44.0452536],[-123.0757512,44.0452537],[-123.0758447,44.0452542],[-123.0758628,44.0452543]]},
]
footprints.use(FOOTPRINTS, name='Johnson Hall')
from _t10_helpers import *
from _oregon_finish import finish
REF='85001351'; AZ=0
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Johnson Hall 1915 American Renaissance RC brick veneer terra cotta,2st+basement,N 2st portico concrete/terra-cotta columns,four-directional pitch roof central skylight,flat marquee S entry,photo NW portico 6 cols awnings
b=B(REF,wall=(0.62, 0.44, 0.36),roof=(0.42, 0.4, 0.38),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=9.2; TOTAL=10.6; FRONT=front_edge(b,AZ)
# Independent review: FRONT = longest edge facing principal azimuth (segmented facade fix)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,2,EAVE,spacing=3.6,w=1.05,arch=False,storefront=False,win_h=2.0)
columns_front(b,FRONT,6,8.6,3.0,1.55)
band(b,8.7,9.3,'trim',0.16)
pediment_front(b,FRONT,9.3,10.4,1.5,2.8)
# Independent review (separate agent, did not sculpt): portico columns widened (width_frac .95->.62 of shorter front, deeper) to match 6-col N portico
finish(b,EAVE,TOTAL,['Johnson Hall 1915 American Renaissance RC brick veneer terra cotta,2st+basement,N 2st portico concrete/terra-cotta columns,four-directional pitch roof central skylight,flat marquee S entry,photo NW portico 6 cols awnings','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=155,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
