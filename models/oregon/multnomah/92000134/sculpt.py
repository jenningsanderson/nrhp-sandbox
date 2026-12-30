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
 {'gersId':'c42d93d8-78ce-46a6-ab45-eae936d33509','version':1,
  'outline':[[-122.6016377,45.5193625],[-122.6016363,45.5194995],[-122.6016744,45.5194996],[-122.601674,45.5195397],[-122.6017306,45.5195399],[-122.6017323,45.519363],[-122.6017387,45.519363],[-122.6017389,45.519338],[-122.6016289,45.5193375],[-122.6016286,45.5193624],[-122.6016377,45.5193625]]},
]
footprints.use(FOOTPRINTS, name='Graham, Thomas, Building')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='92000134'; AZ=180
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1910 2st wood-frame commercial bldg facing S, flat roof, bracketed cornice, storefront recessed under 2nd story on four fluted columns, large display windows/transoms, 1/1 sash above; photos viewed
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.45, 0.43, 0.4),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.92, 0.9, 0.85)
EAVE=7.5; TOTAL=8.5; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); flat_roof2(b,EAVE); band(b,6.7,7.5,'trim',0.16)
openings(b,FRONT,2,EAVE,spacing=2.6,w=1.1,storefront=True,win_h=1.5)
columns_front(b,FRONT,4,3.8,1.1,0.95)
# Independent review (separate agent, did not sculpt): four fluted columns supporting 2nd story over recessed storefront added, bracketed cornice crests
columns_front(b,FRONT,4,3.6,2.2,0.82,0.3)
crests(b,FRONT,EAVE,6)
finish(b,EAVE,TOTAL,['1910 2st wood-frame commercial bldg facing S, flat roof, bracketed cornice, storefront recessed under 2nd story on four fluted columns, large display windows/transoms, 1/1 sash above; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=-35,height_note='Eave/total from nomination stories/form and photos; see evidence')
