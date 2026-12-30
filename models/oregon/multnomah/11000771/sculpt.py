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
 {'gersId':'64715551-c89e-407e-a9ed-a46e4f87c624','version':2,
  'outline':[[-122.3294908,45.5192638],[-122.3294952,45.5194805],[-122.329754,45.5194799],[-122.3297538,45.5194409],[-122.3298347,45.5194407],[-122.3298341,45.5193293],[-122.32986,45.5193292],[-122.3298596,45.5192354],[-122.329474,45.5192363],[-122.3294742,45.519264],[-122.3294908,45.5192638]]},
]
footprints.use(FOOTPRINTS, name='Springdale School')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='11000771'; AZ=180
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1931 Springdale School 1st Art Deco facing S, symmetrical stucco facade, projecting hip-roof entrance tall pilasters recessed doors, 6/6 sash, auditorium gambrel + later E/W additions in footprint, brick chimney; photos embedded in Text viewed
b=B(REF,wall=(0.86, 0.83, 0.76),roof=(0.45, 0.42, 0.39),trim=(0.94, 0.92, 0.88),accent=(0.55, 0.35, 0.28))
b.colors['brick']=(0.86, 0.83, 0.76)
EAVE=4.5; TOTAL=7; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); b.gable_roof(EAVE,TOTAL,hip=True)
openings(b,FRONT,1,EAVE,spacing=3.0,w=1.3,win_h=1.8)
porch_front(b,FRONT,0.28,1.7,4.4,2); crests(b,FRONT,EAVE,5); chimneys(b,1,TOTAL+0.6,'brick')
# Independent review (separate agent, did not sculpt): projecting entrance pediment + pilaster columns added, parapet crests increased
pediment_front(b,FRONT,EAVE,EAVE+1.6,0.36,0.8)
columns_front(b,FRONT,4,4.2,1.8,0.4,0.32)
finish(b,EAVE,TOTAL,['1931 Springdale School 1st Art Deco facing S, symmetrical stucco facade, projecting hip-roof entrance tall pilasters recessed doors, 6/6 sash, auditorium gambrel + later E/W additions in footprint, brick chimney; photos embedded in Text viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Separate Photos PDF not digitized; embedded Text photos viewed','Unseen elevations inferred plain from footprint; secondary bay rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=[{'kind':'nominationText','url':record(REF)['nominationTextUrl'],'cache':f'conflation/oregon/cache/{REF}-Text.pdf','note':'photos embedded in Text PDF viewed; separate Photos PDF not digitized'},{'kind':'nrhpAsset','url':record(REF)['nrhpUrl']}],held=False,held_reason=None,mismatch=None,az=-35,height_note='Eave/total from nomination stories/form and photos; see evidence')
