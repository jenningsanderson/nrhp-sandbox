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
 {'gersId':'f41a4c57-d427-4332-a0da-e2cfb39ffa6f','version':2,
  'outline':[[-122.6833843,45.5187479],[-122.683765,45.5188489],[-122.683908,45.5185841],[-122.6837585,45.5185445],[-122.6835254,45.5184826],[-122.6833015,45.5184233],[-122.6831638,45.5183867],[-122.6831505,45.5184114],[-122.6830208,45.5186515],[-122.6833843,45.5187479]]},
]
footprints.use(FOOTPRINTS, name='Medical Arts Building')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='86002968'; AZ=0
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1925 8st Italian Renaissance Medical Arts, sand-gray glazed brick, cast-stone quoins/trim, base+5st shaft+classical cornice, ground storefronts Doric pilasters, central N vaulted portico, many 1/1 sash; U-plan above 2nd floor (court on S, labelled gap); photos viewed
b=B(REF,wall=(0.76, 0.7, 0.6),roof=(0.5, 0.48, 0.44),trim=(0.88, 0.84, 0.76),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.76, 0.7, 0.6)
EAVE=28; TOTAL=30; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); flat_roof2(b,EAVE); band(b,0,7,'trim',0.10); band(b,26.6,28,'trim',0.16)
openings(b,FRONT,8,EAVE,spacing=3.2,w=1.05,storefront=True,win_h=1.5)
columns_front(b,FRONT,4,6.5,1.6,0.22); pediment_front(b,FRONT,7,8.6,0.22,1.4)
# Independent review (separate agent, did not sculpt): cast-stone belt courses at base/shaft added, vaulted N portico arch strengthened
band(b,7.0,7.6,'trim',0.16); band(b,10.5,11.1,'trim',0.14)
from _oregon_review_helpers import arch_front
arch_front(b,FRONT,0.5,4.2,0.2,6.8)
finish(b,EAVE,TOTAL,['1925 8st Italian Renaissance Medical Arts, sand-gray glazed brick, cast-stone quoins/trim, base+5st shaft+classical cornice, ground storefronts Doric pilasters, central N vaulted portico, many 1/1 sash; U-plan above 2nd floor (court on S, labelled gap); photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=145,height_note='Eave/total from nomination stories/form and photos; see evidence')
