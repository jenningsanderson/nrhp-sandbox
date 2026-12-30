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
 {'gersId':'e8567578-a6bd-45b4-adf2-5546fab3c008','version':2,
  'outline':[[-123.0971964,44.0513242],[-123.0971948,44.0510309],[-123.0969964,44.0510315],[-123.0969981,44.0513247],[-123.0971964,44.0513242]]},
]
footprints.use(FOOTPRINTS, name='Woodmen of the World Hall')
from _t10_helpers import *
from _oregon_finish import finish
REF='96000618'; AZ=180
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Woodmen Hall 1932 Art Deco/Spanish stucco concrete,1st auditorium tall volume,S primary facade 8th Ave,central arched entry stepped/gabled parapet,small windows,photo S/E elevations white stucco
b=B(REF,wall=(0.9, 0.87, 0.8),roof=(0.46, 0.43, 0.4),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=6.8; TOTAL=7.8; FRONT=front_edge(b,AZ)
# Independent review: FRONT = longest edge facing principal azimuth (segmented facade fix)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,1,EAVE,spacing=4.2,w=1.05,arch=True,storefront=False,win_h=1.8)
pediment_front(b,FRONT,6.8,8.3,0.42,0.6)
band(b,6.2,6.85,'trim',0.15)
# Independent review (separate agent, did not sculpt): stepped/gabled parapet pediment enlarged, arched entry emphasized
crests(b,FRONT,7.6,3)
finish(b,EAVE,TOTAL,['Woodmen Hall 1932 Art Deco/Spanish stucco concrete,1st auditorium tall volume,S primary facade 8th Ave,central arched entry stepped/gabled parapet,small windows,photo S/E elevations white stucco','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=315,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
