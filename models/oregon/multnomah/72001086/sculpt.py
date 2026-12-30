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
 {'gersId':'f416516a-9645-4ab7-9176-f05d8852b289','version':1,
  'outline':[[-122.6856648,45.5150214],[-122.6855544,45.5149936],[-122.685551,45.5150002],[-122.6855392,45.5149973],[-122.6855285,45.5150183],[-122.6855403,45.5150212],[-122.6855362,45.5150292],[-122.6855076,45.515022],[-122.6854629,45.5151093],[-122.6854883,45.5151157],[-122.6854591,45.5151727],[-122.6854499,45.5151704],[-122.6854175,45.5152336],[-122.6854815,45.5152497],[-122.6854711,45.51527],[-122.6854913,45.5152983],[-122.6855487,45.5153127],[-122.6855888,45.5152996],[-122.6855984,45.5152809],[-122.6856653,45.5152977],[-122.6856967,45.5152364],[-122.6856664,45.5152288],[-122.6856955,45.515172],[-122.6857246,45.5151793],[-122.6857687,45.5150932],[-122.6857596,45.515091],[-122.6857697,45.5150712],[-122.6857816,45.5150674],[-122.6857862,45.5150588],[-122.6857808,45.5150505],[-122.6857685,45.5150473],[-122.6857568,45.5150511],[-122.6857292,45.5150441],[-122.6857322,45.5150383],[-122.6857444,45.5150145],[-122.6857557,45.5149924],[-122.6856883,45.5149755],[-122.6856774,45.5149969],[-122.6856648,45.5150214]]},
]
footprints.use(FOOTPRINTS, name='Calvary Presbyterian Church')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="72001086"; AZ=200
# Text+photos: 1882-83 High Victorian Gothic wooden church, board-and-batten,
# 75x112ft on full basement, buttresses, pointed-arch openings/tracery,
# louvered belfry tower+spire SW corner marking vestibule entry, steep dark
# roofs, white walls, transept gables, small chimney/finials in photos.
b=B(REF, wall=(0.88,0.86,0.80), roof=(0.16,0.15,0.16), trim=(0.95,0.94,0.90), accent=(0.35,0.30,0.26))
b.colors["stone"]=(0.55,0.52,0.48); b.colors["glass"]=(0.30,0.42,0.48)
b.walls(1.3,mat="stone")
b.walls(6.3,1.3,mat="wall")
yaw=math.radians(70)  # long axis NNE (footprint edges 7/23)
gable_prism(b,0.5,3.0,33,17.5,6.3,11.6,axis="x",over=0.45,yaw=yaw)
# transept cross-gable (west/east gables in photos), centred slightly S
gable_prism(b,-1.0,-1.0,17,9,6.3,10.2,axis="y",over=0.4,yaw=yaw)
# pointed windows on long W (19,21,23) and E (7,9,11) walls + S front 0
for idx in (19,21,23,7,9,11):
    panels(b,idx,2,2.1,5.5,w=1.25,arch=True)
panels(b,0,3,2.1,5.5,w=1.3,arch=True)
panels(b,35,2,2.1,5.0,w=1.1,arch=True)
# buttresses along W/E walls
for idx in (23,21,7,11):
    a,c=b.edges()[idx]; n,L=b.outward(a,c); ey=math.atan2(c[1]-a[1],c[0]-a[0])
    for t in (0.08,0.5,0.92):
        x=a[0]+(c[0]-a[0])*t+n[0]*0.35; y=a[1]+(c[1]-a[1])*t+n[1]*0.35
        b.box("wall",x,y,0,4.6,0.85,0.8,yaw=ey)
        b.box("trim",x+n[0]*0.1,y+n[1]*0.1,4.6,5.35,0.95,0.9,yaw=ey)
