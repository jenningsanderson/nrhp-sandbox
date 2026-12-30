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
 {'gersId':'0ad26c18-1e99-4555-bca1-3a1824f72f36','version':1,
  'outline':[[-122.6348706,45.5496623],[-122.6350216,45.5497182],[-122.6350812,45.5496386],[-122.6347751,45.5495253],[-122.6347012,45.5496239],[-122.6347797,45.5496529],[-122.6348022,45.549623],[-122.6348788,45.5496513],[-122.6348706,45.5496623]]},
]
footprints.use(FOOTPRINTS, name='Keller, Edward H. and Bertha R., House')
from _t10_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import arch_front,gablet
REF='09000943'; AZ=45
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 2st English Cottage stucco 90ft wide steep hip low rolled thatch eaves eyebrow dormers casements, NE front arched porch stucco columns, stucco chimney, W front gable E garage wing; photos embedded in Text PDF
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.4, 0.36, 0.3),trim=(0.94, 0.92, 0.86),accent=(0.5, 0.44, 0.36))
EAVE=4.8; TOTAL=11.0; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.36,2.2,3.2,3)
b.box('wall',b.cx,b.cy,4,TOTAL+1.8,1.3,1.3)
bay_front(b,FRONT,2,EAVE,0.15,2.8)
# Independent review (separate agent, did not sculpt): steep low-sweeping hip raised (TOTAL 9.3->11.0), eyebrow dormers + arched NE porch + tall stucco chimney per embedded photos/Sec7
dormers_front(b,FRONT,3,EAVE,TOTAL); arch_front(b,FRONT,0.5,3.0,0.1,3.8)
finish(b,EAVE,TOTAL,['2st English Cottage stucco 90ft wide steep hip low rolled thatch eaves eyebrow dormers casements, NE front arched porch stucco columns, stucco chimney, W front gable E garage wing; photos embedded in Text PDF','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 45'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour' ,'Substitute/text-only source labelled in evidence/materials; not nomination-photo reviewed'],materials=[{'kind': 'nominationTextWithEmbeddedPhotos', 'url': 'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000943.pdf', 'cache': 'conflation/oregon/cache/09000943-Text.pdf', 'note': 'Photos PDF not digitized/placeholder; nomination photos embedded in Text PDF and viewed there'}, {'kind': 'nrhpAsset', 'url': 'https://npgallery.nps.gov/AssetDetail/NRIS/09000943'}],held=False,held_reason=None,mismatch='footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation',az=100,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
