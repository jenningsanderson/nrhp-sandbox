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
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'64ecdd7f-fb33-4882-afe2-18559454939e','version':2,
  'outline':[[-122.677847,45.516497],[-122.6785757,45.516691],[-122.6788536,45.5161784],[-122.678125,45.5159844],[-122.6779874,45.5162381],[-122.677847,45.516497]]},
]
footprints.use(FOOTPRINTS, name='Multnomah County Courthouse')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="79002136"; AZ=35
# Evidence text+photos: 8-story Neoclassical, 200ft square, granite 2-story
# pedestal, limestone columns/pilasters/entablature, terra cotta, E+W 4-story
# colonnade 6 Ionic columns / 7 bays triple windows, pedestal 9 bays,
# N+S 3 wide+2 narrow bays pilasters 2-story windows, recessed 7-8th floors
# plaster, slight hip ribbed metal roof, central courtyard 64x100ft+1951 annex.
# Edges 0=N 1=W 2=S 3,4=E
b=B(REF, wall=(0.74,0.69,0.60), roof=(0.45,0.44,0.42), trim=(0.84,0.80,0.72), accent=(0.58,0.54,0.47))
b.colors["stone"]=(0.62,0.59,0.53)
b.walls(7.0, mat="stone")            # granite pedestal 2 stories
b.walls(17.6, 7.0, mat="wall")       # terra cotta upper
band(b,6.7,7.3,"trim",0.22)
band(b,17.6,18.7,"trim",0.38)        # entablature
band(b,18.7,19.05,"accent",0.20)
# recessed attic floors 7-8 (inset box following square, rotated by edge0 yaw)
a,c=b.edges()[0]; yaw=math.atan2(c[1]-a[1],c[0]-a[0])
# INDEPENDENT REVIEW fix: 55m attic = 2.9m (9.5ft) recess per text; slight hip only
b.walls(22.55,18.7,"wall",rect(b.cx,b.cy,55,55,yaw=yaw))  # walls only, no box top fan
hip_prism(b,b.cx,b.cy,55,55,22.55,22.91,over=0.3,yaw=yaw,ridge_frac=0.85)
# attic windows on inset box faces (axes from edge0)
d=[math.cos(yaw),math.sin(yaw)]; nn=[-d[1],d[0]]
for sgn in (-1,1):
  for k in range(-3,4):
    for (ax,ay,ww,hh) in [(d,nn,1.4,0.2),(nn,d,0.2,1.4)]:
      x=b.cx+ax[0]*k*6.5+ay[0]*sgn*27.65; y=b.cy+ax[1]*k*6.5+ay[1]*sgn*27.65
      b.box("glass",x,y,20.0,21.9,ww,hh,yaw=yaw)
# pedestal 9 bays tall windows all facades; entrances E/W centre
for idx in (0,2): panels(b,idx,9,1.0,5.9,w=1.7)
panels(b,1,9,1.0,5.9,w=1.7,doors={3,5})
panels(b,3,5,1.0,5.9,w=1.7,doors={2}); panels(b,4,4,1.0,5.9,w=1.7)
# colonnade E/W: 6 Ionic columns + 7 bays x 4 rows triple windows
for idx in (1,3,4):
    aa,cc=b.edges()[idx]; n,L=b.outward(aa,cc)
    ncol=6 if idx==1 else 3
    for k in range(ncol):
        t=(k+0.5)/ncol if idx!=1 else (k+1)/7
        x=aa[0]+(cc[0]-aa[0])*t+n[0]*0.55; y=aa[1]+(cc[1]-aa[1])*t+n[1]*0.55
        prism(b,x,y,0.68,7.3,17.0,mat="trim",n=10)
        b.box("trim",x,y,17.0,17.6,1.35,1.35,yaw=yaw)
        b.box("trim",x,y,7.0,7.45,1.3,1.3,yaw=yaw)
    nb=7 if idx==1 else 4
    for row in range(4):
        panels(b,idx,nb,7.9+row*2.45,9.7+row*2.45,w=2.0)
# N/S pilaster bays: 5 bays, 2-story windows x2 tiers
for idx in (0,2):
    panels(b,idx,5,7.9,12.2,w=2.6); panels(b,idx,5,13.0,17.0,w=2.6)
    aa,cc=b.edges()[idx]; n,L=b.outward(aa,cc)
    for k in range(6):
        t=k/5; x=aa[0]+(cc[0]-aa[0])*t+n[0]*0.18; y=aa[1]+(cc[1]-aa[1])*t+n[1]*0.18
        b.box("trim",x,y,7.3,17.6,0.9,0.35,yaw=yaw)
finish(b,18.7,22.91,
 ["Text: 200ft square 8-story Neoclassical, granite 2-story pedestal 9 bays, E/W 4-story colonnade 6 Ionic columns 7 triple-window bays, N/S pilaster bays 2-story windows, limestone entablature, recessed plaster 7-8th floors, slight hip ribbed roof, 64x100ft courtyard+1951 annex",
  "Photos viewed: S+E and E+N exteriors, light stone, tall pedestal windows, colonnade, dentilled entablature, recessed attic small windows"],
 ["Central courtyard/1951 annex interior to solid Overture footprint, not modelled (hidden by attic mass); ornament (lions heads/rondels) omitted; AC units in photo omitted",
  "Render1->2: see REVIEW"],
 az=AZ, height_note="Overture heightM 22.91 total; entablature 18.7 from 6 main floors text/photos")
