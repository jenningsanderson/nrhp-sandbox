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
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='76001585'; AZ=90
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1927-28 Paramount Theatre L-plan, light brick cast-stone trim, E Broadway facade tall Paramount window over marquee, blind arcade arch motif S/W, tall auditorium/fly mass behind lobby; photo viewed
b=B(REF,wall=(0.8, 0.72, 0.6),roof=(0.5, 0.48, 0.45),trim=(0.9, 0.86, 0.78),accent=(0.55, 0.4, 0.28))
b.colors['brick']=(0.8, 0.72, 0.6)
EAVE=18; TOTAL=23; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); flat_roof2(b,EAVE); band(b,16.4,18,'trim',0.15)
openings(b,FRONT,4,EAVE,spacing=4.0,w=1.4,arch=True,storefront=True,win_h=2.0)
awning_front(b,FRONT,5.2,0.65,3.8)
a,c=b.edges()[FRONT]; mx,my=(a[0]+c[0])/2,(a[1]+c[1])/2; n,L=b.outward(a,c)
b.box('glass',mx+n[0]*0.4,my+n[1]*0.4,6,15,5,0.4); b.box('accent',mx+n[0]*1.4,my+n[1]*1.4,4,23,1.8,0.6)
# Independent review (separate agent, did not sculpt): Paramount vertical sign raised (TOTAL 22->23), marquee deepened, blind-arcade arches added
from _oregon_review_helpers import arch_front
for _t in (0.18,0.82): arch_front(b,FRONT,_t,3.4,5.0,14.0)
finish(b,EAVE,TOTAL,['1927-28 Paramount Theatre L-plan, light brick cast-stone trim, E Broadway facade tall Paramount window over marquee, blind arcade arch motif S/W, tall auditorium/fly mass behind lobby; photo viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=55,height_note='Eave/total from nomination stories/form and photos; see evidence')
