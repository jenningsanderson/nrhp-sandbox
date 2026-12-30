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
 {'gersId':'8eef3630-502b-40ed-aceb-5518e8b33cb5','version':1,
  'outline':[[-122.6978985,45.5146626],[-122.6978856,45.5146902],[-122.6979546,45.5147075],[-122.6979649,45.5146858],[-122.6980253,45.5147012],[-122.6980435,45.5146676],[-122.6980758,45.5146748],[-122.698103,45.5146224],[-122.6980791,45.514615],[-122.6980881,45.5145953],[-122.6981317,45.5146082],[-122.6981334,45.514614],[-122.6981895,45.5146266],[-122.6981936,45.5146236],[-122.6982271,45.5146612],[-122.6982982,45.5146275],[-122.6982633,45.514589],[-122.6982798,45.5145838],[-122.6982478,45.5145482],[-122.6982314,45.5145573],[-122.6981146,45.5145262],[-122.6981159,45.5145233],[-122.6980907,45.5145189],[-122.6980958,45.514507],[-122.6979833,45.5144798],[-122.6979561,45.5145322],[-122.697935,45.5145267],[-122.6979299,45.5145376],[-122.6979132,45.5145379],[-122.6979015,45.5145607],[-122.6979103,45.5145713],[-122.6979065,45.5145802],[-122.6979135,45.514582],[-122.6979084,45.5145938],[-122.697921,45.5145955],[-122.6978873,45.5146598],[-122.6978985,45.5146626]]},
]
footprints.use(FOOTPRINTS, name='Wheeler, Cora Bryant, House')
from _t10_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import arch_front,gablet
REF='90000295'; AZ=90
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 2st+attic Arts&Crafts asymmetrical intersecting gables steep hip cedar waveform thatch, rough stucco+cedar shingle gray white trim brick/river-stone half-timber, bays/dormers/porches, photos E/S; footprint incl garage salient
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.62, 0.6, 0.56),roof=(0.42, 0.38, 0.32),trim=(0.92, 0.9, 0.84),accent=(0.45, 0.38, 0.3))
EAVE=6.6; TOTAL=10.4; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
bay_front(b,FRONT,2,EAVE,0.7,3.6)
dormers_front(b,FRONT,2,EAVE,TOTAL)
porch_front(b,FRONT,0.36,1.9,3.1,3)
chimneys(b,2,TOTAL)
# Independent review (separate agent, did not sculpt): steep hip roof lowered (TOTAL 12.7->10.4), semi-hexagonal bay/dormers emphasized per Sec7/E photo
gablet(b,FRONT,0.35,3.4,4.8,9.6)
finish(b,EAVE,TOTAL,['2st+attic Arts&Crafts asymmetrical intersecting gables steep hip cedar waveform thatch, rough stucco+cedar shingle gray white trim brick/river-stone half-timber, bays/dormers/porches, photos E/S; footprint incl garage salient','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch='footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation',az=55,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
