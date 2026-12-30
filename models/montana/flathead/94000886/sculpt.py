#!/usr/bin/env python3
"""MANUAL bespoke model: Edward Gay House, Kalispell (94000886), 1907 Craftsman.
Read Section 7 + Photos PDF pp.1,3,5,7,9,11 (captions 2,4,6,8,10,12).
Evidence: wide eaves, exposed rafter tails w/ decorative notches, leaded-glass
windows, recessed front (east) porch w/ large fluted square supports (north
end enclosed), bay window on south, hipped dormers, clapboard first floor /
wood shingles above, high concrete full basement (6ft above lot), composition
shingle roof, deck w/ lattice added north+west, cast-iron fence (not modeled),
flat-roof garage NW noncontributing (not modeled).
Photos: p.1 E front (hip roof, big front hipped dormer paired windows, dark
shingle band, porch door left + triple leaded window right, high basement,
steps), p.9 porch close (lattice screens), p.5 SW (south bay, south dormer,
basement windows, lattice deck west), p.3 NE.
Footprint: Overture rotated rectangle 18.05 (E-W) x 11.2m, east front;
height 5.84m eave / manifest total 8.41m adopted. No generator/photo texture."""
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
 {'gersId':'44556bbd-9f5d-41d2-b32e-b503a93ce15a','version':2,
  'outline':[[-114.3207063,48.1947728],[-114.3204671,48.1948025],[-114.3204947,48.1949022],[-114.3207339,48.1948735],[-114.3207063,48.1947728]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "94000886", "44556bbd-9f5d-41d2-b32e-b503a93ce15a"
EAVE, RIDGE, BASE = 5.84, 8.41, 1.83   # BASE = 6ft concrete basement above lot

def build():
    pts, _ = footprint(GERS)   # 0 SW, 1 SE, 2 NE, 3 NW (rotated rect)
    B = Builder(pts); g = B.g
    def pt(u, v):  # u west->east, v south->north, bilinear on footprint
        s = [pts[0][i]+(pts[1][i]-pts[0][i])*u for i in range(2)]
        n = [pts[3][i]+(pts[2][i]-pts[3][i])*u for i in range(2)]
        return [s[i]+(n[i]-s[i])*v for i in range(2)]
    def face(u0,v0,u1,v1): return pt(u0,v0), pt(u1,v1)
    # walls: concrete basement, clapboard 1st floor, dark shingle band above
    # (shingle band = accent material; wall texture clapboard below)
    edges = [(0,0,1,0),(1,0,1,1),(1,1,0,1),(0,1,0,0)]
    for (u0,v0,u1,v1) in edges:
        a,b = face(u0,v0,u1,v1)
        B.wall(a,b,BASE,"roof",0,0.04)                 # concrete basement
        B.wall(a,b,4.55,"wall",BASE,0)
        B.wall(a,b,EAVE,"accent",4.55,0.02)            # wood-shingle upper band
        B.strip(a,b,BASE-0.09,BASE+0.09,"trim",0.09)   # water table
    # wide hip roof with big overhang over rotated rectangle + short ridge
    def exp(u,v,d):  # expand outward from centre in uv (approx metres/18, /11)
        return pt(u+(u-0.5)*2*d/18.0, v+(v-0.5)*2*d/11.2)
    c = [exp(0,0,0.85),exp(1,0,0.85),exp(1,1,0.85),exp(0,1,0.85)]
    r0, r1 = pt(0.30,0.5), pt(0.72,0.5)
    B.roof_quad("roof",(c[0],EAVE),(c[1],EAVE),(r1,RIDGE),(r0,RIDGE))
    B.roof_quad("roof",(c[2],EAVE),(c[3],EAVE),(r0,RIDGE),(r1,RIDGE))
    g.triangle("roof",P(c[1],EAVE),P(c[2],EAVE),P(r1,RIDGE))
    g.triangle("roof",P(c[3],EAVE),P(c[0],EAVE),P(r0,RIDGE))
    # exposed rafter tails under eaves (notched look: small dark boxes)
    for (u0,v0,u1,v1) in edges:
        a,b = face(u0,v0,u1,v1); n,L = B.outward(a,b)
        yaw = math.atan2(-(b[1]-a[1])/L,(b[0]-a[0])/L)
        for i in range(int(L/0.85)):
            t=(i+0.5)/int(L/0.85); p=[a[0]+(b[0]-a[0])*t+n[0]*0.55, a[1]+(b[1]-a[1])*t+n[1]*0.55]
            g.box("accent",[p[0],EAVE-0.16,-p[1]],[0.13,0.2,0.85],yaw=yaw)
    def dormer(uc, vc, du, dv, w_m, label):
        """Hipped dormer on a roof slope: front face at (uc,vc) facing outward
        along v (south/north) or u (east); cheeks + flared hip cap + paired win."""
        # front face segment perpendicular to slope direction
        if label in ("S","N"):
            a,b = pt(uc-du,vc), pt(uc+du,vc); back_v = vc+(0.16 if label=="S" else -0.16)
            ba,bb = pt(uc-du,back_v), pt(uc+du,back_v)
        else:  # east
            a,b = pt(uc,vc-dv), pt(uc,vc+dv); back_u = uc-0.13
            ba,bb = pt(back_u,vc-dv), pt(back_u,vc+dv)
        h0,h1 = EAVE+0.35, EAVE+2.25
        B.wall(a,b,h1,"accent",h0-0.5,0.02)
        B.wall(a,ba,h1,"accent",h0-0.5,0); B.wall(bb,b,h1,"accent",h0-0.5,0)
        # flared hipped cap
        mid_a=[(a[0]+ba[0])/2,(a[1]+ba[1])/2]; mid_b=[(b[0]+bb[0])/2,(b[1]+bb[1])/2]
        B.roof_quad("roof",(a,h1),(b,h1),(mid_b,h1+0.55),(mid_a,h1+0.55))
        B.roof_quad("roof",(bb,h1),(ba,h1),(mid_a,h1+0.55),(mid_b,h1+0.55))
        g.triangle("roof",P(b,h1),P(bb,h1),P(mid_b,h1+0.55))
        g.triangle("roof",P(ba,h1),P(a,h1),P(mid_a,h1+0.55))
        for t in (0.30,0.70): B.rect(a,b,t,w_m*0.24,h0+0.25,h1-0.22,mullions=1)
    dormer(0.90,0.50,0,0.20,4.4,"E")      # big front dormer (p.1/p.9)
    dormer(0.58,0.015,0.11,0,3.6,"S")     # south dormer (p.5)
    dormer(0.45,0.985,0.11,0,3.6,"N")     # north dormer (text: dormers plural; inferred)
    # recessed east porch: deck, fluted square supports, lattice screens, steps
    ea,eb = face(1,0,1,1)                  # east face, t: south->north
    B.door(ea,eb,0.62,w=1.05,h0=BASE+0.12,h1=BASE+2.25,transom=False)
    for t in (0.16,0.30,0.44):             # triple leaded window right/south (p.1)
        B.rect(ea,eb,t,0.95,BASE+0.75,BASE+2.45,mullions=2)
    B.rect(ea,eb,0.90,0.9,BASE+0.75,BASE+2.3,mullions=1)  # enclosed north end window
    # porch deck slab + supports at east edge, lattice panels flanking door
    d0,d1 = pt(0.97,0.04), pt(0.97,0.96)
    n,L = B.outward(ea,eb)
    for t in (0.06,0.50,0.94):
        p=[ea[0]+(eb[0]-ea[0])*t+n[0]*0.75, ea[1]+(eb[1]-ea[1])*t+n[1]*0.75]
        B.column(p[0],p[1],BASE,BASE+2.62,r=0.22,square=True)   # large square supports
        B.box("trim",p[0]-0.24,p[0]+0.24,p[1]-0.24,p[1]+0.24,BASE+2.45,BASE+2.65)
    for t in (0.36,0.80):                  # lattice screens (p.9)
        B.poly(ea,eb,t,1.7,[(-.5,BASE+1.15),(.5,BASE+1.15),(.5,BASE+2.35),(-.5,BASE+2.35)],"trim",0.78)
        B.poly(ea,eb,t,1.7,[(-.5,BASE+0.1),(.5,BASE+0.1),(.5,BASE+1.15),(-.5,BASE+1.15)],"trim",0.78)
        for dt in (-0.045,0,0.045):
            B.poly(ea,eb,t+dt,0.07,[(-.5,BASE+1.15),(.5,BASE+1.15),(.5,BASE+2.35),(-.5,BASE+2.35)],"accent",0.82)
    B.steps(ea,eb,0.62,w=2.0,top=BASE,n=6)
    # south bay window (3-sided, own cap) at u~0.58 + south windows
    sa,sb = face(0,0,1,0)
    bu0,bu1 = 0.50,0.67
    bay=[pt(bu0,0),pt(bu0+0.025,-0.075),pt(bu1-0.025,-0.075),pt(bu1,0)]
    for i in range(3):
        B.wall(bay[i],bay[i+1],4.35,"wall",BASE,0)
        B.rect(bay[i],bay[i+1],0.5,0.95,BASE+0.7,4.15,mullions=1)
    bc=[(bay[1][0]+bay[2][0])/2,(bay[1][1]+bay[2][1])/2]
    g.box("roof",[bc[0],4.5,-bc[1]],[3.6,0.28,1.5],yaw=math.atan2(-(sb[1]-sa[1]),sb[0]-sa[0]))
    for t in (0.14,0.30,0.82):
        B.rect(sa,sb,t,1.05,BASE+0.7,BASE+2.45,mullions=1)
    for t in (0.22,0.75):                  # basement windows south (p.5)
        B.rect(sa,sb,t,0.85,0.55,1.35,mullions=1)
    # north + west windows, basement windows; west lattice deck (added, p.5/p.7)
    na,nb = face(1,1,0,1)
    for t in (0.25,0.55,0.85): B.rect(na,nb,t,1.0,BASE+0.7,BASE+2.4,mullions=1)
    wa,wb = face(0,1,0,0)
    for t in (0.30,0.70):
        B.rect(wa,wb,t,1.0,BASE+0.7,BASE+2.4,mullions=1)
        B.rect(wa,wb,t,0.8,0.55,1.35,mullions=1)
    B.door(wa,wb,0.5,w=0.95,h0=BASE+0.1,h1=BASE+2.2,transom=False)
    # brick chimney through south slope near west (p.5)
    cp = pt(0.30,0.42); B.chimney(cp[0],cp[1],6.6,8.75,w=0.7,mat="accent")
    return B

if __name__ == "__main__":
    write_model(REF,"Gay, Edward, House",GERS,build(),
        wall=[0.84,0.80,0.72,1],roof=[0.32,0.29,0.26,1],accent=[0.30,0.24,0.19,1],
        eave=EAVE,total=8.75,texture="clapboard",
        note="Manual bespoke from Section 7 + Photos pp.1,3,5,7,9,11 viewed; render-vs-photo review. Overture footprint 18.05x11.2m east front, 6ft concrete basement, clapboard/shingle bands, wide hip roof, exposed rafter tails, hipped dormers E/S/N, recessed east porch w/ square supports+lattice, south bay. No generic generator, no photo textures.")
