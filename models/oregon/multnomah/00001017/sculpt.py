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
 {'gersId':'9f8a39a9-5c74-469e-885b-01e0e5a47ea6','version':1,
  'outline':[[-122.6812898,45.524332],[-122.6820579,45.5243181],[-122.6820472,45.5240257],[-122.6812791,45.5240395],[-122.6812898,45.524332]]},
]
footprints.use(FOOTPRINTS, name='First Regiment Armory Annex')
from _t10_helpers import *
from _oregon_finish import finish
REF='00001017'; AZ=90
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# 2st Castellated 1891 random ashlar stone+brick,pentagonal corner tower,central recessed arched entrance flanked turrets crenellated parapets loopholes,E+W entrances,photo E elevation stone base brick upper narrow arched slots
b=B(REF,wall=(0.72, 0.64, 0.54),roof=(0.4, 0.36, 0.32),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=11; TOTAL=12.4; FRONT=front_edge(b,AZ)
# Independent review: FRONT = longest edge facing principal azimuth (segmented facade fix)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,2,EAVE,spacing=5,w=1.05,arch=True,storefront=False,win_h=2.2)
tower_corner(b,FRONT,1,4.6,14.2,0.8)
tower_corner(b,FRONT,-1,3.8,13.6,0.8)
crenellate(b,FRONT,11.8,20)
band(b,0,4.2,'stone',0.14)
# Independent review (separate agent, did not sculpt): taller castellated turrets and deeper stone base band per E elevation photo
finish(b,EAVE,TOTAL,['2st Castellated 1891 random ashlar stone+brick,pentagonal corner tower,central recessed arched entrance flanked turrets crenellated parapets loopholes,E+W entrances,photo E elevation stone base brick upper narrow arched slots','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=60,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
