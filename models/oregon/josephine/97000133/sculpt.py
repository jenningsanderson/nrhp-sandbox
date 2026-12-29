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
from _oregon_builder import B,record
from _t10_helpers import *
from _oregon_finish import finish
REF='97000133'; AZ=180
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 2st brick Commercial flat roof straight parapet 30x75ft+25ft rear,S facade 2 bays strip pilasters corbel chain,segmental storefronts,2nd oriel bays photo
b=B(REF,wall=(0.55, 0.32, 0.24),roof=(0.3, 0.28, 0.26),trim=(0.88, 0.82, 0.7),accent=(0.3, 0.28, 0.26))
EAVE=7.6; TOTAL=8.4; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=True,storefront=True,win_h=1.5)
awning_front(b,FRONT,3.4,0.9,1.6);bay_front(b,FRONT,2,EAVE,0.3,3.0);crests(b,FRONT,EAVE,4)
# Independent review (tranche13, separate agent, did not sculpt): held confirmed (footprint far exceeds 30x100ft annex); second polygonal oriel bay and segmental-arch openings added
bay_front(b,FRONT,2,EAVE,0.7,3.0)
finish(b,EAVE,TOTAL,['2st brick Commercial flat roof straight parapet 30x75ft+25ft rear,S facade 2 bays strip pilasters corbel chain,segmental storefronts,2nd oriel bays photo','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=True,held_reason='HELD footprint 1195m2/69x34m far exceeds annex 30x100ft incl rear addition; merges parent hotel site/neighbours, wrong footprint for annex alone',mismatch='HELD footprint 1195m2/69x34m far exceeds annex 30x100ft incl rear addition; merges parent hotel site/neighbours, wrong footprint for annex alone',az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
