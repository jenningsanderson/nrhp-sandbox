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
 {'gersId':'7ba6ea0d-d115-4a24-95fb-861e22b59fe9','version':2,
  'outline':[[-123.0934888,44.048345],[-123.0933731,44.0482884],[-123.0928981,44.0482868],[-123.0928947,44.0487301],[-123.0934934,44.0487264],[-123.0934888,44.048345]]},
]
footprints.use(FOOTPRINTS, name='McDonald Theater Building')
from _oregon_helpers import T, panels, band
import _oregon_tranche1_helpers as th
from _oregon_finish import finish
REF="82003733"; AZ=38
# Evidence read/viewed: 1925 McDonald Theater, 1-story 160x130ft block, SW corner
# 10th & Willamette. Willamette (E) facade + 1 bay on 10th (N) cream terra cotta,
# 8 bays divided by pilasters w/ grey marble bases; display windows + tripartite
# transoms, black marble panels below, recessed shop doors; classical frieze
# dentils/egg-dart, lion-head cornice, false shed tile roof parapet (now shingle)
# over flat roof; corner piers originally urn-capped, blue terra-cotta medallions;
# theater marquee + great arch above, blade sign; remainder unadorned concrete.
# Photos c.1927-42 + 1981 confirm: awnings, marquee near N end, plain N/S/W walls.
# Footprint: E edge 49.0m=161ft matches 160ft front; depth 47.9m vs text 130ft
# (39.6m) - oversize westward, flagged mismatch, rooted as-is.
# Independent review iter3: lightened flat roof, terracotta parapet band,
# pale awnings, thinner marquee + narrower blade (photos 1/7/13).
b=B(REF, wall=(0.62,0.58,0.52), roof=(0.56,0.53,0.48), trim=(0.88,0.82,0.70),
    accent=(0.55,0.18,0.14))
b.colors.update({"terra":(0.90,0.84,0.71),"marble":(0.12,0.12,0.13),
  "blue":(0.20,0.35,0.55),"tile":(0.68,0.42,0.30),"sign":(0.72,0.22,0.16),
  "awn":(0.80,0.77,0.69)})
b.walls(6.4, mat="wall")                      # unadorned concrete block
b.flat_roof(6.4, overhang=0.15)
# terra-cotta facades: east front (edge2, x~30) full, north (edge3) east bay only
b.box("terra", 30.15, 6.1, 0, 6.55, 0.35, 49.0)          # E facade skin
b.box("terra", 27.0, 30.45, 0, 6.55, 6.6, 0.35)          # N facade, 1 bay
# 8 bays on Willamette: pilasters, storefronts, transoms, marble base, awnings
for k in range(9):
    y=-18.4+49.0*k/8
    b.box("trim", 30.42, y, 0, 6.55, 0.30, 0.85)         # pilaster
    b.box("stone", 30.45, y, 0, 0.85, 0.34, 0.95)        # grey marble base
for k in range(8):
    y=-18.4+49.0*(k+0.5)/8
    if k==6:  # theater entrance bay (2nd from north, per photos)
        b.box("glass", 30.38, y, 0.1, 3.5, 0.18, 4.6)
        b.box("marble", 30.40, y, 0, 0.55, 0.20, 4.8)
        panels_arch=None
        b.box("glass", 30.36, y, 4.55, 6.05, 0.16, 3.4)  # great arch window
        b.box("trim", 30.34, y, 6.05, 6.30, 0.16, 2.2)
        # marquee canopy projecting east + blade sign above
        b.box("accent", 31.9, y, 3.72, 4.18, 3.4, 5.6)   # thin marquee canopy
        b.box("trim", 31.9, y, 4.18, 4.38, 3.6, 5.9)     # marquee fascia
        b.box("sign", 31.35, y, 4.38, 11.2, 1.7, 0.35)   # narrow vertical blade
        b.box("trim", 31.35, y, 10.9, 11.45, 1.95, 0.45)
        continue
    b.box("glass", 30.38, y, 0.75, 3.15, 0.18, 4.7)      # display window
    b.box("marble", 30.40, y, 0, 0.75, 0.20, 4.9)        # black marble panel
    b.box("glass", 30.38, y, 3.35, 4.75, 0.18, 4.7)      # tripartite transom
    for dy in (-1.55,1.55):
        b.box("trim", 30.44, y+dy, 3.35, 4.75, 0.16, 0.22)  # spiral mullions
    # sloped awning over display window (photos)
    b.quad("awn",[30.45,3.25,-(y-2.5)],[30.45,3.25,-(y+2.5)],
           [32.05,2.55,-(y+2.5)],[32.05,2.55,-(y-2.5)])
