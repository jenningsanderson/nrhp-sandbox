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
 {'gersId':'dca1a881-5e74-4c17-978b-0c3e35b99bae','version':2,
  'outline':[[-123.2596907,44.5698021],[-123.259669,44.5697964],[-123.2596846,44.5697659],[-123.2595874,44.5697406],[-123.2595869,44.5697416],[-123.2595655,44.5697361],[-123.2595257,44.5698137],[-123.2595549,44.5698212],[-123.2595415,44.5698474],[-123.2595371,44.5698462],[-123.259482,44.5699536],[-123.2597171,44.5700148],[-123.2597513,44.5699481],[-123.2596682,44.5699265],[-123.2596578,44.5699467],[-123.2595683,44.5699234],[-123.2595963,44.5698688],[-123.2596494,44.5698826],[-123.2596907,44.5698021]]},
]
footprints.use(FOOTPRINTS, name='Caton, Jesse H., House')
from _t10_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import arch_front,gablet
REF='79002037'; AZ=90
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# Greek Revival T-plan 2st entrance/gable E 4th St, 1st service wing, porch/living/dining/kitchen additions carriage house connected, green siding white trim shake roof entablature, photos blurry E/S; footprint incl additions
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.42, 0.52, 0.42),roof=(0.4, 0.36, 0.3),trim=(0.94, 0.92, 0.86),accent=(0.36, 0.42, 0.36))
EAVE=6.2; TOTAL=11.0; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',axis=[1,0])
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.72,2.5,3.3,5)
chimneys(b,1,TOTAL)
dormers_front(b,FRONT,1,EAVE,TOTAL)
# Independent review (separate agent, did not sculpt): T-plan gable steepened, entrance porch enlarged per Sec7/blurry E photo
gablet(b,FRONT,0.5,3.6,4.6,10.2)
finish(b,EAVE,TOTAL,['Greek Revival T-plan 2st entrance/gable E 4th St, 1st service wing, porch/living/dining/kitchen additions carriage house connected, green siding white trim shake roof entablature, photos blurry E/S; footprint incl additions','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch='footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation',az=55,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
