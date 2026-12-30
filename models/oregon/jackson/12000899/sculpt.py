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
 {'gersId':'2a25cb5d-40a7-48c1-ba53-c48fee2b2230','version':3,
  'outline':[[-122.8829768,42.3171584],[-122.8835183,42.3171592],[-122.8835182,42.3173233],[-122.8837571,42.3173245],[-122.8837576,42.3172353],[-122.8838514,42.3172355],[-122.8838523,42.317053],[-122.8838156,42.3170524],[-122.8838165,42.3169756],[-122.8836677,42.3169763],[-122.8836646,42.3169762],[-122.8835397,42.3169752],[-122.8835411,42.3168766],[-122.8836666,42.3168772],[-122.8836671,42.3168392],[-122.8835931,42.3168391],[-122.8835933,42.3167002],[-122.8835176,42.3166997],[-122.883517,42.3166997],[-122.883203,42.3166996],[-122.8832009,42.316729],[-122.8829808,42.3167282],[-122.8829768,42.3171584]]},
]
footprints.use(FOOTPRINTS, name='Washington Elementary School')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='12000899'; AZ=90
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1931 2st Stripped Classical school, asymmetrical U footprint, flat roof/continuous parapet, smooth stucco, symmetrical E fenestration, two formal E entrances, longer N wing with additions; photos embedded in Text viewed
b=B(REF,wall=(0.84, 0.8, 0.72),roof=(0.52, 0.5, 0.46),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.84, 0.8, 0.72)
EAVE=9; TOTAL=10.2; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); flat_roof2(b,EAVE); band(b,8.2,9.0,'trim',0.14)
openings(b,FRONT,2,EAVE,spacing=3.0,w=1.5,win_h=2.0)
crests(b,FRONT,EAVE,5); columns_front(b,FRONT,4,7.5,1.2,0.55)
# Independent review (separate agent, did not sculpt): two formal E entrances given arched surrounds + parapet crests per embedded photos
from _oregon_review_helpers import arch_front
for _t in (0.28,0.72): arch_front(b,FRONT,_t,3.2,0.2,5.2)
crests(b,FRONT,EAVE,6)
finish(b,EAVE,TOTAL,['1931 2st Stripped Classical school, asymmetrical U footprint, flat roof/continuous parapet, smooth stucco, symmetrical E fenestration, two formal E entrances, longer N wing with additions; photos embedded in Text viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Separate Photos PDF not digitized; embedded Text photos viewed','Unseen elevations inferred plain from footprint; secondary bay rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=[{'kind':'nominationText','url':record(REF)['nominationTextUrl'],'cache':f'conflation/oregon/cache/{REF}-Text.pdf','note':'photos embedded in Text PDF viewed; separate Photos PDF not digitized'},{'kind':'nrhpAsset','url':record(REF)['nrhpUrl']}],held=False,held_reason=None,mismatch=None,az=55,height_note='Eave/total from nomination stories/form and photos; see evidence')