# SW belfry tower + spire (footprint SW corner ~(-9.5,-11.5))
tx,ty=-9.3,-11.3
b.box("wall",tx,ty,0,12.6,4.6,4.6,yaw=yaw)
b.box("trim",tx,ty,9.6,10.0,5.0,5.0,yaw=yaw)
b.box("trim",tx,ty,12.6,13.05,5.1,5.1,yaw=yaw)
for dx,dy in [(-2.2,-2.2),(2.2,-2.2),(2.2,2.2),(-2.2,2.2)]:  # pinnacles
    cs,sn=math.cos(yaw),math.sin(yaw)
    x=tx+dx*cs-dy*sn; y=ty+dx*sn+dy*cs
    b.box("wall",x,y,12.6,14.1,0.55,0.55,yaw=yaw)
    cone(b,x,y,0.48,14.1,15.3,mat="roof",n=4,phase=yaw+math.pi/4)
cone(b,tx,ty,3.35,13.05,23.5,mat="roof",n=4,phase=yaw+math.pi/4)  # spire
cone(b,tx,ty,0.28,23.5,24.6,mat="accent",n=6)                      # finial
# louvered belfry openings W+S faces of tower, entry door below
for ang in (yaw+math.pi, yaw-math.pi/2):
    x=tx+math.cos(ang)*2.38; y=ty+math.sin(ang)*2.38
    b.box("accent",x,y,10.15,12.35,1.15,0.16,yaw=ang+math.pi/2)
    b.box("glass",x,y,6.8,9.3,1.05,0.16,yaw=ang+math.pi/2)
x=tx+math.cos(yaw+math.pi)*2.38; y=ty+math.sin(yaw+math.pi)*2.38
b.box("door",x,y,0.05,3.1,1.5,0.18,yaw=yaw+math.pi/2)
# INDEPENDENT REVIEW fix: tall pointed-arch transept windows (photo landmark,
# was blank gable + rectangular side windows) and pointed belfry louvers.
def pointed(x,y,yaw,w,h0,h1,mat="glass"):
    b.box("trim",x,y,h0-0.1,h1+0.1,w+0.24,0.16,yaw=yaw)
    b.box(mat,x,y,h0,h1,w,0.18,yaw=yaw)
    for i,(ww,hh) in enumerate([(0.72,0.55),(0.42,0.5),(0.16,0.45)]):
        z=h1+i*0.5
        b.box("trim",x,y,z,z+hh+0.08,w*ww+0.18,0.16,yaw=yaw)
        b.box(mat,x,y,z,z+hh,w*ww,0.18,yaw=yaw)
cs,sn=math.cos(yaw),math.sin(yaw)
for sgn in (-1,1):  # transept gable ends, local ( -1, -1+-8 ) rotated by yaw
    lx,ly=-1.0,-1.0+sgn*8.05
    x=lx*cs-ly*sn; y=lx*sn+ly*cs
    # gable_prism rotates about its own centre; recompute properly:
    cx0,cy0=-1.0,-1.0; dx,dy=0,sgn*8.05
    x=cx0+dx*cs-dy*sn; y=cy0+dx*sn+dy*cs
    pointed(x,y,yaw,1.7,2.0,5.6)
for ang in (yaw+math.pi,yaw-math.pi/2,yaw,yaw+math.pi/2):
    x=tx+math.cos(ang)*2.42; y=ty+math.sin(ang)*2.42
    pointed(x,y,ang+math.pi/2,1.15,10.15,11.9,mat="accent")
b.chimney(2.0,10.0,h=12.4)
finish(b,6.3,24.6,
 ["Text: 1882-83 High Victorian Gothic wood church, board-and-batten, 75x112ft, full basement, buttresses, pointed-arch tracery, louvered belfry tower+spire SW corner at vestibule",
  "Photos viewed: W/SW elevations, white walls, near-black steep roofs+spire, transept gable w/ tall pointed window, tower pinnacles"],
 ["Overture heightM 19.2 below photo spire proportion; spire to 23.5 estimated from photos (labelled), eave/ridge estimated",
  "Tracery/board-and-batten simplified; porte-cochere (removed, to be replaced per text) omitted"],
 az=AZ,height_note="Eave 6.3/ridge 11.6 est.; spire 23.5 from photo proportion vs Overture 19.2")
