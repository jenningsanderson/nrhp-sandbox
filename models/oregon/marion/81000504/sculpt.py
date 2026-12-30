# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from footprint_builder import B, record
import footprints
FOOTPRINTS=[
 {'gersId':'3b335f18-2fee-47dc-b831-0456d036df15','version':2,
  'outline':[[-123.041751,44.9410982],[-123.0418585,44.9408805],[-123.0415614,44.9408058],[-123.0414522,44.9410238],[-123.041751,44.9410982]]},
]
footprints.use(FOOTPRINTS, name='Boise, R. P., Building')
from _oregon_helpers import T
from _oregon_finish import finish
REF="81000504"; AZ=195
# Evidence: Text Sec.7 read + Photos viewed (south State St, SW corner,
# west Front St). R.P. Boise Building 1913, 2-story brick 84x82ft, major
# south frontage + minor west, cement/cast-stone trim, corner piers inset
# panels, upper flat brick arches cement keystones/sills, belt cornice top
# 1st, Doric entablature triglyphs/paterae, low round-arched pediment
# cresting centre parapet, each street front 8 bays 3-over-3 sash, ground
# 4 wide storefront bays cast-iron columns, west receiving dock sliding
# doors prismatic transom. Footprint rotated square = text dims.
b=B(REF, wall=(0.54,0.34,0.27), roof=(0.38,0.36,0.34), trim=(0.84,0.80,0.72),
    accent=(0.30,0.28,0.26))
b.colors.update({"glass":(0.36,0.44,0.46),"iron":(0.22,0.24,0.24)})
# u=ESE along south facade, v=NNE; south=-v west=-u
t=T(b,1.5,-3.2,-19.5)
S=25.4; TOP=9.8
t.walls(0,0,S,S,TOP,mat="wall")
t.slab(0,0,S-2.2,S-2.2,TOP-0.15,mat="roof")
for face in ("S","W"):
    # belt cornice + Doric entablature + parapet coping
    for h0,h1,mat in [(4.55,4.95,"trim"),(8.75,9.55,"trim"),(9.55,9.95,"trim")]:
        if face=="S": t.box(0,-S/2-0.14,h0,h1,S+0.3,0.34,mat)
        else: t.box(-S/2-0.14,0,h0,h1,0.34,S+0.3,mat)
    for k in range(12):  # triglyphs
        c=-11.5+k*2.09
        if face=="S": t.box(c,-S/2-0.34,8.85,9.45,0.55,0.14,"accent")
        else: t.box(-S/2-0.34,c,8.85,9.45,0.14,0.55,"accent")
    for c in (-S/2+0.7,S/2-0.7):  # corner piers
        if face=="S": t.box(c,-S/2-0.12,0,8.75,1.4,0.3,"wall")
        else: t.box(-S/2-0.12,c,0,8.75,0.3,1.4,"wall")
# arched pediment cresting centre south parapet
b.tri("trim",t.P(-3.4,-S/2-0.2,9.95),t.P(3.4,-S/2-0.2,9.95),t.P(0,-S/2-0.2,11.15))
t.box(0,-S/2-0.22,10.15,10.75,1.5,0.16,"accent")
# upper 8 bays south + west, keystones
for k in range(8):
    c=-11.1+k*3.17
    t.panel(c,-S/2,0,-1,5.7,8.45,w=1.35)
    t.box(c,-S/2-0.16,8.45,8.85,0.42,0.18,"trim")
    t.panel(-S/2,c,-1,0,5.7,8.45,w=1.35)
    t.box(-S/2-0.16,c,8.45,8.85,0.18,0.42,"trim")
# south storefront 4 wide bays, cast-iron columns, centre doors
for k,c in enumerate((-9.5,-3.2,3.2,9.5)):
    if k in (1,2):
        t.panel(c,-S/2,0,-1,0.4,3.6,w=4.6); t.panel(c,-S/2,0,-1,0.05,3.2,w=1.9,mat="door")
    else:
        t.panel(c,-S/2,0,-1,0.4,4.35,w=5.2)
    t.panel(c,-S/2,0,-1,3.75,4.4,w=5.0,mat="glass")
for c in (-12.4,-6.35,0,6.35,12.4): t.box(c,-S/2-0.18,0,4.55,0.42,0.42,"iron")
# west ground: storefront bays + receiving dock sliding doors centre
for c in (-9.5,9.5): t.panel(-S/2,c,-1,0,0.4,4.35,w=5.2)
t.panel(-S/2,0,-1,0,0.05,4.1,w=5.6,mat="door")
t.panel(-S/2,0,-1,0,4.15,4.55,w=5.6,mat="glass")
for c in (-6.35,6.35): t.box(-S/2-0.18,c,0,4.55,0.42,0.42,"iron")
# north/east plain sparse
for c in (-8,0,8):
    t.panel(c,S/2,0,1,5.7,8.45,w=1.3); t.panel(S/2,c,1,0,5.7,8.45,w=1.3)
finish(b,TOP,11.15,
 ["Text Sec.7: 1913 2-story brick Boise Building 84x82ft, south+west fronts 8 bays, cast-stone trim/keystones, belt cornice, Doric entablature triglyphs, arched pediment cresting, 4-bay storefront cast-iron columns, west receiving dock",
  "Photos viewed: dark brick 2-story block, glazed storefront south/west, regular upper sash, strong cornice"],
 ["Overhead garage door alterations (text) modelled back to storefront/dock form; signage omitted",
  "Render1->2 iteration recorded in README.md"],
 az=AZ,height_note="Parapet 9.8m 2 tall commercial floors; pediment 11.15m; no Overture height")
