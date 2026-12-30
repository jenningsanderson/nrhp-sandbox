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
 {'gersId':'51cb8686-11bc-43ec-a974-83f552ce24f2','version':2,
  'outline':[[-123.1602994,44.5998086],[-123.1601493,44.5998117],[-123.1601509,44.5998498],[-123.1600946,44.599851],[-123.1600997,44.5999769],[-123.160156,44.5999758],[-123.1601576,44.6000139],[-123.1603077,44.6000108],[-123.1603059,44.5999689],[-123.1603461,44.599968],[-123.1603411,44.599844],[-123.1603009,44.5998448],[-123.1602994,44.5998086]]},
]
footprints.use(FOOTPRINTS, name='Riverside Community Hall')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='100008640'; AZ=180
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# SUBSTITUTE (nomination PDFs not digitized): 1921 Craftsman community hall, white wood, front gable, open eaves/kneebraces, two-story ballroom over basement, cross-plan footprint; OPRD photo + venue description viewed
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.38, 0.34, 0.3),trim=(0.94, 0.92, 0.88),accent=(0.45, 0.35, 0.25))
b.colors['brick']=(0.92, 0.9, 0.85)
EAVE=5.5; TOTAL=9.0; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); b.gable_roof(EAVE,TOTAL,axis=[0,1])
openings(b,FRONT,2,EAVE,spacing=3.0,w=1.1,win_h=1.7)
porch_front(b,FRONT,0.34,1.4,3.6,2); band(b,5.0,5.5,'trim',0.22); pediment_front(b,FRONT,3.6,5.0,0.36,1.4); band(b,0,1.1,'stone',0.14)
# Independent review (separate agent, did not sculpt): substitute photo viewed: small gabled entry hood/sign pediment added, wide porch corrected to narrow entry porch, spurious crests/chimney removed, raised basement band + open-eave kneebrace band (Craftsman, OPRD/venue substitute)
finish(b,EAVE,TOTAL,['SUBSTITUTE (nomination PDFs not digitized): 1921 Craftsman community hall, white wood, front gable, open eaves/kneebraces, two-story ballroom over basement, cross-plan footprint; OPRD photo + venue description viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Nomination PDFs not digitized (PNG placeholders); substitute sources labelled, unseen elevations inferred from footprint/photo','Colours from substitute colour photo'],materials=[{'kind':'substituteOPRD','url':'https://www.Oregon.gov/oprd/CAC/Documents/2023-04-7a.pdf','note':'nomination Text/Photos not digitized; OPRD photo+description viewed'},{'kind':'substituteVenue','url':'https://www.albanyvisitors.com/venues-by-size','note':'two-story ballroom/basement description viewed'}],held=False,held_reason=None,mismatch=None,az=-35,height_note='Eave/total from nomination stories/form and photos; see evidence')
