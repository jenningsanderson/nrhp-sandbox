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
 {'gersId':'1a7e2d61-6810-4b6c-a4ff-a34c9ffa1d54','version':2,
  'outline':[[-123.0778788,44.0436731],[-123.077963,44.0436731],[-123.077963,44.0437413],[-123.0781145,44.0437414],[-123.0781132,44.0435703],[-123.0781152,44.0434508],[-123.0783877,44.0434514],[-123.0783889,44.0431861],[-123.0783899,44.0429756],[-123.078104,44.0429749],[-123.0781056,44.0426247],[-123.0773317,44.0426229],[-123.0773299,44.0430149],[-123.0772828,44.0430148],[-123.0771684,44.0430145],[-123.0771671,44.0432842],[-123.0771237,44.0432841],[-123.0771235,44.0433212],[-123.0771234,44.0433394],[-123.0771661,44.0433395],[-123.0771657,44.0434285],[-123.0773605,44.043429],[-123.0773603,44.0434696],[-123.0771572,44.0434691],[-123.077156,44.0437323],[-123.0773036,44.0437326],[-123.0773039,44.0436688],[-123.0773939,44.043669],[-123.0774265,44.0436693],[-123.0778299,44.0436727],[-123.0778788,44.0436731]]},
]
footprints.use(FOOTPRINTS, name='University of Oregon Library and Memorial Quadrangle')
from _t10_helpers import *
from _oregon_finish import finish
REF='90000370'; AZ=0
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# Art Deco/eclectic brick library,cast-stone cresting/cornice/frieze,N facade balconies+inscription panels,Memorial Quadrangle,photo N front
b=B(REF,wall=(0.55, 0.3, 0.22),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=15.5; TOTAL=16.4; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,3,EAVE,spacing=4.2,w=1.5,arch=False,storefront=False,win_h=2.6)
balconies_front(b,FRONT,3,EAVE,5)
crests(b,FRONT,EAVE,11)
band(b,13.8,14.4,'trim',0.12)
# Independent review (separate agent, did not sculpt): held confirmed (library+quadrangle merged, 1st wings vs 3st main); inscription/cresting band and balconies strengthened per N photo/Sec7
crests(b,FRONT,EAVE,15)
band(b,12.9,13.7,'trim',0.16)
balconies_front(b,FRONT,3,EAVE,7)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['Art Deco/eclectic brick library,cast-stone cresting/cornice/frieze,N facade balconies+inscription panels,Memorial Quadrangle,photo N front','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=True,held_reason='HELD footprint 101x124m/9477m2 merges library with Memorial Quadrangle/wings; single volume misrepresents quadrangle plan',mismatch='HELD footprint 101x124m/9477m2 merges library with Memorial Quadrangle/wings; single volume misrepresents quadrangle plan',az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
