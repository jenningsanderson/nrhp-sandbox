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
 {'gersId':'9f9660c6-9ba8-4c76-9c79-8b212c6e886c','version':1,
  'outline':[[-122.6634074,45.412819],[-122.6634378,45.4127262],[-122.6633543,45.4127124],[-122.6633232,45.4128065],[-122.663349,45.4128107],[-122.6633441,45.4128251],[-122.6633861,45.412832],[-122.6633913,45.4128162],[-122.6634074,45.412819]]},
]
footprints.use(FOOTPRINTS, name="Iron Workers' Cottage")
from _t10_helpers import *
from _oregon_finish import finish
REF='09000531'; AZ=0
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 1st vernacular front-gable N drop-lap box construction, moderately pitched comp roof, central brick chimney, shed lean-to S rear, shed porch 9x6, 4/4 sash; photos embedded in Text PDF, Photos PDF not digitized
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.85, 0.82, 0.74),roof=(0.36, 0.34, 0.32),trim=(0.93, 0.9, 0.84),accent=(0.4, 0.36, 0.3))
EAVE=3.0; TOTAL=5.0; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',axis=[0,1])
openings(b,FRONT,1,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.55,1.2,2.4,2)
chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): front-gable roof lowered (TOTAL 5.9->5.0), small shed porch without tall posts per embedded photos/Sec7 20x34ft
finish(b,EAVE,TOTAL,['1st vernacular front-gable N drop-lap box construction, moderately pitched comp roof, central brick chimney, shed lean-to S rear, shed porch 9x6, 4/4 sash; photos embedded in Text PDF, Photos PDF not digitized','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour' ,'Substitute/text-only source labelled in evidence/materials; not nomination-photo reviewed'],materials=[{'kind': 'nominationTextWithEmbeddedPhotos', 'url': 'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000531.pdf', 'cache': 'conflation/oregon/cache/09000531-Text.pdf', 'note': 'Photos PDF not digitized/placeholder; nomination photos embedded in Text PDF and viewed there'}, {'kind': 'nrhpAsset', 'url': 'https://npgallery.nps.gov/AssetDetail/NRIS/09000531'}],held=False,held_reason=None,mismatch=None,az=145,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
