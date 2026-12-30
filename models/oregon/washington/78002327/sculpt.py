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
 {'gersId':'5c31d441-41a8-4fa3-9f22-deb54a75beae','version':1,
  'outline':[[-122.8915702,45.4607517],[-122.8914106,45.4607607],[-122.8914175,45.4608258],[-122.8914254,45.4608908],[-122.8912149,45.4609028],[-122.8912325,45.4610568],[-122.8916028,45.4610358],[-122.8915702,45.4607517]]},
]
footprints.use(FOOTPRINTS, name='Jenkins, Belle Ainsworth, Estate')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='78002327'; AZ=0
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1912 L-plan 1.5st main house (estate), dark-brown wide lap siding, pitched roofs/shed dormers, 12ft covered porch across N facade on peeled-log columns, casements; photos viewed
b=B(REF,wall=(0.36, 0.27, 0.2),roof=(0.3, 0.26, 0.22),trim=(0.55, 0.45, 0.35),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.36, 0.27, 0.2)
EAVE=4.2; TOTAL=6.8; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); b.gable_roof(EAVE,TOTAL)
openings(b,FRONT,1,EAVE,spacing=3.6,w=1.3,win_h=2.0)
porch_front(b,FRONT,0.92,3.6,3.1,6); dormers_front(b,FRONT,5,EAVE,TOTAL); chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): roof lowered (TOTAL 7.5->6.8), taller casements, five shed dormers per photo/Sec7
finish(b,EAVE,TOTAL,['1912 L-plan 1.5st main house (estate), dark-brown wide lap siding, pitched roofs/shed dormers, 12ft covered porch across N facade on peeled-log columns, casements; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=145,height_note='Eave/total from nomination stories/form and photos; see evidence')
