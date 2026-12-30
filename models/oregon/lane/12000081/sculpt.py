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
 {'gersId':'aa30599c-55b8-4627-9000-b18ccc676e46','version':2,
  'outline':[[-123.0614819,43.7965706],[-123.0614822,43.7964736],[-123.0612085,43.7964732],[-123.061178,43.796451],[-123.0611476,43.7964724],[-123.0611171,43.7964939],[-123.0611394,43.7965104],[-123.0611433,43.7965131],[-123.0611425,43.796672],[-123.0611424,43.7967016],[-123.061142,43.7968279],[-123.061142,43.7968397],[-123.061144,43.7968397],[-123.0612891,43.7968399],[-123.0612889,43.7968915],[-123.061358,43.7968916],[-123.0614247,43.7968917],[-123.0614248,43.7968409],[-123.0614812,43.7968409],[-123.0614819,43.7965706]]},
]
footprints.use(FOOTPRINTS, name='Cottage Grove Armory')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='12000081'; AZ=135
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1931 Art Deco cast-concrete armory: gabled gymnasium with lower flat-roof L wrapping S/E, square SE entrance tower at 45deg, N stage tower, tall paired 6/6 windows, chevron terracotta frieze; photos embedded in Text viewed
b=B(REF,wall=(0.86, 0.83, 0.76),roof=(0.55, 0.52, 0.48),trim=(0.94, 0.92, 0.88),accent=(0.55, 0.42, 0.3))
b.colors['brick']=(0.86, 0.83, 0.76)
EAVE=8; TOTAL=13.5; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); flat_roof2(b,EAVE); band(b,7.2,8.0,'trim',0.14)
gable_prism(b,b.cx-2,b.cy+3,17,34,EAVE,13.5,axis='y',over=0.3)
openings(b,FRONT,2,EAVE,spacing=3.0,w=1.3,win_h=2.2)
tower_corner(b,FRONT,1,6.0,13,1.2)
b.box('wall',b.cx-2,b.cy+20,EAVE,12,7,5)
# Independent review (separate agent, did not sculpt): SE entrance tower raised, arched entrance + chevron frieze band added
from _oregon_review_helpers import arch_front
arch_front(b,FRONT,0.5,3.6,0.2,6.0)
band(b,6.4,7.2,'accent',0.16)
finish(b,EAVE,TOTAL,['1931 Art Deco cast-concrete armory: gabled gymnasium with lower flat-roof L wrapping S/E, square SE entrance tower at 45deg, N stage tower, tall paired 6/6 windows, chevron terracotta frieze; photos embedded in Text viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 135'],['Separate Photos PDF not digitized; embedded Text photos viewed','Unseen elevations inferred plain from footprint; secondary bay rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=[{'kind':'nominationText','url':record(REF)['nominationTextUrl'],'cache':f'conflation/oregon/cache/{REF}-Text.pdf','note':'photos embedded in Text PDF viewed; separate Photos PDF not digitized'},{'kind':'nrhpAsset','url':record(REF)['nrhpUrl']}],held=False,held_reason=None,mismatch=None,az=10,height_note='Eave/total from nomination stories/form and photos; see evidence')
