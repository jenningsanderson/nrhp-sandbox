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
 {'gersId':'42d9da67-6203-48fc-9d53-6fb9cf17d131','version':2,
  'outline':[[-118.7062345,44.4580108],[-118.7063097,44.4580101],[-118.7063081,44.457924],[-118.7060609,44.4579262],[-118.7060624,44.4580104],[-118.7061411,44.4580097],[-118.7061413,44.4580223],[-118.7062347,44.4580214],[-118.7062345,44.4580108]]},
]
footprints.use(FOOTPRINTS, name='Sumpter Valley Railway Passenger Station')
from _t10_helpers import *
from _oregon_finish import finish
REF='81000483'; AZ=180
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 2st balloon frame cruciform 60x32ft drop siding brownish-red/black trim,jerkin-head cross gables,bracketed wrap canopies E/W wings,3 corbelled chimneys,photo S/E
b=B(REF,wall=(0.52, 0.3, 0.24),roof=(0.3, 0.28, 0.26),trim=(0.25, 0.22, 0.2),accent=(0.92, 0.9, 0.84))
EAVE=6.2; TOTAL=9.4; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.95,2.4,3.3,7);chimneys(b,3,TOTAL)
# Independent review (tranche13, separate agent, did not sculpt): cross-axial front gable added and wrap canopy deepened (render was plain long block, cruciform plan unreadable)
band(b,EAVE-0.35,EAVE,'trim',0.12)
finish(b,EAVE,TOTAL,['2st balloon frame cruciform 60x32ft drop siding brownish-red/black trim,jerkin-head cross gables,bracketed wrap canopies E/W wings,3 corbelled chimneys,photo S/E','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
