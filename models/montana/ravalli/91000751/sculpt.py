#!/usr/bin/env python3
"""MANUAL bespoke: May, Albert, House (91000751), Stevensville, 1898.
Read S7 + Photo p.1 (caption p.2: west and south elevations, 12-90).
Evidence: detached 1.5-story Queen Anne wood frame, wood-shingle complex
intersecting roof, irregular plan, 3 brick chimneys, highly ornate porch
wraps SW corner (turned posts, spindle frieze, square balusters, curved
porch roof on brackets), smaller back porch south, rubble-stone foundation,
water table, corner boards w/ entablature capitals, wide frieze under boxed
cornice, clapboard, scrollwork gable ends, south bay window clipped corners
w/ finials+scroll brackets, north bay added c.1920, 11 double-hung 1/1 +
5 cottage windows some stained-glass transoms, 5 entry doors.
Footprint: Overture 21.8x11.9m rotated -10.8deg; west strip = porch,
south protrusion = bay, NE block = rear wing. House wall set in from
porch edges (interpretation flagged). Overture height 5.05m ~ eave;
eave 4.7m, main ridge 8.1m by photo proportion.
Local: u ESE (east, depth), v NNE (north). West front u=-8.13 (porch to
-10.15), south v=-3.4 (bay to -5.78, porch to -4.85), north v=4.14,
east wing u 5.62..9.79 / v -2.73..7.14.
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
 {'gersId':'23ab11fd-a62e-4928-a301-7d1cc2d640a6','version':2,
  'outline':[[-114.0914845,46.5100142],[-114.0915376,46.5100212],[-114.0915459,46.5099919],[-114.0916011,46.5099992],[-114.0916004,46.5100019],[-114.0917215,46.5100179],[-114.0917232,46.5100119],[-114.0917488,46.5100153],[-114.0917694,46.5099415],[-114.0916946,46.5099316],[-114.0916969,46.5099233],[-114.0916264,46.509914],[-114.0916239,46.509923],[-114.09156,46.5099146],[-114.0915549,46.5099326],[-114.091509,46.5099265],[-114.0914845,46.5100142]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "91000751", "23ab11fd-a62e-4928-a301-7d1cc2d640a6"
EU = (0.982, -0.187); EV = (0.187, 0.982)
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
EAVE = 5.3
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def face(u0,v0,u1,v1,h=EAVE,mat="wall",h0=0.0):
        B.wall(T(u0,v0), T(u1,v1), h, mat, h0); return (T(u0,v0), T(u1,v1))
    # main block u -8.13..5.62, v -3.4..4.14 ; east wing u 5.62..9.79, v -2.73..7.14
    west  = face(-8.13,-3.4,-8.13,4.14)
    north = face(-8.13,4.14,5.62,4.14)
    south = face(5.62,-3.4,-8.13,-3.4)
    face(5.62,-3.4,5.62,-2.73); face(5.62,4.14,5.62,7.14)
    ewing_e = face(9.79,-2.73,9.79,7.14)
    ewing_n = face(5.62,7.14,9.79,7.14)
    ewing_s = face(9.79,-2.73,5.62,-2.73)
    for seg in (west,north,south,ewing_e,ewing_n,ewing_s):
        B.strip(seg[0],seg[1],0,0.55,"trim",0.06)        # stone foundation/water table
        B.strip(seg[0],seg[1],4.9,5.3,"trim",0.1)       # wide frieze/boxed cornice
    # south bay: clipped-corner polygon u -4.32..1.18, v -5.78..-3.4, h 3.55
    bay = [(-4.32,-4.7),(-3.55,-5.78),(0.4,-5.78),(1.18,-4.7),(1.18,-3.4),(-4.32,-3.4)]
    baysegs=[]
    for i in range(4):
        a,c = bay[i],bay[i+1]; baysegs.append(face(a[0],a[1],c[0],c[1],3.55))
    # bay hipped cap + finials
    bc = T(-1.57,-4.45)
    for i in range(4):
        a,c = bay[i],bay[i+1]
        g.triangle("roof", P(T(a[0],a[1]),3.55), P(T(c[0],c[1]),3.55), [bc[0],4.25,-bc[1]])
    for u,v in [(-3.55,-5.78),(0.4,-5.78)]:
        c=T(u,v); g.cylinder("trim",[c[0],3.55,-c[1]],0.07,0.55,segments=6)
    # north bay c.1920 (inferred within footprint recess)
    nb1=face(2.6,4.14,2.6,4.95,3.55); nb2=face(2.6,4.95,5.1,4.95,3.55); nb3=face(5.1,4.95,5.1,4.14,3.55)
    B.roof_quad("roof",(T(2.45,5.1),3.55),(T(5.25,5.1),3.55),(T(5.25,4.1),4.15),(T(2.45,4.1),4.15))
    # roofs: main ridge along u at v=0.37 to 8.1; cross gable at u=-1.57 to 7.6;
    # east wing ridge along v at u=7.7 to 7.4
    def roof_u(u0,u1,v0,v1,rv,top):
        B.roof_quad("roof",(T(u0-0.35,v0-0.35),EAVE),(T(u1+0.35,v0-0.35),EAVE),(T(u1+0.35,rv),top),(T(u0-0.35,rv),top))
        B.roof_quad("roof",(T(u1+0.35,v1+0.35),EAVE),(T(u0-0.35,v1+0.35),EAVE),(T(u0-0.35,rv),top),(T(u1+0.35,rv),top))
        for u in (u0,u1): g.triangle("wall",P(T(u,v0),EAVE),P(T(u,v1),EAVE),P(T(u,rv),top))
    def roof_v(u0,u1,v0,v1,ru,top):
        B.roof_quad("roof",(T(u1+0.35,v0-0.35),EAVE),(T(u1+0.35,v1+0.35),EAVE),(T(ru,v1+0.35),top),(T(ru,v0-0.35),top))
        B.roof_quad("roof",(T(u0-0.35,v1+0.35),EAVE),(T(u0-0.35,v0-0.35),EAVE),(T(ru,v0-0.35),top),(T(ru,v1+0.35),top))
        for v in (v0,v1): g.triangle("wall",P(T(u0,v),EAVE),P(T(u1,v),EAVE),P(T(ru,v),top))
    roof_u(-8.13,5.62,-3.4,4.14,0.37,8.4)
    roof_v(-3.9,0.75,-3.4,4.14,-1.57,7.9)
    roof_v(5.62,9.79,-2.73,7.14,7.7,7.7)
    # gable scrollwork discs west + south cross gable
    B.disc(west[0],west[1],0.5,0.65,7.3,mat="trim",off=0.1,seg=12)
    # chimneys x3 (brick = accent)
    for u,v,h in [(-5.5,0.37,9.05),(2.8,0.37,9.05),(7.7,4.5,8.35)]:
        c=T(u,v); g.box("accent",[c[0],h-0.65,-c[1]],[0.72,1.55,0.72],yaw=math.atan2(-EU[1],EU[0]))
        g.box("trim",[c[0],h+0.12,-c[1]],[0.9,0.18,0.9],yaw=math.atan2(-EU[1],EU[0]))
    # wraparound porch SW: floor, turned columns, curved (2-stage) roof,
    # spindle frieze, balustrade. West strip u -10.15..-8.13, south v -4.85..-3.4 (u -10.15..-4.5)
    def slab(u0,v0,u1,v1,h,mat="trim"):
        g.quad(mat,P(T(u0,v0),h),P(T(u1,v0),h),P(T(u1,v1),h),P(T(u0,v1),h),u=3,v=1,normal=[0,1,0])
    slab(-10.15,-4.85,-8.13,3.46,0.45); slab(-10.15,-4.85,-4.5,-3.4,0.45)
    cols=[]
    for v in (-4.65,-2.4,-0.15,2.1,3.3): cols.append((-9.95,v))
    for u in (-8.6,-6.9,-5.2): cols.append((u,-4.65))
    for u,v in cols:
        c=T(u,v); B.column(c[0],c[1],0.45,3.35,r=0.09,mat="trim")
    # porch roof slopes (west + south, hipped corner)
    B.roof_quad("roof",(T(-10.35,-5.05),3.35),(T(-10.35,3.66),3.35),(T(-8.05,3.66),3.95),(T(-8.05,-3.3),3.95))
    B.roof_quad("roof",(T(-4.35,-5.05),3.35),(T(-10.35,-5.05),3.35),(T(-8.05,-3.3),3.95),(T(-4.35,-3.3),3.95))
    # frieze + rails
    B.strip(T(-10.05,-4.75),T(-10.05,3.4),3.05,3.35,"trim",0.0)
    B.strip(T(-4.6,-4.75),T(-10.05,-4.75),3.05,3.35,"trim",0.0)
    B.strip(T(-10.0,-4.7),T(-10.0,3.35),1.15,1.3,"trim",0.0)
    B.strip(T(-4.6,-4.7),T(-10.0,-4.7),1.15,1.3,"trim",0.0)
    for i in range(26):  # square balusters west
        v=-4.55+i*0.31; c=T(-10.0,v); g.box("trim",[c[0],0.8,-c[1]],[0.06,0.7,0.06])
    for i in range(17):
        u=-9.8+i*0.31; c=T(u,-4.7); g.box("trim",[c[0],0.8,-c[1]],[0.06,0.7,0.06])
    B.steps(west[0],west[1],0.42,w=1.8,top=0.45,n=3)
    # small back porch south (east of bay)
    slab(2.2,-4.7,4.6,-3.4,0.4)
    B.roof_quad("roof",(T(2.05,-4.9),3.0),(T(4.75,-4.9),3.0),(T(4.75,-3.35),3.55),(T(2.05,-3.35),3.55))
    for u in (2.35,4.45):
        c=T(u,-4.6); B.column(c[0],c[1],0.4,3.0,r=0.08,mat="trim")
    # fenestration
    def tw(v): return (v+3.4)/7.54
    B.door(west[0],west[1],tw(-1.2),w=1.1,h0=0.45,h1=2.75,transom=True)
    B.rect(west[0],west[1],tw(1.9),1.25,1.05,2.95,mullions=0)     # cottage window
    B.rect(west[0],west[1],tw(1.9),1.25,3.02,3.42,mat="accent",trim=False,mullions=1)  # stained transom
    for v in (-1.5,2.2):
        B.rect(west[0],west[1],tw(v),0.95,5.65,7.15,mullions=0)   # upper gable windows
    def ts(u): return (5.62-u)/13.75
    B.door(south[0],south[1],ts(-6.3),w=1.05,h0=0.45,h1=2.7,transom=True)
    B.rect(south[0],south[1],ts(-5.1),1.05,1.05,2.9,mullions=0)
    B.door(south[0],south[1],ts(3.4),w=1.05,h0=0.4,h1=2.65,transom=False)  # back door
    for u in (-6.6,-1.57,3.6):
        B.rect(south[0],south[1],ts(u),0.95,3.85,5.05,mullions=0)
    # bay windows (tall, clipped faces)
    B.rect(baysegs[1][0],baysegs[1][1],0.5,2.3,1.0,3.05,mullions=2)
    B.rect(baysegs[0][0],baysegs[0][1],0.5,0.95,0.85,3.1,mullions=0)
    B.rect(baysegs[2][0],baysegs[2][1],0.5,0.95,0.85,3.1,mullions=0)
    def tn(u): return (u+8.13)/13.75
    for u in (-6.4,-3.4,0.2):
        B.rect(north[0],north[1],tn(u),1.0,1.05,2.9,mullions=0)
        B.rect(north[0],north[1],tn(u),0.95,3.85,5.05,mullions=0)
    B.rect(nb2[0],nb2[1],0.5,1.9,0.9,3.05,mullions=1)
    # east wing windows/door (unseen, regular)
    def tee(v): return (v+2.73)/9.87
    for v in (-0.8,2.2,5.2):
        B.rect(ewing_e[0],ewing_e[1],tee(v),1.0,1.05,2.9,mullions=0)
        B.rect(ewing_e[0],ewing_e[1],tee(v),0.9,3.85,5.05,mullions=0)
    B.door(ewing_s[0],ewing_s[1],0.5,w=1.0,h0=0.15,h1=2.5,transom=False)
    B.rect(ewing_s[0],ewing_s[1],0.22,1.0,1.05,2.9,mullions=0)
    B.rect(ewing_n[0],ewing_n[1],0.5,1.0,1.05,2.9,mullions=0)
    B.rect(ewing_n[0],ewing_n[1],0.5,0.9,3.85,5.05,mullions=0)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "May, Albert, House", GERS, B,
      [0.93,0.90,0.82,1], [0.34,0.30,0.27,1], [0.28,0.22,0.18,1], EAVE, 9.25,
      "Manual bespoke from S7+Photo p.1 (west+south) viewed. 1.5-story Queen Anne clapboard, complex intersecting wood-shingle roofs, wraparound SW porch w/ turned posts/spindle frieze/balusters, clipped-corner south bay w/ finials, north bay, 3 brick chimneys, eave 5.3m (Overture 5.05m)/ridge 8.4m/chimney 9.25m. Footprint porch/bay/wing interpretation flagged. No generator, no photo textures.",
      texture="clapboard")
