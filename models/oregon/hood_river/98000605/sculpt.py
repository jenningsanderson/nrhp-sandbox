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
 {'gersId':'41f985af-689b-4f90-a81d-30a0a64cdfa1','version':2,
  'outline':[[-121.5153721,45.7085053],[-121.5155786,45.7085058],[-121.5155791,45.7084182],[-121.5156451,45.7084183],[-121.5156455,45.708346],[-121.5155811,45.7083459],[-121.5155814,45.7083077],[-121.515369,45.7083072],[-121.5153539,45.7083071],[-121.5153537,45.7083403],[-121.514989,45.7083393],[-121.5149881,45.7084934],[-121.5151556,45.7084939],[-121.5151555,45.7085023],[-121.5152189,45.7085024],[-121.5152189,45.7084915],[-121.5152766,45.7084917],[-121.5153722,45.7084919],[-121.5153721,45.7085053]]},
]
footprints.use(FOOTPRINTS, name='Hood River County Library and Georgiana Smith Park')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='98000605'; AZ=180
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1913-14 Jacobethan Carnegie library 52x68ft, brick cast-stone trim, central gable roof lower flat wings, stepped parapet gables, Tudor-arch portico, leaded multi-pane windows; photos viewed. HELD footprint
b=B(REF,wall=(0.55, 0.32, 0.24),roof=(0.42, 0.4, 0.38),trim=(0.9, 0.87, 0.8),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.55, 0.32, 0.24)
EAVE=8; TOTAL=11; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); flat_roof2(b,EAVE); band(b,3.8,4.2,'trim',0.1)
gable_prism(b,b.cx+6,b.cy,20,15,EAVE,TOTAL,axis='y',over=0.3)
openings(b,FRONT,2,EAVE,spacing=3.2,w=1.5,arch=True,win_h=1.8)
porch_front(b,FRONT,0.22,1.6,3.6,2)
# Independent review (separate agent, did not sculpt): held confirmed (908m2 merged park/deck vs 52x68ft library); stepped parapet crests + Tudor-arch portico strengthened on held model
crests(b,FRONT,EAVE,7)
from _oregon_review_helpers import arch_front
arch_front(b,FRONT,0.5,3.2,0.2,5.0)
band(b,7.2,8.0,'trim',0.16)
finish(b,EAVE,TOTAL,['1913-14 Jacobethan Carnegie library 52x68ft, brick cast-stone trim, central gable roof lower flat wings, stepped parapet gables, Tudor-arch portico, leaded multi-pane windows; photos viewed. HELD footprint','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=True,held_reason='Footprint 908 m2 / 51m long vs nomination library 52x68 ft (328 m2); polygon merges park/deck/adjacent mass west of library, so rooted model would triple library size',mismatch='Footprint 908 m2 / 51m long vs nomination library 52x68 ft (328 m2); polygon merges park/deck/adjacent mass west of library, so rooted model would triple library size',az=-35,height_note='Eave/total from nomination stories/form and photos; see evidence')
