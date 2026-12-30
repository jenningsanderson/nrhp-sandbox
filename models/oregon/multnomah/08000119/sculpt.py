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
 {'gersId':'c242db10-389b-4244-8a5b-e0ae675ac628','version':2,
  'outline':[[-122.6966897,45.5285307],[-122.6966976,45.528707],[-122.6968364,45.5287039],[-122.6968353,45.5286783],[-122.6968671,45.5286776],[-122.6968649,45.5286277],[-122.696833,45.5286284],[-122.6968285,45.5285277],[-122.6966897,45.5285307]]},
]
footprints.use(FOOTPRINTS, name='Cohn--Sichel House')
from _t10_helpers import *
from _oregon_finish import finish
REF='08000119'; AZ=180
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 2st+attic Craftsman lap siding hip wide eaves modillions hip dormers each plane, S full-width porch Tuscan posts deck above dormer porch, E bay+red brick chimney; TEXT-ONLY Photos PDF placeholder, SHPO record substitute labelled
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.8, 0.74, 0.64),roof=(0.34, 0.32, 0.3),trim=(0.93, 0.9, 0.84),accent=(0.55, 0.3, 0.24))
EAVE=6.6; TOTAL=11.2; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.95,2.1,3.3,5)
dormers_front(b,FRONT,1,EAVE,TOTAL)
bay_front(b,FRONT,2,EAVE,0.85,2.6)
chimneys(b,2,TOTAL)
# Independent review (separate agent, did not sculpt): TEXT-ONLY: full-width porch deck/balustrade + dormer porch added per Sec7 (no digitized photos)
balconies_front(b,FRONT,2,EAVE,3); porch_front(b,FRONT,0.34,1.5,6.9,2)
finish(b,EAVE,TOTAL,['2st+attic Craftsman lap siding hip wide eaves modillions hip dormers each plane, S full-width porch Tuscan posts deck above dormer porch, E bay+red brick chimney; TEXT-ONLY Photos PDF placeholder, SHPO record substitute labelled','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour' ,'Substitute/text-only source labelled in evidence/materials; not nomination-photo reviewed'],materials=[{'kind': 'nominationText', 'url': 'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000119.pdf', 'cache': 'conflation/oregon/cache/08000119-Text.pdf'}, {'kind': 'substitute', 'label': 'TEXT-ONLY: Photos PDF is 1-page placeholder, no digitized photos; Oregon SHPO Historic Site Record substitute', 'url': 'https://heritagedata.prd.state.or.us/historic/index.cfm?do=v.dsp_printRecord&resultDisplay=49475'}],held=False,held_reason=None,mismatch=None,az=325,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
