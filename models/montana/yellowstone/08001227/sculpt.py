#!/usr/bin/env python3
"""MANUAL bespoke: L and L Building (08001227), Billings, c.1893.
Read S7 pp.1-2 + Photos pp.1,3,5,7,9,11,13,15 (captions even).
Evidence: two-story two-part western commercial brick, Italianate, ~100x25ft
(30.5x7.6m), narrow main facade north to Minnesota Ave, west facade along
S 27th St, limestone basement ~1ft + sandstone base N/W, common-bond brick
painted brick-red N/W, flat TPO roof, cast-iron storefront + intermediate
cornice wrapping corner one bay south on west, repeated at south end west
(double-door secondary entry), angled recessed main entry, large plate glass
+ reeded transoms, bracketed ornamented sheet-metal main cornice N/W with
corner fluted pilasters (wrap-around), segmental-arch heads + sandstone
keystones/sills, north upper 4 windows (centre pair close, shared sill), west
ground 4 five-panel windows, west upper 1+4+close pair over secondary+1,
east/south utilitarian: infilled openings (east 8 upper+2 ground, south 3),
one south upper window remains, tall brick chimney west of south entry.
Footprint uv (u NE, v SSE long axis): u-3.85..3.85, v-15.5..15.5 = 7.7x31m,
fits text 25x100ft. Height: photo proportion vs 7.6m front -> parapet 8.6,
cornice cap 9.05; Overture ML 2.99m rejected (1-story), flagged.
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
 {'gersId':'5601c4c2-c51b-47a4-ab53-79c0f3e3c984','version':2,
  'outline':[[-108.5023834,45.7808095],[-108.50261,45.78104],[-108.502651,45.7810204],[-108.502692,45.7810008],[-108.5024654,45.7807702],[-108.502422,45.780791],[-108.5023834,45.7808095]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "08001227", "5601c4c2-c51b-47a4-ab53-79c0f3e3c984"
EU = (0.8211,0.5708); EV = (0.5708,-0.8211)
def T(u,v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
PARAPET, TOP = 8.6, 9.05
def build():
    pts,b = footprint(GERS); B = Builder(pts); g = B.g; B.c = T(0,0)
    def wall(u0,v0,u1,v1,h,mat="wall",h0=0.0,off=0.0): B.wall(T(u0,v0),T(u1,v1),h,mat,h0,off)
    def seg(u0,v0,u1,v1): return T(u0,v0),T(u1,v1)
    def win(u0,v0,u1,v1,along,w,h0,h1,**kw):
        a,bb=seg(u0,v0,u1,v1); B.rect(a,bb,along/math.hypot(u1-u0,v1-v0),w,h0,h1,**kw)
    def arch(u0,v0,u1,v1,along,w,h0,h1,**kw):
        a,bb=seg(u0,v0,u1,v1); B.arch(a,bb,along/math.hypot(u1-u0,v1-v0),w,h0,h1,**kw)
    def box(u0,u1,v0,v1,h0,h1,mat="wall"):
        c=T((u0+u1)/2,(v0+v1)/2); yaw=math.atan2(-EU[1],EU[0])
        g.box(mat,[c[0],(h0+h1)/2,-c[1]],[abs(u1-u0),h1-h0,abs(v1-v0)],yaw=yaw)
    U0,U1,V0,V1 = -3.85,3.85,-15.5,15.5
    faces = {"N":(U0,V0,U1,V0),"W":(U0,V1,U0,V0),"E":(U1,V0,U1,V1),"S":(U1,V1,U0,V1)}
    for s in faces.values():
        wall(*s,PARAPET); wall(*s,0.55,"trim",0,0.07)  # sandstone base
    box(U0+0.15,U1-0.15,V0+0.15,V1-0.15,PARAPET-0.25,PARAPET-0.12,"roof")  # flat roof
    # main bracketed sheet-metal cornice N+W: bands + modillions + corner blocks
    for name in ("N","W"):
        s=faces[name]
        wall(*s,8.18,"accent",7.92,0.20); wall(*s,PARAPET,"accent",8.18,0.34); wall(*s,TOP,"accent",PARAPET,0.20)
        L=math.hypot(s[2]-s[0],s[3]-s[1]); n=int(L/1.15)
        for i in range(n):
            win(*s,(i+0.5)*L/n,0.34,7.95,8.42,mat="trim",trim=False,mullions=0)
    for s in (faces["E"],faces["S"]): wall(*s,PARAPET,"wall",8.25,0.16)  # plain parapet cap
    for (u,v) in [(U0,V0),(U1,V0),(U0,V1)]: box(u-0.32,u+0.32,v-0.32,v+0.32,PARAPET,TOP+0.18,"trim")
    # corner fluted pilasters N/W corners (main + intermediate cornice levels)
    win(*faces["N"],0.35,0.5,0.55,7.92,mat="trim",trim=False,mullions=0)
    win(*faces["N"],7.35,0.5,0.55,7.92,mat="trim",trim=False,mullions=0)
    win(*faces["W"],30.65,0.5,0.55,7.92,mat="trim",trim=False,mullions=0)
    # intermediate cornice: north + west wrap bay + secondary bay
    wall(*faces["N"],4.48,"accent",4.14,0.24)
    wall(U0,-15.5,U0,-11.2,4.48,"accent",4.14,0.24)
    wall(U0,8.6,U0,12.4,4.48,"accent",4.14,0.24)
    def storefront(u0,v0,u1,v1,door_along=None,double=False):
        L=math.hypot(u1-u0,v1-v0)
        # glass + transom bands, cast-iron columns
        a,bb=seg(u0,v0,u1,v1)
        B.strip(a,bb,0.55,3.42,"accent",0.04); B.strip(a,bb,3.52,4.10,"accent",0.04)
        B.strip(a,bb,3.42,3.52,"trim",0.09); B.strip(a,bb,0.40,0.58,"trim",0.09)
        n=max(2,round(L/1.7))
        for i in range(n+1): win(u0,v0,u1,v1,i*L/n,0.20,0.45,4.12,mat="trim",trim=False,mullions=0)
        if door_along is not None:
            w=1.7 if double else 1.15
            win(u0,v0,u1,v1,door_along,w,0.45,3.42,mat="accent",mullions=1 if double else 0)
            win(u0,v0,u1,v1,door_along,w+0.16,3.42,3.55,mat="trim",trim=False,mullions=0)
    # north storefront, angled recessed entry approximated centred (flagged)
    storefront(U0+0.25,V0,U1-0.25,V0,door_along=3.6,double=True)
    box(-1.5,1.5,V0-0.85,V0,0,0.42,"trim")  # entry steps/platform
    # west wrap bay (one bay south) + secondary storefront south end
    storefront(U0,-15.25,U0,-11.45)
    storefront(U0,8.85,U0,12.15,door_along=1.65,double=True)
    box(U0-0.85,U0,9.7,11.3,0,0.42,"trim")
    # north upper: 4, centre pair close
    for u in (-2.6,-0.48,0.48,2.6): arch(*faces["N"],u-U0,0.95,5.25,7.45,keystone=True)
    # west ground 4 five-panel + upper 8 (1+4+pair+1)
    for v in (-8,-4,0,4):
        arch(*faces["W"],V1-v,1.05,1.35,3.70,keystone=True)
    for v in (-13.4,-8,-4,0,4,9.85,11.05,14.1):
        arch(*faces["W"],V1-v,0.95,5.25,7.45,keystone=True)
    # east utilitarian: infilled openings (brick panels w/ stone sill outline)
    for v in (-13,-9.3,-5.6,-1.9,1.9,5.6,9.3,13):
        win(*faces["E"],v-V0,1.12,5.18,7.52,mat="trim",trim=False,mullions=0)
        win(*faces["E"],v-V0,0.95,5.25,7.45,mat="wall",trim=False,mullions=0)
    for v in (10,13.5):
        win(*faces["E"],v-V0,1.12,1.28,3.77,mat="trim",trim=False,mullions=0)
        win(*faces["E"],v-V0,0.95,1.35,3.70,mat="wall",trim=False,mullions=0)
    # south rear: entry centre, remaining upper window, 3 infilled, tall chimney west
    a,bb=seg(*faces["S"]); B.door(a,bb,0.5,w=1.15,h0=0.35,h1=2.9,transom=False)
    box(-0.9,0.9,V1,V1+0.8,0,0.35,"trim")
    arch(*faces["S"],U1-0,0.95,5.25,7.45,keystone=True)
    for u,h0,h1 in [(-2.6,5.25,7.45),(2.6,5.25,7.45),(2.6,1.35,3.7)]:
        win(*faces["S"],U1-u,1.12,h0-0.07,h1+0.07,mat="trim",trim=False,mullions=0)
        win(*faces["S"],U1-u,0.95,h0,h1,mat="wall",trim=False,mullions=0)
    box(-2.65,-1.75,V1-0.1,V1+0.62,0,10.15,"wall"); box(-2.75,-1.65,V1-0.16,V1+0.72,9.9,10.15,"trim")
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"L and L Building",GERS,B,
      [0.52,0.27,0.20,1],[0.32,0.31,0.30,1],[0.14,0.16,0.18,1],PARAPET,TOP,
      "Manual bespoke from S7+Photos pp.1,3,5,7,9,11,13,15. 100x25ft brick block, wrap cast-iron storefront+intermediate cornice, bracketed sheet-metal main cornice N/W, segmental-arch keystone windows (N upper 4, W upper 8/ground 4), infilled E/S openings, south chimney. Parapet 8.6/cap 9.05 by photo proportion; Overture ML 2.99 rejected. Recessed angled entry approximated flat. No generator, no photo textures.",
      texture="brick")
