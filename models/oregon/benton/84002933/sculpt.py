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
 {'gersId':'ae4a36f8-b2bf-4fbb-a1f9-57d7948bb922','version':1,
  'outline':[[-123.2598709,44.5637596],[-123.2598593,44.5637567],[-123.2598518,44.5637547],[-123.2598469,44.5637643],[-123.2594872,44.5636713],[-123.2593817,44.5638785],[-123.2597605,44.5639764],[-123.2598709,44.5637596]]},
]
footprints.use(FOOTPRINTS, name='Julian Hotel')
from _oregon_helpers import panels
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF="84002933"; AZ=150
# Evidence: Text S7 read - Julian Hotel (1910-11 remodel of 1892 Corvallis Hotel,
# octagonal tower REMOVED), 4-story double-brick rectangle 76.5x100ft, Georgian/
# Colonial, W Second St + N Monroe principal facades, ground commercial w/ large
# windows + center hotel entry + marquee/canopy, white-brick banding (4 courses
# above ground, 3 below 2nd windows, 2 below 4th), upper 8 windows/story/facade
# (W: two center pairs + 4 separated; N: equidistant) 1/1 sash w/ white voussoirs/
# lintels/keystones, white quoins at 3 street corners, metal bracketed cornice
# (W extant, N removed 1970s), E rear 9 windows/story arched + service doors +
# fire escape + 2 chimneys, S upper-2-stories only (Majestic Theatre adj.) 7/floor.
# Photos viewed: 1903 tower era (not modeled), 1912 + 1983 N/W, W, N, E elevations.
# Footprint rotated rect edges: e6 W 25.5m, e5 N 31.9m, e4 E 24.4m, e3 S 30.3m.
b=B(REF, wall=(0.52,0.28,0.21), roof=(0.33,0.30,0.28), trim=(0.90,0.86,0.78), accent=(0.42,0.22,0.17))
b.colors["dark"]=(0.20,0.19,0.18)
b.walls(13.55); b.flat_roof(13.55,overhang=0.15)
band(b,13.55,13.95,"accent",0.10)                  # parapet
band(b,4.25,4.62,"trim",0.09)                      # white brick courses above ground
band(b,10.55,10.85,"trim",0.08)                    # 2 courses below 4th windows
band(b,5.02,5.32,"trim",0.08)                      # INDEP REVIEW: 3 white courses below 2nd windows (text) - was missing
# metal cornice W only (e6), bracket hint
a,c=b.edges()[6]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mx,my=(a[0]+c[0])/2+n[0]*0.55,(a[1]+c[1])/2+n[1]*0.55
b.box("trim",mx,my,13.35,13.95,L*0.98,1.15,yaw=yaw)  # projecting bracketed cornice (photo)
# white quoins, street corners (NW, SW, NE pts indices 6? use pts 6,0,5 approx)
for (x,y) in [b.pts[6],b.pts[0],b.pts[5]]:
    for k in range(11): b.box("trim",x,y,4.7+k*0.82,5.25+k*0.82,0.66,0.66)
# ground storefronts W/N + center W hotel entry + canopy
panels(b,6,5,0.45,3.85,w=2.6,doors=(2,))
# INDEPENDENT REVIEW fix: N ground is 4 large windows + doors (text/photo p.9),
# not 6 full storefronts; W canopy is FULL-LENGTH later form (text/photo p.7)
panels(b,5,4,0.70,3.40,w=2.3,ts=[0.16,0.36,0.56,0.76])
panels(b,5,1,0.05,3.10,w=1.2,doors=(0,),ts=[0.91])
b.box("dark",mx+n[0]*0.45,my+n[1]*0.45,3.95,4.12,L*0.96,2.1,yaw=yaw)   # full-length W canopy
# upper floors: W 8 (center pairs), N 8 equidistant, E 9 arched, S 7 on top 2 floors
wts=[0.10,0.22,0.40,0.47,0.53,0.60,0.78,0.90]
for f in range(3):
    h0=5.35+f*3.05; h1=h0+1.85
    panels(b,6,8,h0,h1,w=1.05,ts=wts)
    panels(b,5,8,h0,h1,w=1.05)
    panels(b,4,9,h0,h1,w=1.0,arch=True)
    if f>=1: panels(b,3,7,h0,h1,w=1.05,arch=True)
# E rear service doors
panels(b,4,3,0.05,2.6,w=1.2,doors=(0,1,2),ts=[0.18,0.5,0.82])
# chimneys (main + smaller, E side roof) + fire escapes N/E platforms
b.box("accent",b.cx+7,b.cy+2,13.4,15.3,1.1,1.1); b.box("accent",b.cx+10,b.cy-3,13.4,14.7,0.8,0.8)
for idx in (5,4):
    a,c=b.edges()[idx]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
    for f in range(3):
        x=a[0]+(c[0]-a[0])*0.82+n[0]*0.65; y=a[1]+(c[1]-a[1])*0.82+n[1]*0.65
        b.box("dark",x,y,4.9+f*3.05,5.02+f*3.05,2.6,1.25,yaw=yaw)
finish(b,13.55,15.3,
 ["Text: 4-story red-brick 76.5x100ft Georgian/Colonial remodel (tower removed), W/N principal facades, ground commercial+center entry, white-brick banding/quoins/voussoirs, 8 upper windows/story W+N, E 9 arched, S 7 on upper 2 floors, W metal cornice (N removed), chimneys/fire escapes",
  "Photos viewed: 1912/1983 N+W, W, N, E elevations confirm rhythm, quoins, storefronts, flat parapet; 1903 tower photo is pre-remodel, not modeled"],
 ["Canopy shown full-length (later form, independent review); painted S wall sign omitted; voussoir/keystone detail simplified to white trim",
  "Height from 4 stories in text/photos; Overture floors=4, no heightM"],
 az=AZ, height_note="4 stories (ground 4.25 + 3x3.05 + parapet/cornice); chimney top 15.3")
