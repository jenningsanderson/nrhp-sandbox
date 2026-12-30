#!/usr/bin/env python3
"""MANUAL bespoke: Lavina State Bank (07001293), 1908, 1938 west addition.
Read S7 exterior description + Photos pp.1,3,5 (captions 2,4,6; view SW,
view NE, north entry detail). Evidence: 2-story wood frame, narrow clapboard
creamy tan, darker tan cornerboards/trim/sashes, flat roof sloping east(front)
to west(rear), narrow milled cornice, tall narrow brick chimney near SE
corner, concrete foundation. East: door north side w/ plate-glass light +
large transom, 2 concrete steps, large display window south w/ transom,
2 one-over-one upper windows. North (First Ave): long 1908 east bay + smaller
1938 west bay divided by vertical member; secondary door west end w/ infilled
transom, sign window east of it, display window east end, 3 upper windows
(2 east bay, 1 west bay). South: 5 windows (ground small fixed off-centre +
one-over-one west; upper 2 east + 1 west), divider member. West rear: no
fenestration. Footprint ML rectangle 16.3(E-W) x 7.9(N-S)m fits text/photo;
Overture height 4.26m rejected (2 tall stories, photo proportion) -> eave
6.9m, roof 7.0m, chimney 8.5m. Lettering omitted (blank sign panel)."""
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
 {'gersId':'0789a0cf-cac5-4038-82d1-bbba8975b407','version':4,
  'outline':[[-108.938365,46.294506],[-108.9383633,46.2944345],[-108.9381514,46.2944369],[-108.9381532,46.2945084],[-108.938365,46.294506]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "07001293", "0789a0cf-cac5-4038-82d1-bbba8975b407"
EU=(0.99987,0.01595); EV=(-0.01772,0.99984)  # footprint south/east edge dirs
def T(u,v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0,v0,u1,v1): return T(u0,v0),T(u1,v1)
U,V,EAVE=8.15,3.95,6.9
def build():
    pts,b=footprint(GERS)
    B=Builder([T(-U,-V),T(U,-V),T(U,V),T(-U,V)]); g=B.g
    faces={"east":S(U,-V,U,V),"north":S(U,V,-U,V),"south":S(-U,-V,U,-V),"west":S(-U,V,-U,-V)}
    def panel(seg,t,w,h0,h1,mat,off=0.08):
        B.poly(seg[0],seg[1],t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
    for name,seg in faces.items():
        B.wall(seg[0],seg[1],EAVE,"wall")
        B.strip(seg[0],seg[1],0,0.45,"trim",0.07)          # concrete foundation
        B.strip(seg[0],seg[1],6.52,6.78,"wall",0.16)       # milled cornice
        B.strip(seg[0],seg[1],6.78,EAVE,"trim",0.10)
        for t in (0.012,0.988):                            # cornerboards
            panel(seg,t,0.30,0.45,6.52,"trim",0.06)
    # flat roof sloping down east->west, inset behind cornice
    g.quad("roof",P(T(U-0.1,-V+0.1),7.0),P(T(U-0.1,V-0.1),7.0),
           P(T(-U+0.1,V-0.1),6.72),P(T(-U+0.1,-V+0.1),6.72),u=6,v=3,normal=[0,1,0])
    # 1938 addition divider members north/south at u=-2.6
    panel(faces["north"],(U+2.6)/(2*U),0.24,0.45,6.52,"trim",0.07)
    panel(faces["south"],(U-2.6)/(2*U),0.24,0.45,6.52,"trim",0.07)
    def display(seg,t,w=2.3):
        B.rect(seg[0],seg[1],t,w,0.75,3.05,mullions=0)
        B.rect(seg[0],seg[1],t,w,3.18,3.85,mullions=0)     # transom light
    def upper(seg,t): B.rect(seg[0],seg[1],t,0.95,4.22,6.18,mullions=0)
    e=faces["east"]  # t south->north: display south, door north
    display(e,0.30); upper(e,0.28); upper(e,0.72)
    B.door(e[0],e[1],0.76,w=1.05,h0=0.28,h1=2.95,transom=True)
    B.steps(e[0],e[1],0.76,w=1.7,top=0.28,n=2)
    n=faces["north"]  # t east->west
    display(n,0.10); upper(n,0.16); upper(n,0.42); upper(n,0.80)
    B.rect(n[0],n[1],0.86,1.15,1.15,2.75,mullions=0)       # sign window lower sash
    panel(n,0.86,1.15,2.88,3.75,"trim",0.08)               # blank lodge sign panel
    B.door(n[0],n[1],0.94,w=1.0,h0=0.22,h1=2.85,transom=False)
    panel(n,0.94,1.0,2.95,3.7,"wall",0.08)                # infilled transom
    B.steps(n[0],n[1],0.94,w=1.5,top=0.22,n=2)
    s=faces["south"]  # t west->east
    B.rect(s[0],s[1],0.16,0.95,1.25,2.95,mullions=0)
    B.rect(s[0],s[1],0.60,0.80,1.55,2.75,mullions=0)       # small fixed
    upper(s,0.20); upper(s,0.64); upper(s,0.86)
    # west rear blank (text) - no openings
    # tall narrow brick chimney near SE corner
    c=T(7.15,-2.95); yaw=math.atan2(-EU[1],EU[0])
    g.box("accent",[c[0],7.55,-c[1]],[0.68,2.1,0.68],yaw=yaw)
    g.box("trim",[c[0],8.55,-c[1]],[0.84,0.14,0.84],yaw=yaw)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Lavina State Bank",GERS,B,
      [0.90,0.82,0.66,1],[0.38,0.36,0.34,1],[0.30,0.20,0.14,1],EAVE,8.5,
      "Manual bespoke from S7+Photos pp.1,3,5 viewed. Creamy-tan clapboard 2-story, flat roof sloping E-W, milled cornice, brick chimney SE (total 8.5m, roof 7.0m), 1938 west-bay divider, east display+door, north display/sign/door, south 5 windows, west blank. Footprint 16.3x7.9m fits; Overture 4.26m height rejected for 2 tall stories (eave 6.9m photo proportion). No generator, no photo textures, lettering omitted.",
      texture="clapboard")
