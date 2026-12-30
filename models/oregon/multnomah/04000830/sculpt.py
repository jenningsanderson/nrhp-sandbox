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
 {'gersId':'dbad5713-7644-4805-b462-c51a6ac9231a','version':1,
  'outline':[[-122.6968444,45.5104767],[-122.6968684,45.5104831],[-122.6968644,45.510489],[-122.6969319,45.5105063],[-122.6969668,45.5104371],[-122.6969036,45.5104217],[-122.696897,45.5104326],[-122.6968717,45.5104262],[-122.6969066,45.510356],[-122.6968645,45.5103461],[-122.6968735,45.5103273],[-122.6968003,45.5103081],[-122.69679,45.5103289],[-122.696752,45.5103189],[-122.6967364,45.5103485],[-122.6966886,45.5103367],[-122.6966601,45.5103901],[-122.6967051,45.510402],[-122.6966883,45.5104356],[-122.6967502,45.5104511],[-122.6967476,45.510456],[-122.6968418,45.5104797],[-122.6968444,45.5104767]]},
]
footprints.use(FOOTPRINTS, name='Kline, Moses, and Ida, House')
from _t10_helpers import *
from _oregon_finish import finish
REF='04000830'; AZ=90
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 2.5st Craftsman hip raised basement faces E 41x38.5ft weatherboard, partial entrance porch+side porch, hip dormer, interior+exterior brick chimneys, photos E/SE; footprint 280m2 incl terrace/wings
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.78, 0.7, 0.6),roof=(0.34, 0.32, 0.3),trim=(0.92, 0.89, 0.82),accent=(0.42, 0.34, 0.28))
EAVE=7.0; TOTAL=11.6; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.72,2.6,3.6,6)
dormers_front(b,FRONT,1,EAVE,TOTAL)
chimneys(b,2,TOTAL)
band(b,0,0.9,'stone',0.12)
# Independent review (separate agent, did not sculpt): partial-width entrance porch + full-width terrace/balustrade enlarged per Sec7/E photo (footprint incl terrace)
balconies_front(b,FRONT,2,3.6,3)
finish(b,EAVE,TOTAL,['2.5st Craftsman hip raised basement faces E 41x38.5ft weatherboard, partial entrance porch+side porch, hip dormer, interior+exterior brick chimneys, photos E/SE; footprint 280m2 incl terrace/wings','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch='footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation',az=55,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
