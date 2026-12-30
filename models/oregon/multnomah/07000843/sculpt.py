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
 {'gersId':'b525900b-f47e-437a-b7ae-df632563bdd6','version':1,
  'outline':[[-122.7035611,45.5286011],[-122.703584,45.5286258],[-122.7036975,45.5285732],[-122.7035954,45.5284576],[-122.7034775,45.5284977],[-122.7035191,45.5285431],[-122.7034957,45.5285575],[-122.7035414,45.5286056],[-122.7035611,45.5286011]]},
]
footprints.use(FOOTPRINTS, name='Tarpley, Louis and Bessie, House')
from _t10_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import arch_front,gablet
REF='07000843'; AZ=90
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 2.5st Tudor Revival faces E symmetrical, shingle 1st cantilevered stucco half-timber upper, central 1.5st porch paneled posts, leaded double-hung, 2 brick chimneys, photos E front
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.84, 0.8, 0.72),roof=(0.36, 0.32, 0.28),trim=(0.5, 0.38, 0.3),accent=(0.42, 0.32, 0.24))
EAVE=6.8; TOTAL=12.3; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.42,2.4,4.8,4)
band(b,3.3,3.55,'trim',0.14)
dormers_front(b,FRONT,2,EAVE,TOTAL)
chimneys(b,2,TOTAL)
# Independent review (separate agent, did not sculpt): twin front half-timbered gables + central 1.5st porch added per Sec7/E photo
gablet(b,FRONT,0.28,4.6,5.4,11.8); gablet(b,FRONT,0.72,4.6,5.4,11.8)
finish(b,EAVE,TOTAL,['2.5st Tudor Revival faces E symmetrical, shingle 1st cantilevered stucco half-timber upper, central 1.5st porch paneled posts, leaded double-hung, 2 brick chimneys, photos E front','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=55,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
