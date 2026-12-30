#!/usr/bin/env python3
"""MANUAL bespoke: Chivers Memorial Church (87001272), Lodge Grass, 1927-28.
Read S7 + Photo p.1 (caption p.2 'looking northeast'). Evidence: gable-ended
wood frame church with central bell tower over entry vestibule, council lodge,
Sunday-school room, parsonage all under one roof; oriented west, church
projects from main body; intersecting gable roof, church northeast, lodge
center, parsonage south, Sunday school projecting east (rear); beveled siding,
metal corner coverings, water table over concrete foundation; parsonage 6/6,
lodge 9/9, church stained-glass double-hung; stained transoms 'Chivers
Memorial'/'Council Lodge' over entries. Photo: white siding, dark shingle
roofs, tower+steep spire at west/entry end of church (left), church south wall
4 tall windows, lodge/parsonage block right with west gable, big south roof
slope + wide shed dormer, south windows/doors with small awnings.
Footprint OSM polygon 40.9x37.8m diagonal complex outline; massing below is
axis-aligned approximation inside it (flagged) - church NW, lodge centre,
parsonage SE big block, Sunday school east rear. Church eave 4.6m = Overture
height; spire total 11.6m = manifest total. Plan x=east y=north, front west/south."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'57d59d66-d31d-4a03-9db7-dfd9509ba3df','version':2,
  'outline':[[-107.361669,45.314315],[-107.362113,45.314248],[-107.362086,45.314158],[-107.361922,45.314183],[-107.361859,45.313973],[-107.361704,45.313996],[-107.361729,45.314079],[-107.361591,45.3141],[-107.36161,45.314161],[-107.361741,45.314142],[-107.361766,45.314225],[-107.361648,45.314242],[-107.361669,45.314315]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87001272", "57d59d66-d31d-4a03-9db7-dfd9509ba3df"
EAVE, TOTAL = 4.6, 11.6
def build():
    pts,_ = footprint(GERS); B = Builder(pts); g = B.g
    def walls(x0,x1,y0,y1,h,mat="wall",h0=0.0):
        B.c=((x0+x1)/2,(y0+y1)/2)
        for a,b in [([x0,y0],[x1,y0]),([x1,y0],[x1,y1]),([x1,y1],[x0,y1]),([x0,y1],[x0,y0])]:
            B.wall(a,b,h,mat,h0,0.0)
        # water table strip
        if h0==0.0:
            for a,b in [([x0,y0],[x1,y0]),([x1,y0],[x1,y1]),([x1,y1],[x0,y1]),([x0,y1],[x0,y0])]:
                B.strip(a,b,0.0,0.5,"trim",0.07)
        return B.c
    # --- church block NW, ridge E-W, west entry vestibule + tower
    cC = walls(-19.0,-3.0,1.0,10.0,EAVE)
    B.gable(-19.0,-3.0,1.0,10.0,EAVE,7.6,axis="x",over=0.4)
    # vestibule projecting west under tower
    walls(-21.2,-19.0,3.4,7.6,3.4)
    B.c=(-20.1,5.5)
    B.door([-21.2,3.4],[-21.2,7.6],0.5,w=1.5,h0=0.2,h1=2.5,double=True,transom=True)
    B.steps([-21.2,3.4],[-21.2,7.6],0.5,w=2.2,top=0.25,n=2)
    # tower shaft over vestibule, belfry, steep spire
    walls(-20.9,-19.3,4.0,7.0,8.6)
    B.c=(-20.1,5.5)
    for a,b in [([-20.9,4.0],[-20.9,7.0]),([-20.9,4.0],[-19.3,4.0]),([-19.3,7.0],[-20.9,7.0])]:
        B.rect(a,b,0.5,0.85,6.9,8.35,mullions=1)      # belfry openings
    B.rect([-20.9,4.0],[-20.9,7.0],0.5,0.6,4.6,6.1,mullions=0)  # tower window west
    # spire: 4 triangles to apex (dark roof), small finial
    cx,cy=-20.1,5.5
    corners=[[-21.15,3.75],[-19.05,3.75],[-19.05,7.25],[-21.15,7.25]]
    for i in range(4):
        g.triangle("roof",P(corners[i],8.6),P(corners[(i+1)%4],8.6),P([cx,cy],TOTAL))
    g.box("accent",[cx,TOTAL+0.18,-cy],[0.09,0.45,0.09])
    # church stained windows: south 4 tall (photo), north 4 inferred, east gable 1
    B.c=cC
    for t in (0.13,0.32,0.51,0.70):
        B.rect([-19.0,1.0],[-3.0,1.0],t,1.05,1.5,3.9,mullions=1)
        B.rect([-3.0,10.0],[-19.0,10.0],t,1.05,1.5,3.9,mullions=1)
    # --- council lodge centre, ridge N-S intersecting
    cL = walls(-5.0,3.0,-5.0,7.0,4.2)
    B.gable(-5.0,3.0,-5.0,7.0,4.2,6.9,axis="y",over=0.4)
    B.c=cL
    B.door([-5.0,-1.0],[-5.0,3.0],0.5,w=1.4,h0=0.2,h1=2.5,double=True,transom=True)
    for t in (0.18,0.82):
        B.rect([-5.0,-5.0],[-5.0,7.0],t,1.1,1.4,3.4,mullions=2)   # 9/9 lodge
    # --- parsonage SE big block, ridge E-W, west gable + shed dormer south (photo)
    cP = walls(-2.5,16.0,-15.0,-4.0,3.6)
    B.gable(-2.5,16.0,-15.0,-4.0,3.6,7.3,axis="x",over=0.45)
    # shed dormer on south slope
    walls(6.0,12.5,-14.3,-11.4,5.35)
    B.c=(9.25,-12.3)
    g.quad("roof",P([5.8,-14.55],5.35),P([12.7,-14.55],5.35),P([12.7,-10.6],6.3),P([5.8,-10.6],6.3),u=3,v=1)
    for t in (0.22,0.5,0.78):
        B.rect([6.0,-14.3],[12.5,-14.3],t,1.25,4.05,5.15,mullions=1)
    B.c=cP
    # south parsonage windows 6/6 + door with awning (photo right)
    for t in (0.10,0.28,0.62,0.86):
        B.rect([-2.5,-15.0],[16.0,-15.0],t,1.0,1.15,2.65,mullions=1)
    B.door([-2.5,-15.0],[16.0,-15.0],0.46,w=1.05,h0=0.2,h1=2.45,transom=False)
    for t in (0.62,0.86):  # small window awnings in photo
        x=-2.5+18.5*t
        g.quad("roof",P([x-0.75,-15.05],2.95),P([x+0.75,-15.05],2.95),P([x+0.75,-15.75],2.7),P([x-0.75,-15.75],2.7),u=1,v=1)
    # west gable: upper window + paired ground windows (photo centre)
    B.rect([-2.5,-4.0],[-2.5,-15.0],0.5,1.0,4.3,5.7,mullions=1)
    for t in (0.38,0.62):
        B.rect([-2.5,-4.0],[-2.5,-15.0],t,0.95,1.15,2.65,mullions=1)
    # north/east parsonage windows inferred
    for t in (0.2,0.45,0.7,0.9):
        B.rect([16.0,-4.0],[-2.5,-4.0],t,1.0,1.15,2.65,mullions=1)
    B.chimney(9.0,-9.5,6.4,8.0,w=0.6,mat="trim")
    # --- Sunday school east rear projection, lower
    cS = walls(5.0,17.5,-3.5,4.5,3.3)
    B.gable(5.0,17.5,-3.5,4.5,3.3,5.5,axis="x",over=0.4)
    B.c=cS
    for t in (0.2,0.45,0.7,0.9):
        B.rect([5.0,-3.5],[17.5,-3.5],t,1.0,1.2,2.7,mullions=1)
        B.rect([17.5,4.5],[5.0,4.5],t,1.0,1.2,2.7,mullions=1)
    B.door([17.5,-3.5],[17.5,4.5],0.5,w=1.05,h0=0.2,h1=2.4,transom=False)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Chivers Memorial Church",GERS,B,[0.97,0.95,0.90,1],[0.30,0.29,0.28,1],
      [0.20,0.26,0.34,1],EAVE,TOTAL,
      "Manual bespoke from S7+Photo p.1 viewed (looking northeast). White beveled siding, church+west bell tower/spire 11.6m, lodge centre, parsonage SE with south shed dormer, Sunday school east rear, intersecting gables, stained church windows, water table. Axis-aligned massing inside diagonal OSM complex footprint (flagged). No generator, no photo textures.",
      texture="clapboard")
