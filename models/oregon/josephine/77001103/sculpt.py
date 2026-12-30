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
 {'gersId':'5a14a8ad-3b98-4dad-9328-840a035064e8','version':2,
  'outline':[[-123.3242318,42.4429715],[-123.3241958,42.4430359],[-123.3243912,42.4430993],[-123.3244423,42.4430124],[-123.3244653,42.443019],[-123.3245369,42.4430417],[-123.3245753,42.4429783],[-123.3245863,42.4429608],[-123.32447,42.4429255],[-123.3244906,42.4428892],[-123.324385,42.4428572],[-123.3243767,42.4428694],[-123.3243595,42.4428948],[-123.3242865,42.4428733],[-123.3242318,42.4429715]]},
]
footprints.use(FOOTPRINTS, name='Newman United Methodist Church')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='77001103'; AZ=180
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1889 High Victorian Gothic Newman Methodist, modified cruciform wood church, shingled gables, square bell tower octagonal spire cross, hooded lancets, rose windows gable ends, later parlor/Epworth Hall in footprint, 1952 bldg excluded; photo viewed
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.4, 0.38, 0.36),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.92, 0.9, 0.85)
EAVE=7; TOTAL=25.2; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); b.gable_roof(EAVE,11.5)
openings(b,FRONT,1,EAVE,spacing=3.4,w=1.1,arch=True,win_h=2.6)
a,c=b.edges()[FRONT]; mx,my=(a[0]+c[0])/2,(a[1]+c[1])/2; n,L=b.outward(a,c)
tx,ty=mx-n[0]*1.5,my-n[1]*1.5
b.box('wall',tx,ty,0,14,5.0,5.0); cone(b,tx,ty,3.4,14,24,'roof',n=8)
b.box('accent',tx,ty,23.6,25.2,0.18,0.18); b.box('glass',mx+n[0]*0.3,my+n[1]*0.3,7.4,9.6,2.0,0.25)
# Independent review (separate agent, did not sculpt): bell tower/spire widened, rose window enlarged, TOTAL to cross 25.2 per photo
finish(b,EAVE,TOTAL,['1889 High Victorian Gothic Newman Methodist, modified cruciform wood church, shingled gables, square bell tower octagonal spire cross, hooded lancets, rose windows gable ends, later parlor/Epworth Hall in footprint, 1952 bldg excluded; photo viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=-35,height_note='Eave/total from nomination stories/form and photos; see evidence')
