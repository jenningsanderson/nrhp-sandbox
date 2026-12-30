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
 {'gersId':'5d26378d-5039-411b-899a-735a32ebb5c4','version':1,
  'outline':[[-122.6468151,45.5051206],[-122.6465437,45.5052813],[-122.6467035,45.5054147],[-122.6468726,45.5053145],[-122.6468476,45.5052936],[-122.6469202,45.5052506],[-122.6468881,45.5052239],[-122.6469178,45.5052063],[-122.6468151,45.5051206]]},
]
footprints.use(FOOTPRINTS, name='Mizpah Presbytarian Church of East Portland')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="83002174"; AZ=235
# Text+photos: 1891 Carpenter Gothic, moved 1911 onto concrete basement,
# 64x128ft basilican E-W, narrow wood siding light tan, reddish-stain gables/
# trim, light-red shingles; W facade high gable + large stained window,
# battlemented 10x10ft bell tower 44ft at NW w/ porch+stairs below, transept
# gables N/S slightly lower, 1924 E addition wider, near-flat roof ~transept
# eave height, grouped plain/trefoil windows.
b=B(REF, wall=(0.82,0.74,0.60), roof=(0.55,0.36,0.28), trim=(0.52,0.30,0.22), accent=(0.42,0.26,0.20))
b.colors["stone"]=(0.68,0.64,0.58); b.colors["glass"]=(0.32,0.48,0.46)
b.walls(2.3,mat="stone")             # high concrete basement
b.walls(7.1,2.3,mat="wall")
yaw=math.radians(40)                 # E-W axis rotated NE (edge0 dir)
# nave gable W 2/3 + transept cross gable; E addition near-flat slab
gable_prism(b,-2.5,-0.5,21,13,7.1,11.3,axis="x",over=0.45,yaw=yaw,gable_mat="trim")
gable_prism(b,0.5,1.5,16,9,7.1,10.2,axis="y",over=0.4,yaw=yaw,gable_mat="trim")
cs,sn=math.cos(yaw),math.sin(yaw)
ax,ay=14.5,11.5                      # 1924 addition centre (E end)
b.box("roof",ax,ay,7.55,7.95,11,15,yaw=yaw)
b.box("wall",ax,ay,7.1,7.55,10.5,14.5,yaw=yaw)
# W facade edge7 large stained window + basement windows; N/S/E grouped
panels(b,7,1,3.4,7.6,w=2.6,arch=True)
panels(b,7,3,0.7,1.9,w=0.95)
for idx,n in [(0,5),(2,4),(4,2)]:
    panels(b,idx,n,3.6,6.3,w=1.15,arch=True)
    panels(b,idx,n,0.7,1.9,w=0.95)
panels(b,1,5,3.6,6.4,w=1.15,arch=True)   # E addition upper groups
panels(b,1,5,0.7,1.9,w=0.95)
# battlemented tower NW (~(-6.8,-0.8)), 44ft=13.4m, shake siding
tx,ty=-6.8,-0.8
b.box("wall",tx,ty,0,12.55,3.3,3.3,yaw=yaw)
b.box("trim",tx,ty,12.55,12.95,3.75,3.75,yaw=yaw)   # cornice
for dx,dy in [(-1.5,-1.5),(1.5,-1.5),(1.5,1.5),(-1.5,1.5)]:
    x=tx+dx*cs-dy*sn; y=ty+dx*sn+dy*cs
    b.box("wall",x,y,12.95,13.7,0.5,0.5,yaw=yaw)  # battlements
# INDEPENDENT REVIEW fix: continuous battlemented parapet (photo/text landmark)
# was only 4 corner posts. Parapet walls + merlons on all 4 tower faces.
for ang in (yaw,yaw+math.pi/2,yaw+math.pi,yaw+3*math.pi/2):
    x=tx+math.cos(ang)*1.58; y=ty+math.sin(ang)*1.58
    b.box("wall",x,y,12.95,13.45,3.3,0.28,yaw=ang+math.pi/2)
    for s in (-1.1,0,1.1):
        mx=x-math.sin(ang)*s; my=y+math.cos(ang)*s
        b.box("wall",mx,my,13.45,13.85,0.62,0.30,yaw=ang+math.pi/2)
for ang in (yaw+math.pi,yaw+math.pi/2):              # louvered pointed openings W/N
    x=tx+math.cos(ang)*1.72; y=ty+math.sin(ang)*1.72
    b.box("accent",x,y,9.3,12.2,0.72,0.16,yaw=ang+math.pi/2)
    b.box("glass",x,y,4.6,6.4,0.85,0.16,yaw=ang+math.pi/2)
# entry porch under tower, W: extended gable eave, 2 columns, high stairs
px,py=tx-math.cos(yaw)*2.6,ty-math.sin(yaw)*2.6
gable_prism(b,px,py,3.4,3.6,5.15,6.35,axis="x",over=0.3,yaw=yaw,gable_mat="trim")
for s in (-1.35,1.35):
    x=px-math.cos(yaw)*1.35-s*sn; y=py-math.sin(yaw)*1.35+s*cs
    prism(b,x,y,0.24,2.3,5.15,mat="trim",n=8)
b.box("door",tx-math.cos(yaw)*1.72,ty-math.sin(yaw)*1.72,2.35,4.9,1.55,0.18,yaw=yaw+math.pi/2)
for i in range(5):
    x=px-math.cos(yaw)*(2.0+i*0.55); y=py-math.sin(yaw)*(2.0+i*0.55)
    b.box("stone",x,y,0,2.25-i*0.45,0.62,2.7,yaw=yaw)
b.chimney(17.0,15.5,h=9.0)
finish(b,7.1,13.85,
 ["Text: 1891 Carpenter Gothic moved 1911, 64x128ft, tan narrow siding, reddish gables/trim, concrete basement, W gable+large stained window, 10x10ft battlemented tower 44ft NW w/ porch, transept gables, 1924 wider E addition near-flat roof",
  "Photos viewed: W facade, S/W + N/W, N and E elevations; tower battlements/louvers, porch stairs, addition"],
 ["Overture heightM 11.4 vs text tower 44ft=13.4m adopted for tower; nave ridge estimated",
  "Trefoil tracery/kingpost trusses simplified to trim gables+arched stained panels; footprint E addition slab approximated over E end"],
 az=AZ,height_note="Tower 13.4m from text 44ft (+battlements 13.85); eave 7.1/ridge 11.3 est.")
