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
 {'gersId':'57b8c46e-cd4b-4bf3-90e6-be484fdbd0ca','version':1,
  'outline':[[-122.607686,45.3578549],[-122.6075947,45.3578997],[-122.6077517,45.3580575],[-122.6078429,45.3580127],[-122.607686,45.3578549]]},
]
footprints.use(FOOTPRINTS, name='Petzold, Richard B., Building')
from _t10_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import arch_front,gablet
REF='92000084'; AZ=315
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 2st Renaissance brick/stucco rusty-red flat built-up roof, NW facade archivolt entries ends, central storefront, dressed-stone ornament corbeled belt, 3 brick chimneys, photos NW facade
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.6, 0.36, 0.3),roof=(0.34, 0.3, 0.28),trim=(0.88, 0.84, 0.76),accent=(0.42, 0.3, 0.24))
EAVE=8.4; TOTAL=9.0; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,2,EAVE,spacing=3.0,w=1.05,arch=True,storefront=True,win_h=1.5)
chimneys(b,2,TOTAL)
# Independent review (separate agent, did not sculpt): archivolt entries at both facade ends + corbelled belt course, awning removed per Sec7/NW photo
arch_front(b,FRONT,0.14,2.6,0.1,4.6); arch_front(b,FRONT,0.86,2.6,0.1,4.6); band(b,6.9,7.25,'trim',0.16)
finish(b,EAVE,TOTAL,['2st Renaissance brick/stucco rusty-red flat built-up roof, NW facade archivolt entries ends, central storefront, dressed-stone ornament corbeled belt, 3 brick chimneys, photos NW facade','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 315'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=190,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