# north terra-cotta bay storefront + plain north/south/west small windows
b.box("glass", 27.0, 30.68, 0.75, 3.15, 4.6, 0.18)
b.box("glass", 27.0, 30.68, 3.35, 4.75, 4.6, 0.18)
panels(b,3,5,4.4,5.6,w=1.1,ts=[0.12,0.28,0.44,0.60,0.74])
panels(b,1,4,4.2,5.4,w=1.1)
panels(b,4,3,3.6,5.2,w=1.2)
# entablature: architrave/frieze/cornice + dentils + lion heads on E and N-bay
for (cx,cy,sx,sy) in [(30.35,6.1,0.55,49.3),(27.0,30.6,6.9,0.55)]:
    b.box("trim",cx,cy,5.15,5.45,sx,sy)
    b.box("terra",cx,cy,5.45,6.05,sx*0.92,sy if sx<sy else sy*0.92)
    b.box("trim",cx,cy,6.05,6.40,sx*1.25,sy if sx<sy else sy*1.25)
for k in range(40):
    y=-17.8+48.0*k/39
    b.box("trim",30.62,y,5.78,6.02,0.22,0.34)            # dentils
    if k%4==0: b.box("accent",30.68,y,6.08,6.38,0.30,0.42)  # lion heads
# false shed tile parapet sloping back from E cornice + N bay return
b.quad("tile",[30.55,6.40,-(-18.6)],[30.55,6.40,-(30.8)],
       [28.15,7.15,-(30.8)],[28.15,7.15,-(-18.6)])
b.quad("tile",[23.6,6.40,-30.75],[30.55,6.40,-30.75],
       [30.55,7.15,-28.4],[23.6,7.15,-28.4])
b.box("tile",29.3,6.1,6.9,7.15,0.35,49.4)
b.box("tile",30.52,6.1,6.38,6.92,0.28,49.4)  # parapet tile band proud of cornice (photo 1)
b.box("tile",27.0,30.72,6.38,6.92,6.9,0.28)  # N return parapet band
# corner piers with urns + blue medallions (NE, SE; NW plain pier)
for (x,y) in [(30.2,30.5),(30.2,-18.3)]:
    b.box("terra",x,y,0,7.55,1.25,1.25)
    b.box("blue",x+0.68,y,5.55,6.35,0.16,0.80)
    th.prism(b,x,y,0.42,7.55,7.95,mat="trim",n=10)
    th.cone(b,x,y,0.55,7.95,8.55,mat="trim",n=10)
finish(b,7.15,8.55,
 ["Text: 1-story 160x130ft block 1925; Willamette facade + 1 bay on 10th cream terra cotta, 8 bays, pilasters w/ grey marble bases, display windows + tripartite transoms, black marble panels, dentil/egg-dart frieze, lion-head cornice, false shed tile parapet over flat roof, urn-capped corner piers, blue terra-cotta medallions, marquee + arch + blade sign; rest unadorned concrete",
  "Photos viewed c.1927-42/1981: awnings per bay, marquee/blade near north end, plain north alley/south/west walls, sloped parapet"],
 ["Footprint depth 47.9m vs text 130ft/39.6m (front 49.0m matches 160ft): rooted as-is, mismatch flagged; west portion may include later/adjacent mass",
  "Sign lettering, lion-head and egg-dart detail simplified; marquee is 1938-type form, not 1925 copper original",
  "Render1 viewed: front foreshortened/roof-dominated at AZ125, awnings read as fins - AZ38 frontal, tile/awning softened for render2"],
 mismatch="footprint 47.9x49.0m vs nomination 160x130ft (48.8x39.6m): front matches, depth ~8m oversize westward",
 az=AZ, height_note="Overture heightM 7.16 adopted as parapet top; urns 8.55 and blade sign 11.45 above roofline per photos")
