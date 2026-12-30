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
 {'gersId':'6f66fe8c-a4c0-48dd-ae2f-d0100e12b925','version':1,
  'outline':[[-122.6819446,45.5206474],[-122.6823056,45.5207437],[-122.6824447,45.5204855],[-122.6820848,45.5203895],[-122.6819446,45.5206474]]},
]
footprints.use(FOOTPRINTS, name='Seward Hotel')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="85000370"; AZ=35
# Evidence: Seward/Governor Hotel 1909 Knighton, 100x100ft square, 5 floors +
# black penthouse 6th hidden by parapet. East+north identical above 1st:
# greyish variegated brick, off-white glazed terra cotta, 3 symmetrical bays
# x tripartite Chicago windows + small 6/6 bath windows, engaged columns to
# 5th sill, arched 5th windows, arched parapet over end/corner bays, large
# cartouche ornaments w/ blue mosaic centre panels, terra cotta coping.
# Storefront level altered; east entrance recessed, copper/glass marquee.
# South/west/light-court: plain red brick, 2/2 sash in arched brick frames.
# Photos viewed: east + north elevations confirm rhythm, awnings, penthouse.
b=B(REF, wall=(0.62,0.55,0.48), roof=(0.30,0.28,0.26), trim=(0.88,0.85,0.78), accent=(0.20,0.32,0.55))
b.colors["brick"]=(0.52,0.30,0.24); b.colors["glass"]=(0.22,0.28,0.32); b.colors["stone"]=(0.40,0.38,0.36)
b.walls(19.6)                                   # footprint-rooted 30.5m square
# plain red-brick south(2)/west(1) overlay skins
for idx in (1,2):
    a,c=b.edges()[idx]; n,L=b.outward(a,c)
    a2=[a[0]+n[0]*0.06,a[1]+n[1]*0.06]; c2=[c[0]+n[0]*0.06,c[1]+n[1]*0.06]
    b.quad("brick",b.P(a2,0),b.P(c2,0),b.P(c2,19.6),b.P(a2,19.6))
band(b,4.15,4.65,"trim",0.16)                   # projecting belt course/sub-cornice
band(b,16.55,16.95,"trim",0.14)                 # string at 5th-floor sill/capitals
band(b,19.6,20.25,"wall",0.10)                  # parapet
band(b,20.25,20.5,"trim",0.16)                  # terra cotta coping
for idx in (3,0):                               # east + north primary facades
    a,c=b.edges()[idx]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
    panels(b,idx,5,0.4,3.9,w=3.4,doors=(2,) if idx==3 else ())  # storefronts/entrance
    for h0 in (5.4,9.4,13.4):
        panels(b,idx,6,h0,h0+2.6,w=1.55)  # indep: narrower tripartite groups vs photo         # tripartite Chicago groups
        panels(b,idx,5,h0+0.5,h0+2.1,w=0.75)    # small bath windows between
    panels(b,idx,6,17.2,19.3,w=2.0,arch=True)   # arched 5th-floor windows
    for k in range(7):                          # engaged columns + cartouches
        t=k/6; x=a[0]+(c[0]-a[0])*t+n[0]*0.18; y=a[1]+(c[1]-a[1])*t+n[1]*0.18
        b.box("trim",x,y,4.65,16.6,0.55,0.30,yaw=yaw)
        b.box("trim",x,y,16.6,17.15,0.85,0.38,yaw=yaw)      # layered capital/pendant
        big=(k%2==1)  # indep: larger blue-mosaic centre feature in each bay (k=1,3,5), smaller trim between
        b.box("accent" if big else "trim",x+n[0]*0.22,y+n[1]*0.22,19.55,21.55 if big else 20.95,1.65 if big else 1.0,0.55,yaw=yaw)
    # arched parapet humps over end bays (photo)
    for t in (0.14,0.86):
        x=a[0]+(c[0]-a[0])*t+n[0]*0.10; y=a[1]+(c[1]-a[1])*t+n[1]*0.10
        b.box("wall",x,y,20.25,21.25,8.5,0.45,yaw=yaw)  # indep: pronounced arched parapet humps
for idx in (1,2):                               # plain elevations
    for h0 in (5.4,9.4,13.4,17.2):
        panels(b,idx,7,h0,h0+2.3,w=1.05,arch=True)
    panels(b,idx,5,0.4,3.8,w=1.6)
# east marquee (copper/glass, text/photo) at entrance centre of edge 3
a,c=b.edges()[3]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mx,my=(a[0]+c[0])/2+n[0]*1.15,(a[1]+c[1])/2+n[1]*1.15
b.colors["stone"]=(0.30,0.45,0.42)
b.box("stone",mx,my,3.95,4.25,6.5,2.3,yaw=yaw)
b.box("roof",b.cx,b.cy,19.6,22.1,9,7,yaw=yaw)  # black penthouse/6th, hidden by parapet
b.flat_roof(19.6,overhang=0.05)
finish(b,20.5,22.1,
 ["Text: 1909 Knighton, 100x100ft, greyish brick + off-white terra cotta east/north, 3 bays tripartite Chicago + 6/6 bath windows, engaged columns, arched 5th, arched parapet, blue-mosaic cartouches, penthouse 6th, east marquee; south/west plain red brick arched 2/2",
  "Nomination photos viewed: east and north elevations, storefront awnings, cartouche/parapet rhythm, penthouse set back"],
 ["U-shaped upper plan/light court not in solid Overture footprint -- modelled solid, labelled",
  "Fire escape and Knighton logo ornament simplified to columns/cartouches"],
 az=AZ,height_note="Overture heightM 22.1 adopted as penthouse top; parapet coping 20.5, 5 floors+storefront from text/photos")
