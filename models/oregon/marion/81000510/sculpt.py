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
 {'gersId':'a72404b3-5093-4a97-bec0-58fe8e551444','version':2,
  'outline':[[-123.030727,44.9435209],[-123.0310085,44.9435961],[-123.0311471,44.9433364],[-123.0308656,44.9432612],[-123.030727,44.9435209]]},
]
footprints.use(FOOTPRINTS, name='Old Garfield School')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF = "81000510"; AZ = 215
# Evidence: Old Garfield School 1909 Salem, 3.5 stories, buff face brick,
# high cement-finished ground story, oriented W to Cottage St, H-plan,
# longitudinal volumes hipped roofs wide bracketed overhanging eaves, broad
# hip dormers N+S + above centre W, facade 4 bays each end section + 3 bays
# centre 3rd story, 1/1 windows w/ many-pane toplights, continuous sills,
# side windows smaller many-pane upper sash, easterly 2 bays side blind,
# belt cornice over ground story, corbelled architrave/frieze/denticulated
# cornice, brick quoins, central 2-story pedimented portico (recessed
# entrance, principal's office 5 narrow mullioned windows, school title in
# pediment), rear porch + later stair/service tower. Photos viewed: light
# buff brick, grouped tall windows, quoins, bracketed eaves, hip dormers.
# Footprint simple rotated rectangle 23.7x30.7m (H notches not captured);
# edge1 = NW long facade (west/Cottage), edge3 = rear SE, edges0/2 = ends.
b = B(REF, wall=(0.76,0.66,0.52), roof=(0.40,0.36,0.33), trim=(0.84,0.78,0.66), accent=(0.55,0.45,0.34))
b.colors["stone"] = (0.70,0.66,0.58)
EAVE = 10.7
b.walls(3.1, mat="stone")                        # high cement ground story
b.walls(EAVE, 3.05, mat="wall")                  # buff brick upper
band(b, 3.1, 3.5, "trim", 0.14)                  # belt cornice
band(b, 9.85, EAVE, "trim", 0.18)                # entablature/dentil cornice
# eave brackets along long facades
for idx in (1, 3):
    a, c = b.edges()[idx]; n, L = b.outward(a, c)
    yaw = math.atan2(c[1]-a[1], c[0]-a[0])
    for k in range(13):
        t = (k+0.5)/13; x = a[0]+(c[0]-a[0])*t+n[0]*0.42; y = a[1]+(c[1]-a[1])*t+n[1]*0.42
        b.box("trim", x, y, 9.45, 10.65, 0.24, 0.8, yaw=yaw)
# hip roof over longitudinal mass (H volumes approximated on rectangle)
ax = b._axis(); b.gable_roof(EAVE, 14.1, hip=True)
# windows: facade grouped bays, sides, ends; ground small
panels(b, 1, 11, 4.05, 6.35, w=1.15)
panels(b, 1, 11, 7.15, 9.45, w=1.15)
panels(b, 1, 9, 0.85, 2.55, w=1.0)
panels(b, 3, 9, 4.05, 6.35, w=1.1); panels(b, 3, 9, 7.15, 9.45, w=1.1)
panels(b, 3, 7, 0.85, 2.55, w=1.0)
for idx in (0, 2):
    panels(b, idx, 6, 4.05, 6.35, w=1.05); panels(b, idx, 6, 7.15, 9.45, w=1.05)
    panels(b, idx, 5, 0.85, 2.55, w=0.95)
# continuous sill bands facade
for idx in (1, 3):
    a, c = b.edges()[idx]; n, L = b.outward(a, c)
    yaw = math.atan2(c[1]-a[1], c[0]-a[0])
    for h in (3.95, 7.05):
        b.box("trim", (a[0]+c[0])/2+n[0]*0.09, (a[1]+c[1])/2+n[1]*0.09, h, h+0.16, L*0.94, 0.16, yaw=yaw)
