#!/usr/bin/env python3
"""MANUAL bespoke: Kalispell Monumental Company (94000898), 1911, 7 First Ave E.
Read S7 + Photos pp.1,3,5,7,9,11. Evidence: one-story brick business block
covering two lots, fronts on both streets entirely glass; finish brick west
elevation, recessed every-5th-course brick to tops of display windows on
sidewalk sides, decorative corbeling below cornice, south windows slightly
arched w/ 3-course brick arch + brick sills, parapet concrete coping +
battlements w/ brick pilasters below, original storefront/commercial
glazing north+west infilled (openings intact), recessed entry, one large
north window mostly board-and-batten filled, large rear bay board-and-
batten filled w/ small door, two slightly arched rear windows. Photos:
north long facade 6 pilaster bays infilled display windows (pp.1,11),
west 3-bay storefront recessed center entry (p.9), south arched windows
+ tall chimney (p.5), east rear board-batten bay + arched windows (p.7).
Grid rotated 13.7deg: u east along north edge, v south. Rectangle
43.42 x 15.07 (north edge x east/rear edge lengths). Parapet 5.35m by photo proportion (Overture ML 4.65 low for tall storefront), battlements 5.98m.
FOOTPRINT FLAG (major): polygon has extra SW lobe (western 15.6m extends
7.6m farther south, west edge 22.7m) - west facade photo proportion is
~15m wide, matching rear edge; lobe is merged neighbour/addition south
of the south arched wall, excluded. Sculpted rectangle is evidence form."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math,sys
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from manual_lib import Builder,footprint,write_model,P
import footprints
FOOTPRINTS=[
 {'gersId':'f40cc9d4-2f8e-4bd1-8e2e-b9e65ca251b8','version':2,
  'outline':[[-114.3114706,48.1988427],[-114.3120392,48.1987499],[-114.3119659,48.1985505],[-114.3117618,48.1985838],[-114.3117864,48.1986508],[-114.3114219,48.1987103],[-114.3114706,48.1988427]]},
]
footprints.use(FOOTPRINTS)
REF,GERS="94000898","f40cc9d4-2f8e-4bd1-8e2e-b9e65ca251b8"
PAR=5.35; NW=(-21.24,4.39); EU=(0.972,0.236); EV=(0.236,-0.972); U,V=43.42,15.07
def T(u,v): return [NW[0]+u*EU[0]+v*EV[0],NW[1]+u*EU[1]+v*EV[1]]
def S(u0,v0,u1,v1): return T(u0,v0),T(u1,v1)
def build():
    pts,b=footprint(GERS); B=Builder(pts); g=B.g
    faces={"north":S(0,0,U,0),"east":S(U,0,U,V),"south":S(U,V,0,V),"west":S(0,V,0,0)}
    for name,seg in faces.items():
        B.wall(seg[0],seg[1],PAR,"wall"); B.strip(seg[0],seg[1],0,0.4,"trim",0.05)
        B.strip(seg[0],seg[1],PAR-0.18,PAR,"trim",0.10)  # concrete coping
    a,bb,c,d=T(0,0),T(U,0),T(U,V),T(0,V)
    g.quad("roof",P(a,5.08),P(bb,5.08),P(c,5.08),P(d,5.08),u=8,v=3,normal=[0,1,0])
    # corbelled cornice + dentils on street faces (north, west), plain south/east
    for name in ("north","west"):
        seg=faces[name]
        for h0,h1,off in [(4.62,4.86,0.14),(4.86,5.10,0.26)]:
            B.strip(seg[0],seg[1],h0,h1,"wall",off)
        L=U if name=="north" else V; n=int(L/0.85)
        for i in range(n): B.rect(seg[0],seg[1],(i+0.5)/n,0.42,4.86,5.10,mat="wall",trim=False,mullions=0)
    for name in ("south","east"):
        seg=faces[name]; B.strip(seg[0],seg[1],4.82,5.12,"wall",0.15)
    # pilasters + battlement caps: north 7 (6 bays), west 4 (3 bays), corners shared
    def pilaster(seg,t):
        B.rect(seg[0],seg[1],t,0.85,0.4,5.10,mat="wall",trim=False,mullions=0)
        B.rect(seg[0],seg[1],t,1.0,PAR,5.85,mat="wall",trim=False,mullions=0)
        B.rect(seg[0],seg[1],t,1.12,5.85,5.98,mat="trim",trim=False,mullions=0)
    for i in range(7): pilaster(faces["north"],i/6)
    for i in range(4): pilaster(faces["west"],1-i/3)
    for i in range(1,6): pilaster(faces["south"],i/6)
    # north: 6 infilled display bays, dark transom band, entry bay 2, board-batten bay 5
    n=faces["north"]
    for i in range(6):
        t=(i+0.5)/6
        if i==4:  # board-and-batten filled large window (text)
            B.rect(n[0],n[1],t,5.0,0.55,4.45,mat="accent",trim=False,mullions=6); continue
        if i==1:  # entry bay: glazing only above door
            B.rect(n[0],n[1],t,5.4,3.15,4.50,mat="accent",trim=False,mullions=3); continue
        B.rect(n[0],n[1],t,5.4,0.55,3.05,mat="trim",mullions=2)      # infill panel
        B.rect(n[0],n[1],t,5.4,3.12,4.50,mat="accent",trim=False,mullions=3)  # glazing band
    B.door(n[0],n[1],1.5/6,w=1.5,h0=0.05,h1=3.0,double=True,transom=False)
    # west: 3 storefront bays, recessed center entry, blank sign panel (no lettering)
    w=faces["west"]  # runs south->north; t=0.5 center
    for t in (1/6,5/6):
        B.rect(w[0],w[1],t,3.7,0.45,4.15,mullions=2)
    B.rect(w[0],w[1],0.5,3.7,3.25,4.15,mullions=2)
    B.door(w[0],w[1],0.5,w=1.8,h0=0.05,h1=3.15,double=True,transom=False)
    B.rect(w[0],w[1],0.5,4.4,4.22,4.60,mat="trim",trim=False,mullions=0)
    # south: slightly arched windows (6) w/ brick sills
    s=faces["south"]  # east->west
    for i in range(6): B.arch(s[0],s[1],(i+0.5)/6,1.25,1.25,3.95)
    # east rear: large board-and-batten bay + small door, arched windows each side, blank sign
    e=faces["east"]
    B.rect(e[0],e[1],0.5,7.2,0.05,4.35,mat="accent",trim=False,mullions=7)
    B.door(e[0],e[1],0.42,w=0.95,h0=0.05,h1=2.25,transom=False)
    for t in (0.10,0.90): B.arch(e[0],e[1],t,1.2,1.6,3.95)
    B.rect(e[0],e[1],0.88,3.4,4.55,5.05,mat="trim",trim=False,mullions=0)
    # tall chimney near west end of south roof edge (photo p.5)
    cpt=T(9.5,V-1.3); yaw=math.atan2(-EU[1],EU[0])
    g.box("wall",[cpt[0],6.1,-cpt[1]],[0.95,3.6,0.95],yaw=yaw)
    g.box("trim",[cpt[0],7.95,-cpt[1]],[1.15,0.22,1.15],yaw=yaw)
    for u in (20,33):  # small roof vents (p.7)
        cpt=T(u,3); g.cylinder("accent",[cpt[0],5.08,-cpt[1]],0.16,0.75,segments=8)
    return B
if __name__=="__main__":
    B=build(); write_model(REF,"Kalispell Monumental Company",GERS,B,
      [0.60,0.40,0.31,1],[0.32,0.31,0.30,1],[0.20,0.19,0.18,1],PAR,5.98,
      "Manual bespoke from S7+Photos pp.1,3,5,7,9,11 viewed. One-story brick block 43.4x15.1m, parapet 5.35 by photo proportion (Overture ML 4.65 low)/battlements 5.98, corbelled cornice, pilasters, north 6 infilled display bays, west 3-bay storefront recessed entry, south arched windows, east board-and-batten rear bay, tall chimney. SW footprint lobe merged neighbour excluded - flagged. No generator, no photo textures, sign panels blank.",texture="brick")
