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
from footprint_builder import B, record, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'3111ae1d-ebe5-4253-83de-a12408000831','version':2,
  'outline':[[-121.7886579,42.2204329],[-121.788493,42.2201548],[-121.7882659,42.2202286],[-121.7884307,42.2205067],[-121.7886579,42.2204329]]},
]
footprints.use(FOOTPRINTS, name='Baldwin Hotel')
from _oregon_tranche1_helpers import panels, band
from _oregon_finish import finish
REF="73001576"; AZ=320
# Evidence (text read, photos viewed): Baldwin Hotel 1905, Klamath Falls.
# Four-story brick, ca.72x100 ft (footprint 20.4x33.6 m, long axis NW-SE,
# short SE facade to Main St), facade bays either side of wide central bay
# w/ coupled double-hung sash, segmental brick arch heads, tin cornice,
# decorative brick course beneath, brick flues w/ corbeled caps, ground
# story bay windows/storefronts, stone/concrete belt courses at lintels,
# slight brick projections at corners+central bay. Photo: 3-2-3 upper
# windows, lattice transom band over storefronts, central fire escape,
# regular side windows, flat roof, flues along parapet.
b=B(REF, wall=(0.60,0.37,0.29), roof=(0.30,0.27,0.25), trim=(0.82,0.76,0.66), accent=(0.25,0.22,0.20))
b.colors["glass"]=(0.20,0.26,0.30)
EAVE=12.9
b.walls(3.7, mat="stone")            # concrete/masonry ground story (text)
b.colors["stone"]=(0.58,0.50,0.44)
b.walls(EAVE, 3.65, mat="wall")      # brick upper 3 stories, footprint-rooted
for h in (6.75, 9.85): band(b, h, h+0.22, "trim", 0.10)   # belt courses at lintels
band(b, 12.15, 12.55, "accent", 0.12)                     # decorative brick course
band(b, 12.55, 13.05, "trim", 0.20)                       # tin cornice
b.flat_roof(EAVE, overhang=0.1)
# SE facade = edge1 (20.4 m): storefronts + lattice band.
# Independent review: text 'four bays either side of a wide central bay,
# coupled sash' + photo = 4-2-4 grouped openings (10), NOT render2's
# 8 evenly spaced (3-2-3). Place grouped openings explicitly.
panels(b, 1, 4, 0.25, 2.75, w=2.7, mat="glass")
panels(b, 1, 9, 2.95, 3.55, w=1.15, mat="accent")        # lattice transom band
_fa,_fc=b.edges()[1]; _fn,_fL=b.outward(_fa,_fc); _fyaw=math.atan2(_fc[1]-_fa[1],_fc[0]-_fa[0])
for fl in range(3):
    h0=4.35+fl*3.05
    for t in (0.075,0.155,0.235,0.315,0.465,0.535,0.685,0.765,0.845,0.925):
        x=_fa[0]+(_fc[0]-_fa[0])*t; y=_fa[1]+(_fc[1]-_fa[1])*t
        b.box("trim",x+_fn[0]*0.05,y+_fn[1]*0.05,h0-0.09,h0+2.04,1.02,0.14,yaw=_fyaw)
        b.box("glass",x+_fn[0]*0.10,y+_fn[1]*0.10,h0,h0+1.95,0.82,0.14,yaw=_fyaw)
        b.box("trim",x+_fn[0]*0.08,y+_fn[1]*0.08,h0+1.95,h0+2.22,0.62,0.16,yaw=_fyaw)  # segmental arch head
# central bay projection + fire-escape slabs (photo)
a,c=b.edges()[1]; n,L=b.outward(a,c); mx,my=(a[0]+c[0])/2,(a[1]+c[1])/2
yaw=math.atan2(c[1]-a[1], c[0]-a[0])
b.box("wall", mx+n[0]*0.18, my+n[1]*0.18, 3.7, EAVE, 4.6, 0.36, yaw=yaw)
for fl in range(3):
    h=4.2+fl*3.05
    b.box("accent", mx+n[0]*0.75, my+n[1]*0.75, h, h+0.12, 2.7, 1.1, yaw=yaw)
    b.box("accent", mx+n[0]*1.28, my+n[1]*1.28, h+0.12, h+1.0, 2.7, 0.06, yaw=yaw)
# long side elevations (edges 0 SW, 2 NE): regular upper windows, ground small
for idx in (0,2):
    for fl in range(3):
        h0=4.35+fl*3.05
        panels(b, idx, 9, h0, h0+1.9, w=0.95, arch=True)
    panels(b, idx, 7, 1.1, 2.9, w=1.0)
for fl in range(3): panels(b, 3, 5, 4.35+fl*3.05, 6.25+fl*3.05, w=0.95)  # NW rear (unseen, labelled)
# brick flues w/ corbeled caps along roof (photo/text)
for t in (0.18,0.5,0.82):
    for idx in (0,2):
        a,c=b.edges()[idx]; nn,_=b.outward(a,c)
        x=a[0]+(c[0]-a[0])*t-nn[0]*0.8; y=a[1]+(c[1]-a[1])*t-nn[1]*0.8
        b.box("wall", x, y, EAVE-0.4, EAVE+1.15, 0.65, 0.65, yaw=yaw)
        b.box("accent", x, y, EAVE+1.15, EAVE+1.32, 0.85, 0.85, yaw=yaw)
finish(b, EAVE, 14.2,
 ["Text: four-story brick, ca.72x100ft; facade bays either side of wide central bay, coupled sash, segmental arch heads; tin cornice, decorative brick course, corbeled brick flues; ground bay windows, concrete/masonry ground walls; belt courses at lintels; corner/central brick projections",
  "Photos viewed: short SE facade 4-2-4 grouped upper windows (four bays either side of coupled central bay), storefronts w/ lattice transom band, central fire escape, long regular side elevations, flat roof w/ flues"],
 ["Overture heightM 3.12 rejected (4 stories in text/photo); eave 12.9m estimated 3.7+3x3.05",
  "Footprint 20.4x33.6m vs text ca.22x30.5m - close, footprint kept; rear elevation unseen, sparse windows inferred",
  "Independent review iteration3: facade corrected to text/photo 4-2-4 grouped bays; rear elevation unseen"],
 az=AZ, height_note="Text 4 stories; Overture heightM 3.12 is ground-story only, rejected")
