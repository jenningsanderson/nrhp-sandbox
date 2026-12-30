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
 {'gersId':'8e1afe2c-5c88-4812-959d-47157e1ef044','version':2,
  'outline':[[-122.7936973,44.7965878],[-122.7937859,44.7965886],[-122.7937873,44.7965181],[-122.7938049,44.7965183],[-122.7938063,44.7964455],[-122.7934122,44.7964416],[-122.7934106,44.7965229],[-122.7935762,44.7965245],[-122.7935752,44.7965749],[-122.7936975,44.7965761],[-122.7936973,44.7965878]]},
]
footprints.use(FOOTPRINTS, name='Hobson--Gehlen General Merchandise Store')
from _t10_helpers import *
from _oregon_finish import finish
REF='13000311'; AZ=90
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 2st store 27x69ft front-gable E corrugated metal pent roof storefront brick chimney E peak, 1st rear W hip volume +S 1st garage shed false-front in footprint; photos embedded in Text PDF
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.8, 0.74, 0.64),roof=(0.5, 0.42, 0.36),trim=(0.9, 0.87, 0.8),accent=(0.45, 0.38, 0.3))
EAVE=6.8; TOTAL=10.9; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',axis=[1,0])
openings(b,FRONT,2,EAVE,spacing=4.2,w=1.05,arch=False,storefront=True,win_h=1.5)
awning_front(b,FRONT,3.7,0.98,2.0)
chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): pent roof over 3-bay storefront widened, side fenestration sparse, front-peak chimney per embedded photos/Sec7
band(b,5.9,6.25,'trim',0.15)
finish(b,EAVE,TOTAL,['2st store 27x69ft front-gable E corrugated metal pent roof storefront brick chimney E peak, 1st rear W hip volume +S 1st garage shed false-front in footprint; photos embedded in Text PDF','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour' ,'Substitute/text-only source labelled in evidence/materials; not nomination-photo reviewed'],materials=[{'kind': 'nominationTextWithEmbeddedPhotos', 'url': 'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000311.pdf', 'cache': 'conflation/oregon/cache/13000311-Text.pdf', 'note': 'Photos PDF not digitized/placeholder; nomination photos embedded in Text PDF and viewed there'}, {'kind': 'nrhpAsset', 'url': 'https://npgallery.nps.gov/AssetDetail/NRIS/13000311'}],held=False,held_reason=None,mismatch='footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation',az=55,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
