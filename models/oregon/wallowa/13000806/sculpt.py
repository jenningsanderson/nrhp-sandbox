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
 {'gersId':'a7437a8f-18ee-4d9e-a2c6-d51b0d5062b5','version':2,
  'outline':[[-117.2759864,45.425802],[-117.2759888,45.4258691],[-117.2761053,45.425867],[-117.2761028,45.4257982],[-117.2761193,45.4257979],[-117.2761172,45.4257389],[-117.276096,45.4257393],[-117.276094,45.4256868],[-117.2759818,45.4256888],[-117.2759839,45.4257445],[-117.275942,45.4257453],[-117.2759441,45.4258027],[-117.2759864,45.425802]]},
]
footprints.use(FOOTPRINTS, name='Enterprise Public Library')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='13000806'; AZ=270
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1914 Classical Revival Carnegie library, cross plan, red brick, raised basement, central projecting W bay with pediment/nameplate, grouped 1/1 sash, hip roof (site plan/photos embedded in Text); Photos PDF not digitized
b=B(REF,wall=(0.58, 0.3, 0.24),roof=(0.4, 0.36, 0.32),trim=(0.88, 0.84, 0.76),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.58, 0.3, 0.24)
EAVE=6.5; TOTAL=8.8; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); band(b,0,1.4,'stone',0.12); b.gable_roof(EAVE,TOTAL,hip=True)
openings(b,FRONT,2,EAVE,spacing=2.8,w=1.1,win_h=1.5)
pediment_front(b,FRONT,EAVE,8.4,0.6,0.7); porch_front(b,FRONT,0.32,1.5,3.4,2)
# Independent review (separate agent, did not sculpt): hip lowered (TOTAL 9.5->8.8), projecting central W bay + wider pediment/nameplate added
bay_front(b,FRONT,2,EAVE,0.5,4.2)
finish(b,EAVE,TOTAL,['1914 Classical Revival Carnegie library, cross plan, red brick, raised basement, central projecting W bay with pediment/nameplate, grouped 1/1 sash, hip roof (site plan/photos embedded in Text); Photos PDF not digitized','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Separate Photos PDF not digitized; embedded Text photos viewed','Unseen elevations inferred plain from footprint; secondary bay rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=[{'kind':'nominationText','url':record(REF)['nominationTextUrl'],'cache':f'conflation/oregon/cache/{REF}-Text.pdf','note':'photos embedded in Text PDF viewed; separate Photos PDF not digitized'},{'kind':'nrhpAsset','url':record(REF)['nrhpUrl']}],held=False,held_reason=None,mismatch=None,az=-125,height_note='Eave/total from nomination stories/form and photos; see evidence')