# central 2-story pedimented portico on west facade (edge1 midpoint)
a, c = b.edges()[1]; n, L = b.outward(a, c); yaw = math.atan2(c[1]-a[1], c[0]-a[0])
mx, my = (a[0]+c[0])/2, (a[1]+c[1])/2
px, py = mx+n[0]*1.15, my+n[1]*1.15
b.box("wall", px, py, 0.0, 7.0, 6.4, 2.3, yaw=yaw)
b.box("stone", px, py, 0.0, 3.1, 6.5, 2.4, yaw=yaw)
cs, sn = math.cos(yaw), math.sin(yaw)
def PP(dx, off, h): return [px+dx*cs+n[0]*off, h, -(py+dx*sn+n[1]*off)]
b.tri("trim", PP(-3.4,1.25,7.0), PP(3.4,1.25,7.0), PP(0,1.25,8.35))       # pediment
b.quad("roof", PP(-3.4,1.25,7.0), PP(0,1.25,8.35), PP(0,-1.2,8.35), PP(-3.4,-1.2,7.0))
b.quad("roof", PP(0,1.25,8.35), PP(3.4,1.25,7.0), PP(3.4,-1.2,7.0), PP(0,-1.2,8.35))
for k in range(5):  # five narrow mullioned office windows
    dx = -2.0+k*1.0
    b.box("glass", px+dx*cs+n[0]*1.22, py+dx*sn+n[1]*1.22, 4.15, 6.45, 0.62, 0.16, yaw=yaw)
b.box("door", px+n[0]*1.22, py+n[1]*1.22, 0.05, 2.85, 1.8, 0.18, yaw=yaw)  # recessed entrance
for dx in (-3.05, 3.05):  # portico quoins
    b.box("trim", px+dx*cs+n[0]*1.1, py+dx*sn+n[1]*1.1, 3.1, 7.0, 0.55, 0.4, yaw=yaw)
# corner quoins
for (x, y) in b.pts:
    for k in range(6):
        b.box("trim", x, y, 3.6+k*1.18, 4.35+k*1.18, 0.5, 0.5)
# broad hip dormers: centre W + two each long slope (approx on roof surface)
for idx, ts in [(1,(0.22,0.5,0.78)), (3,(0.3,0.7))]:
    a, c = b.edges()[idx]; n, L = b.outward(a, c); yaw = math.atan2(c[1]-a[1], c[0]-a[0])
    for t in ts:
        x = a[0]+(c[0]-a[0])*t-n[0]*1.7; y = a[1]+(c[1]-a[1])*t-n[1]*1.7
        dormer(b, x, y, 10.75, w=4.2, d=2.4, h=1.7, yaw=yaw+math.pi/2)  # broad dormers at eave (indep review)
        gx = a[0]+(c[0]-a[0])*t+n[0]*0.06; gy = a[1]+(c[1]-a[1])*t+n[1]*0.06
        b.box("glass", gx, gy, 11.0, 12.15, 2.8, 0.16, yaw=yaw)  # dormer window band
# facade grouping breaks 4+3+4 (indep review: was uniform 11)
a, c = b.edges()[1]; n, L = b.outward(a, c); yaw = math.atan2(c[1]-a[1], c[0]-a[0])
for t in (0.365, 0.635):
    b.box("wall", a[0]+(c[0]-a[0])*t+n[0]*0.14, a[1]+(c[1]-a[1])*t+n[1]*0.14, 3.5, 9.85, 0.85, 0.2, yaw=yaw)
# rear porch + later stair/service tower (east/rear centre)
a, c = b.edges()[3]; n, L = b.outward(a, c); yaw = math.atan2(c[1]-a[1], c[0]-a[0])
mx, my = (a[0]+c[0])/2+n[0]*1.0, (a[1]+c[1])/2+n[1]*1.0
b.box("stone", mx, my, 0.0, 11.2, 3.6, 2.0, yaw=yaw)
b.box("roof", mx, my, 11.2, 11.55, 4.0, 2.4, yaw=yaw)
b.box("door", mx+n[0]*1.15, my+n[1]*1.15, 0.05, 2.7, 1.5, 0.18, yaw=yaw)
finish(b, EAVE, 14.1,
 ["Text: 1909, 3.5-story buff brick, cement ground story, H-plan, hip roofs bracketed eaves, broad hip dormers, facade 4+3+4 bays, belt cornice, dentil entablature, quoins, central 2-story pedimented portico w/ 5 mullioned windows, rear porch+tower",
  "Photos viewed: light buff brick, grouped tall many-pane windows, quoins, bracketed eaves, dormers, portico"],
 ["Footprint is plain rectangle: H-plan notches/longitudinal twin hip volumes not captured, single hip + dormers approximate; blind easterly side bays not distinguished",
  "Overture heightM 12.13 between eave 10.7 and ridge 14.1 (lidar mid-roof); ridge estimated"],
 az=AZ, height_note="Overture 12.13m adopted as mid-roof; eave 10.7 from 3.5 stories text, ridge 14.1 estimated")
