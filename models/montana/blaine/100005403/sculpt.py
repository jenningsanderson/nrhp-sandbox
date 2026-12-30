#!/usr/bin/env python3
"""MANUAL bespoke: St. Paul's Mission Church (100005403), Hays, 1898 stone
Gothic mission church (Jesuit, Fort Belknap). NPS Text/Photos PDFs return
'Unknown Asset' placeholder; sculpted from Montana's Historic Landscapes
photos (1984 snow view + summer front view, viewed) + Overture footprint.
Photo evidence: rough-cut tan stone, steep gabled nave, square central
front (west) tower protruding from gable front, paired arched belfry
openings, low pyramidal tower cap with cross, small arched tower window,
large arched transom over pale double door, wide entrance steps, one
arched window in each front wing, narrow arched nave windows, stone
chimney-turret on south flank toward rear, small pale shed addition on
north side near front. Style in NR data: Mission/Spanish Revival; photos
read Gothic - modeled as photographed. Footprint 24x11m E-W (axis ENE),
tower at irregular west end, straight east gable. Heights estimated from
photo proportion + Overture eave 5.29m: eave 5.6, ridge 9.2, tower cap
12.4, cross 13.8. Local: u west->east, v south->north, origin centre.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'875e29d8-ff0c-4876-8ae4-cfbaeb1a9393','version':2,
  'outline':[[-108.6733192,47.9767619],[-108.6736143,47.9767081],[-108.6735993,47.9766713],[-108.673644,47.9766631],[-108.6736281,47.9766241],[-108.6735834,47.9766322],[-108.6735728,47.9766063],[-108.6732778,47.9766601],[-108.6733192,47.9767619]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100005403", "875e29d8-ff0c-4876-8ae4-cfbaeb1a9393"
EU=(0.965,0.263); EV=(-0.263,0.965); ORIGIN=(0.3,0.2)
def T(u,v): return [ORIGIN[0]+u*EU[0]+v*EV[0], ORIGIN[1]+u*EU[1]+v*EV[1]]
def S(u0,v0,u1,v1): return T(u0,v0),T(u1,v1)
U0,U1,V0,V1=-11.5,12.0,-5.5,5.5; EAVE,RIDGE=5.6,9.2
def build():
    pts,b=footprint(GERS); B=Builder(pts); g=B.g
    faces={"south":S(U0,V0,U1,V0),"east":S(U1,V0,U1,V1),"north":S(U1,V1,U0,V1),"west":S(U0,V1,U0,V0)}
    for seg in faces.values():
        B.wall(seg[0],seg[1],EAVE,"wall")
        B.strip(seg[0],seg[1],0,0.7,"trim",0.06)  # stone plinth course
    # steep gable roof, ridge along u; stone gable triangles E/W
    for (a,bb,c,d) in [(T(U0-0.3,V0-0.35),T(U1+0.3,V0-0.35),T(U1+0.3,0),T(U0-0.3,0)),
                       (T(U1+0.3,V1+0.35),T(U0-0.3,V1+0.35),T(U0-0.3,0),T(U1+0.3,0))]:
        g.quad("roof",P(a,EAVE),P(bb,EAVE),P(c,RIDGE),P(d,RIDGE),u=8,v=3)
    for u in (U0,U1):
        g.triangle("wall",P(T(u,V0),EAVE),P(T(u,V1),EAVE),P(T(u,0),RIDGE))
    # west front wings: arched window each side of tower
    w=faces["west"]  # from north to south
    B.gothic(w[0],w[1],0.16,1.0,2.1,4.1)
    B.gothic(w[0],w[1],0.84,1.0,2.1,4.1)
    # east gable: small arched window (inferred, unseen)
    e=faces["east"]; B.gothic(e[0],e[1],0.5,1.0,2.4,4.4)
    # nave side windows: south 4 arched (photo), north 4 (inferred mirror)
    s=faces["south"]
    for u in (-6.5,-1.5,3.5,8.5):
        B.arch(s[0],s[1],(u-U0)/(U1-U0),1.05,1.9,4.5)
    n=faces["north"]
    for u in (-6.5,-1.5,3.5,8.5):
        B.arch(n[0],n[1],1-(u-U0)/(U1-U0),1.05,1.9,4.5)
    # ---- square west tower, protruding ----
    TU0,TU1,TV=U0-1.7,U0+2.6,2.35; TH=11.2
    tsegs={"west":S(TU0,TV,TU0,-TV),"south":S(TU0,-TV,TU1,-TV),
           "north":S(TU1,TV,TU0,TV),"east":S(TU1,-TV,TU1,TV)}
    for seg in tsegs.values():
        B.wall(seg[0],seg[1],TH,"wall")
        B.strip(seg[0],seg[1],8.9,9.15,"trim",0.10)   # belfry sill course
        B.strip(seg[0],seg[1],10.95,11.2,"trim",0.14) # cap cornice
    tw=tsegs["west"]
    # paired arched belfry openings W/S/N
    for seg in (tsegs["west"],tsegs["south"],tsegs["north"]):
        for t in (0.32,0.68):
            B.arch(seg[0],seg[1],t,0.85,9.25,10.85)
    # small arched tower window + big arched transom over pale double door
    B.arch(tw[0],tw[1],0.5,0.8,6.6,8.2)
    B.arch(tw[0],tw[1],0.5,2.1,3.35,4.75)                 # glazed fanlight
    B.rect(tw[0],tw[1],0.5,1.95,0.95,3.35,mat="trim",trim=False,mullions=1)  # pale doors
    B.steps(tw[0],tw[1],0.5,w=3.4,top=0.95,n=5)
    # low pyramidal tower cap + cross
    corners=[T(TU0-0.25,-TV-0.25),T(TU1+0.25,-TV-0.25),T(TU1+0.25,TV+0.25),T(TU0-0.25,TV+0.25)]
    apex=T((TU0+TU1)/2,0)
    for i in range(4):
        g.triangle("roof",P(corners[i],TH),P(corners[(i+1)%4],TH),P(apex,12.7))
    ax,ay=apex
    g.box("trim",[ax,13.1,-ay],[0.12,1.5,0.12])
    g.box("trim",[ax,13.35,-ay],[0.12,0.12,0.85])
    # stone chimney-turret on south flank toward rear (photo)
    for seg in [S(4.9,V0-0.95,6.3,V0-0.95),S(6.3,V0-0.95,6.3,V0+0.2),S(4.9,V0+0.2,4.9,V0-0.95)]:
        B.wall(seg[0],seg[1],8.3,"wall")
    cx,cy=T(5.6,V0-0.4); B.chimney(cx,cy,8.3,8.75,w=0.8,mat="wall")
    # small pale shed addition, north side near front (front photo left)
    for seg in [S(-11.2,V1,-8.2,V1),S(-8.2,V1,-8.2,V1+1.7),S(-8.2,V1+1.7,-11.2,V1+1.7),S(-11.2,V1+1.7,-11.2,V1)]:
        B.wall(seg[0],seg[1],2.35,"trim")
    a,bb,c,d=T(-11.3,V1+1.8),T(-8.1,V1+1.8),T(-8.1,V1-0.1),T(-11.3,V1-0.1)
    g.quad("roof",P(a,2.35),P(bb,2.35),P(c,2.75),P(d,2.75),u=2,v=1)
    sh=S(-11.2,V1+1.7,-8.2,V1+1.7); B.rect(sh[0],sh[1],0.5,0.8,1.1,1.9,mullions=0)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"St. Paul’s Mission Church",GERS,B,
        [0.62,0.52,0.40,1],[0.36,0.33,0.31,1],[0.18,0.20,0.22,1],
        5.6,13.85,"Manual bespoke from 1984/1988 photos (NPS PDFs Unknown Asset placeholder); footprint Overture 24x11m, tower west; heights photo-proportioned, eave near Overture 5.29m.",
        texture="stone")
