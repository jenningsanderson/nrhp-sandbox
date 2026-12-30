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
 {'gersId':'3b01448f-8803-4bb1-b4d8-c0e5f3eac74e','version':2,
  'outline':[[-123.3261139,42.4409901],[-123.3260452,42.4411232],[-123.3263941,42.4412214],[-123.3264628,42.4410883],[-123.3261139,42.4409901]]},
]
footprints.use(FOOTPRINTS, name='Redwoods Hotel')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='79002079'; AZ=90
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1925-26 6st Redwoods Hotel facing E, white stucco eclectic facade, stone ground arcade/storefronts, paired arched windows upper floors, shaped parapet crests, rear 1st ell in footprint (upper floors smaller, gap); photos viewed
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.5, 0.48, 0.45),trim=(0.88, 0.85, 0.78),accent=(0.55, 0.45, 0.35))
b.colors['brick']=(0.92, 0.9, 0.85)
EAVE=20; TOTAL=23; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); flat_roof2(b,EAVE); band(b,0,3.8,'stone',0.12); band(b,19.0,20.0,'trim',0.14)
openings(b,FRONT,6,EAVE,spacing=3.0,w=1.3,arch=True,storefront=True,win_h=1.5)
crests(b,FRONT,EAVE,7)
# Independent review (separate agent, did not sculpt): DEMOTED publishable->held: footprint rectangle 483m2 is ground floor incl rear 1st ell/old Josephine remnant, upper floors 2500sqft (half), uniform 6st extrusion doubles upper mass; shaped parapet crests + paired arches strengthened on held model
band(b,3.8,4.4,'trim',0.16)
finish(b,EAVE,TOTAL,['1925-26 6st Redwoods Hotel facing E, white stucco eclectic facade, stone ground arcade/storefronts, paired arched windows upper floors, shaped parapet crests, rear 1st ell in footprint (upper floors smaller, gap); photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=True,held_reason='HELD independent review: footprint rectangle 483m2/34x26m is ground floor incl rear 1st ell and old Josephine remnant; Sec7 upper five stories 2500sqft each (half ground 5000), uniform 6st rooted extrusion doubles upper mass - rematch/stepped massing needed',mismatch='HELD independent review: footprint rectangle 483m2 includes rear 1st ell; upper floors half footprint area',az=55,height_note='Eave/total from nomination stories/form and photos; see evidence')
