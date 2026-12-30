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
 {'gersId':'8b6601e8-8816-4342-9577-66f5d05720ea','version':4,
  'outline':[[-121.3170271,44.0554203],[-121.3171157,44.0554696],[-121.3172517,44.0553431],[-121.3171662,44.0552957],[-121.3170362,44.0552235],[-121.3169003,44.0553499],[-121.3170271,44.0554203]]},
]
footprints.use(FOOTPRINTS, name='Reid School')
from _oregon_helpers import T
from _oregon_finish import finish
REF="79002053"; AZ=-60
# Evidence: Text Item 7 read + Photos viewed (1979 front/rear, c.1914, 1992
# entrance/north, east+north). Reid School 1914, 3-story masonry, rectangular
# 52x60ft, oriented NE; rock-cut tuff walls weathered grey-brown, dark stone
# trim/belt course/parapet coping; formal facade with slightly projecting
# central section, bold round-arched portal, false triangular pediment
# breaking straight parapet, paired pivot windows in 3 wide bays each side of
# centre, 2-tier ribbon windows in centre 2nd/3rd, escutcheons under belt
# course; rear similar without projection; narrow ends blind except central
# bay per story. Footprint is the rotated rectangle (17.7x21.8m extents,
# bent NE/SW faces at the central projection) inflated ~2-3m vs text
# 15.8x18.3m; walls built to text dims centred/oriented on the footprint.
b=B(REF, wall=(0.55,0.48,0.42), roof=(0.38,0.36,0.34), trim=(0.34,0.30,0.27),
    accent=(0.42,0.36,0.30))
b.colors.update({"stone":(0.50,0.44,0.38),"wood":(0.45,0.34,0.24)})
# u=NW along facade (142.4deg), v=NE (front); origin footprint centroid
t=T(b,-0.6,-1.1,142.4)
SU,SV=18.3,15.8; TOP=9.85
t.walls(0,0,SU,SV,TOP,mat="wall")
def band(su,sv,h0,h1,mat="trim",n=8):  # open segmented band, no box top cap
    for k in range(n):
        u0,u1=-su/2+k*su/n,-su/2+(k+1)*su/n
        for sgn in (1,-1):
            b.quad(mat,t.P(u0,sgn*sv/2,h0),t.P(u1,sgn*sv/2,h0),t.P(u1,sgn*sv/2,h1),t.P(u0,sgn*sv/2,h1))
    for sgn in (1,-1):
        b.quad(mat,t.P(sgn*su/2,-sv/2,h0),t.P(sgn*su/2,sv/2,h0),t.P(sgn*su/2,sv/2,h1),t.P(sgn*su/2,-sv/2,h1))
band(SU+0.22,SV+0.22,3.05,3.45)                    # ground-story belt course
band(SU+0.28,SV+0.28,9.35,TOP)                     # parapet coping
for k in range(6):  # segmented flat roof behind parapet
    t.slab(-SU/2+0.35+(k+0.5)*(SU-0.7)/6,0,(SU-0.7)/6+0.02,SV-0.7,9.55,mat="roof")
# projecting central section, NE front (+v)
t.box(0,SV/2+0.25,0,TOP,5.2,0.85,"stone")
# false triangular pediment breaking parapet at centre
b.tri("stone",t.P(-3.2,SV/2+0.68,TOP),t.P(3.2,SV/2+0.68,TOP),t.P(0,SV/2+0.68,TOP+1.6))
b.tri("trim",t.P(-1.1,SV/2+0.72,TOP+0.18),t.P(1.1,SV/2+0.72,TOP+0.18),t.P(0,SV/2+0.72,TOP+0.95))
# round-arched portal: dark stone arch surround + recessed double door
t.panel(0,SV/2+0.68,0,1,0.05,3.05,w=2.9,arch=True,mat="trim")
t.panel(0,SV/2+0.74,0,1,0.05,2.95,w=2.0,arch=True,mat="door")
# centre ribbon windows 2nd/3rd (2-tier, text/photos)
for h0,h1 in [(4.05,5.55),(5.75,6.75),(7.05,8.55),(8.75,9.25)]:
    t.panel(0,SV/2+0.68,0,1,h0,h1,w=2.6)
# front + rear: 3 wide bays each side of centre, paired windows, 3 stories
# Independent review render3: Text/photos show PAIRED windows in three wide
# bays each side of centre (render2 had one wide panel per bay); wood spandrels
# between 2nd/3rd stories added.
for face,sgn in [("+v",1),("-v",-1)]:
    for u in (-8.0,-5.8,-3.6,3.6,5.8,8.0):
        for h0,h1 in [(0.7,2.85),(3.9,6.5),(6.9,9.2)]:
            for du in (-0.34,0.34):
                t.panel(u+du,sgn*SV/2,0,sgn,h0,h1,w=0.55)
        t.box(u,sgn*(SV/2+0.06),6.5,6.9,1.35,0.12,"wood")  # spandrel
    # escutcheons pendant from belt course (front; rear simplified same)
    for u in (-8.0,-5.8,-3.6,3.6,5.8,8.0):
        t.box(u,sgn*(SV/2+0.12),2.78,3.05,0.4,0.14,"trim")
# rear centre door + windows (rear organised similarly, no projection)
t.panel(0,-SV/2,0,-1,0.05,2.7,w=1.7,arch=True,mat="door")
for h0,h1 in [(3.9,6.5),(6.9,9.2)]:
    t.panel(0,-SV/2,0,-1,h0,h1,w=2.2)
# narrow ends: central bay per story only (text)
for sgn in (1,-1):
    for h0,h1 in [(0.7,2.85),(3.9,6.5),(6.9,9.2)]:
        for dv in (-0.42,0.42):
            t.panel(sgn*SU/2,dv,sgn,0,h0,h1,w=0.65)
finish(b,TOP,TOP+1.6,
 ["Text Item 7: 1914 3-story tuff masonry school 52x60ft oriented NE, grey-brown rock-cut tuff, dark stone trim/belt course/parapet coping, projecting central facade section with round-arched portal + false triangular pediment breaking parapet, paired windows in 3 wide bays each side of centre, 2-tier centre ribbon windows, escutcheons, rear similar without projection, ends blind except central bay/story",
  "Photos viewed: formal stone facade, arched portal, pedimented centre, regular paired-window grid, flat parapet roof, plainer rear with fire escapes (not modelled)"],
 ["Footprint extents 17.7x21.8m exceed text 15.8x18.3m by ~2-3m (terraces/steps?): walls to text dims centred/oriented on footprint, central projection matches bent NE footprint face",
  "Fire escapes in 1979 rear photo omitted (later addition, not in text description); window pivot divisions simplified to paired panels",
  "Render1->2 iteration recorded in README.md"],
 mismatch={"footprintExtentsM":[17.7,21.8],"textDimsM":[15.8,18.3],
           "note":"footprint inflated vs text; orientation/centre/projection agree"},
 az=AZ,height_note="Parapet 9.85m ~ Overture heightM 9.83 (3 stories); pediment apex 11.45m from photos")
