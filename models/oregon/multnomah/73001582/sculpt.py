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
 {'gersId':'582abab3-97fb-49f1-a775-2aa8e738cfc3','version':2,
  'outline':[[-122.6785081,45.5188527],[-122.6785728,45.5187344],[-122.6785588,45.5187307],[-122.6785818,45.5186886],[-122.6786048,45.5186465],[-122.6786207,45.5186508],[-122.6786846,45.5185339],[-122.6785131,45.5184879],[-122.6784618,45.5184741],[-122.6784648,45.5184685],[-122.6783466,45.5184368],[-122.6782846,45.5184202],[-122.6782805,45.5184277],[-122.6782416,45.5184173],[-122.678192,45.5185082],[-122.6781804,45.518505],[-122.6781085,45.5186365],[-122.6781198,45.5186396],[-122.6780669,45.5187365],[-122.6781238,45.5187518],[-122.6781194,45.51876],[-122.6782813,45.5188034],[-122.6782869,45.5187933],[-122.6783386,45.5188072],[-122.6785081,45.5188527]]},
]
footprints.use(FOOTPRINTS, name='Pioneer Courthouse')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF = "73001582"; AZ = 35
# Evidence (text read, photos viewed): Pioneer Courthouse 1869-73, rectangular
# stone Italianate federal building, 1903 west wings in same stone; rusticated
# basement, 1st story 9 bays w/ flattened-arch windows, 2nd+3rd grouped under
# colossal Roman Doric pilasters, salient string course, Doric entablature,
# pediment over projecting central section of each facade, modified gable-hip
# roof, octagonal wooden cupola w/ domed cap center. Photos: tan stone,
# pedimented end pavilions, arched ground windows, tall 2nd, square 3rd.
b = B(REF, wall=(0.72,0.63,0.52), roof=(0.42,0.40,0.38), trim=(0.80,0.73,0.62), accent=(0.55,0.47,0.38))
b.colors["stone"] = (0.62,0.54,0.44)
fp = list(b.pts); cx, cy = b.cx, b.cy
b.walls(3.0, mat="stone")                 # rusticated basement
b.walls(13.2, 2.95, mat="wall")           # stone upper stories, footprint-rooted
band(b, 3.0, 3.45, "trim", 0.14)          # salient string course
band(b, 12.55, 13.35, "trim", 0.18)       # entablature/cornice
# openings on every substantial facade: arched ground, tall 2nd, square 3rd
for idx,(a,c) in enumerate(b.edges()):
    L = math.hypot(c[0]-a[0], c[1]-a[1])
    if L < 8: continue
    n = max(2, int(L//3.4))
    panels(b, idx, n, 0.7, 2.55, w=1.15, arch=True)
    panels(b, idx, n, 4.3, 8.6, w=1.05)
    panels(b, idx, n, 9.7, 11.6, w=0.95)
# pediments over central sections of the four long facades (photo)
for idx in (0, 6, 11, 15):
    a,c = b.edges()[idx]; n,L = b.outward(a,c)
    mx,my = (a[0]+c[0])/2+n[0]*0.25, (a[1]+c[1])/2+n[1]*0.25
    yaw = math.atan2(c[1]-a[1], c[0]-a[0])
    # INDEP REVIEW: pediments read as small floating triangles vs photo;
    # widen to facade scale, raise apex, add sloped pediment roof returns
    b.box("wall", mx, my, 3.4, 13.3, min(15.0,L*0.82), 0.7, yaw=yaw)  # projecting centre
    cs,sn = math.cos(yaw), math.sin(yaw); w = min(15.0,L*0.82)/2
    p = lambda dx,h,off=0: [mx+dx*cs-n[0]*off, h, -(my+dx*sn-n[1]*off)]
    b.tri("trim", p(-w,13.3), p(w,13.3), p(0,16.9))
    b.quad("roof", p(-w,13.3), p(0,16.9), p(0,16.9,5.0), p(-w,13.3,5.0))
    b.quad("roof", p(0,16.9), p(w,13.3), p(w,13.3,5.0), p(0,16.9,5.0))
    b.box("glass", mx+n[0]*0.3, my+n[1]*0.3, 4.4, 8.5, 1.2, 0.15, yaw=yaw)
# modified gable-hip roof + octagonal cupola w/ domed cap (text)
b.gable_roof(13.3, 15.1, hip=True)
# INDEP REVIEW: cupola squat vs photo dome; taller glazed drum + dome,
# and text's four sandstone chimneys on EACH of east/west sides (was 2)
prism(b, cx, cy, 3.5, 14.4, 15.7, mat="trim", n=8)
prism(b, cx, cy, 2.9, 15.7, 17.7, mat="glass", n=8)
prism(b, cx, cy, 3.3, 17.7, 18.15, mat="trim", n=8)
cone(b, cx, cy, 3.45, 18.15, 19.3, mat="accent", n=8)
for dx in (-18,18):
    for dy in (-12,-4,4,12):
        b.box("stone", cx+dx, cy+dy, 13.0, 16.7, 1.15, 1.15)  # rooted in roof (render3 float fix)
finish(b, 13.3, 19.3,
 ["Text: stone rectangular block + 1903 west wings same stone; rusticated basement; flattened-arch 1st-story windows; colossal Roman Doric pilasters grouping 2nd/3rd; string course + Doric entablature; pediment over projecting central section each facade; modified gable-hip roof; octagonal wood cupola, domed cap",
  "Photos viewed: tan stone facades, pedimented pavilions, arched ground/tall 2nd/square 3rd windows, low hip roof"],
 ["Pilaster rhythm simplified to projecting centres + bands; cupola rebuilt form (absent in some photo eras) from text",
  "Render1: pediments/cupola read too small vs photo - pediment raised, cupola enlarged/lightened, ridge lowered"],
 az=AZ, height_note="Overture heightM 19.3 adopted as cupola top; eave 13.3 from 3 stories+basement in text/photos")
