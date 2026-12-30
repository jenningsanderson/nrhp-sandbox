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
 {'gersId':'56c4661d-2406-4f69-8706-4d45758950f7','version':4,
  'outline':[[-118.3908747,45.9332604],[-118.3908738,45.9332287],[-118.3905467,45.9332328],[-118.390552,45.933435],[-118.3913737,45.9334247],[-118.3913721,45.933365],[-118.3916096,45.933362],[-118.3916167,45.9336372],[-118.3918044,45.9336348],[-118.391804,45.9336199],[-118.3919113,45.9336186],[-118.3919051,45.9333799],[-118.3918017,45.9333812],[-118.3918013,45.9333662],[-118.3919878,45.9333639],[-118.391995,45.9336418],[-118.3922578,45.9336384],[-118.3922526,45.933437],[-118.392597,45.9334327],[-118.3925905,45.9331847],[-118.3920289,45.9331918],[-118.3920325,45.9333298],[-118.3919413,45.9333309],[-118.3919375,45.9331817],[-118.3913583,45.933189],[-118.39136,45.9332543],[-118.3908747,45.9332604]]},
]
footprints.use(FOOTPRINTS, name='Central School')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='10000849'; AZ=90
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1909-10 Central School 2st brick daylight basement hip roof, red/black woven brick concrete quoins, projecting pedimented E entry arch Tuscan columns, classical cornice; photos embedded in Text viewed. HELD footprint
b=B(REF,wall=(0.42, 0.28, 0.24),roof=(0.42, 0.4, 0.38),trim=(0.9, 0.87, 0.8),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.42, 0.28, 0.24)
EAVE=9; TOTAL=12.5; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); band(b,0,1.6,'stone',0.12); b.gable_roof(EAVE,TOTAL,hip=True)
openings(b,FRONT,2,EAVE,spacing=4.4,w=1.3,arch=True,win_h=1.8)
pediment_front(b,FRONT,EAVE,12.2,0.28,0.7); columns_front(b,FRONT,2,5.5,1.4,0.18)
# Independent review (separate agent, did not sculpt): held confirmed (159m merged modern campus vs 1909-10 school); pedimented arched entry + Tuscan columns strengthened on held model
pediment_front(b,FRONT,EAVE,EAVE+2.0,0.34,0.7)
columns_front(b,FRONT,2,5.5,2.0,0.3,0.4)
from _oregon_review_helpers import arch_front
arch_front(b,FRONT,0.5,3.6,0.2,6.0)
finish(b,EAVE,TOTAL,['1909-10 Central School 2st brick daylight basement hip roof, red/black woven brick concrete quoins, projecting pedimented E entry arch Tuscan columns, classical cornice; photos embedded in Text viewed. HELD footprint','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Separate Photos PDF not digitized; embedded Text photos viewed','Unseen elevations inferred plain from footprint; secondary bay rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=[{'kind':'nominationText','url':record(REF)['nominationTextUrl'],'cache':f'conflation/oregon/cache/{REF}-Text.pdf','note':'photos embedded in Text PDF viewed; separate Photos PDF not digitized'},{'kind':'nrhpAsset','url':record(REF)['nrhpUrl']}],held=True,held_reason='Footprint is 159m-long merged modern campus (1951-84 gym/classroom buildings) vs rectangular 1909-10 school; rooted model cannot represent historic school alone',mismatch='Footprint is 159m-long merged modern campus (1951-84 gym/classroom buildings) vs rectangular 1909-10 school; rooted model cannot represent historic school alone',az=55,height_note='Eave/total from nomination stories/form and photos; see evidence')
