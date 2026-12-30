#!/usr/bin/env python3
"""MANUAL bespoke: Dude Rancher Lodge (10000489), Billings, 1950 Ranch motel.
Read Section 7 (Photos PDF is NPS not-digitized placeholder, 22151 bytes --
sculpted from text only, labeled; fenestration counts from text).
Evidence: two-story U-shaped, faces west on N 29th St, 149 ft street frontage,
arms 137 ft opening east around courtyard; north wing 137x46 ft low-pitched
gable asphalt, south wing 137x26 ft shed roof asphalt, west connector one
story flat roof with 18-ft vehicular pass-through south-of-center; ground
floor sand-molded orangey-red brick weeping mortar soldier-course sills,
upper cedar board-and-batten; courtyard shed porticos 6 ft on wood posts both
wings; north wing 11 windows/floor N+S, courtyard window/door/door/window
units, west gable 12-lite flanked 6-lite, east exit doors + exterior steel
stair; south wing 8 rooms/floor, no 2nd-floor south windows, big sign west
end of south wall, 2000 entry vestibule south wall, Stirrup coffee shop west
entry; connector triple 9-lite windows red/white striped awnings, lobby entry
recessed carved posts north, large brick chimney north section, pass-through
exposed beams + low-clearance sign.
FOOTPRINT: Overture U polygon in street-grid frame (u 34deg arms E, v 124deg
N): u -19..23.9, v -27.9..23.9, courtyard notch u -9.3..23.7/v -12.8..6.8.
Good U, but wings wider than text (N 17.1 vs 14.0 m, S 12.0 vs 7.9 m, ML
incl. porticos) and frontage 51.8 vs 45.4 m: text wing widths sculpted
inside footprint outer edges, courtyard wider than polygon notch, flagged.
Heights: 2-story eave 6.1 m, north ridge 7.6 m (Overture ML 4.69 rejected,
flagged). Brick courtyard alley wall/arch sign not modeled (site feature).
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
 {'gersId':'8ad2cdb0-2b3f-4751-9b78-90671ede8c54','version':2,
  'outline':[[-108.5097217,45.7851494],[-108.510173,45.7849331],[-108.5098254,45.7845788],[-108.5098128,45.7845848],[-108.5097834,45.7845547],[-108.5096454,45.7846203],[-108.5096686,45.784644],[-108.5093674,45.7847871],[-108.5094541,45.7848759],[-108.5098044,45.7847082],[-108.5099479,45.7848539],[-108.5095964,45.7850221],[-108.5097217,45.7851494]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "10000489", "8ad2cdb0-2b3f-4751-9b78-90671ede8c54"
A = math.radians(34.0)
EU = (math.cos(A), math.sin(A)); EV = (-math.sin(A), math.cos(A))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 6.1, 7.6
U0, U1 = -18.5, 23.5

def wing(B, v0, v1, roof):
    """Two-story wing: brick ground (wall), cedar upper (trim), roof form."""
    g = B.g; B.c = T((U0+U1)/2, (v0+v1)/2)
    faces = {"s": S(U0,v0,U1,v0), "e": S(U1,v0,U1,v1),
             "n": S(U1,v1,U0,v1), "w": S(U0,v1,U0,v0)}
    top_s = EAVE if roof == "gable" else 6.05   # south wing shed: low north edge
    top_n = EAVE if roof == "gable" else 7.05   # high south edge handled below
    for name, seg in faces.items():
        h = EAVE
        if roof == "shed" and name == "s": h = 7.05
        if roof == "shed" and name == "n": h = 6.05
        B.wall(seg[0], seg[1], 3.0, "wall", 0, 0)               # orangey-red brick
        B.wall(seg[0], seg[1], h, "trim", 3.0, 0)               # cedar board-batten
        B.strip(seg[0], seg[1], 2.92, 3.08, "wall", 0.07)       # soldier-course band
        B.strip(seg[0], seg[1], 0, 0.30, "roof", 0.05)          # concrete foundation
        # board-and-batten verticals on upper zone (long faces)
        if name in ("s", "n"):
            n = 42
            for i in range(n):
                B.rect(seg[0], seg[1], (i+0.5)/n, 0.09, 3.08, h-0.05,
                       mat="wall", trim=False, mullions=0)
    if roof == "gable":
        vm = (v0+v1)/2
        for v in (v0, v1):
            g.quad("roof", P(T(U0-0.3,v),EAVE), P(T(U1+0.3,v),EAVE),
                   P(T(U1+0.3,vm),RIDGE), P(T(U0-0.3,vm),RIDGE), u=10, v=2)
        for u in (U0, U1):                                      # gable ends (cedar)
            g.triangle("trim", P(T(u,v0),EAVE), P(T(u,v1),EAVE), P(T(u,vm),RIDGE))
    else:                                                       # shed, high south
        g.quad("roof", P(T(U0-0.3,v0),7.05), P(T(U1+0.3,v0),7.05),
               P(T(U1+0.3,v1),6.05), P(T(U0-0.3,v1),6.05), u=10, v=2)
        for u in (U0, U1):
            g.triangle("trim", P(T(u,v0),7.05), P(T(u,v1),6.05), P(T(u,v0),6.05))
    return faces

def portico(B, v_face, v_out, u0=-8.0, u1=22.5):
    """Courtyard shed portico on wood posts along a wing courtyard face."""
    g = B.g
    g.quad("roof", P(T(u0,v_face),3.35), P(T(u1,v_face),3.35),
           P(T(u1,v_out),2.95), P(T(u0,v_out),2.95), u=8, v=1)
    n = 9
    for i in range(n):
        u = u0 + (u1-u0)*i/(n-1)
        c = T(u, v_out)
        g.box("accent", [c[0], 1.48, -c[1]], [0.16, 2.95, 0.16],
              yaw=math.atan2(-EU[1], EU[0]))

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # north wing v 9.0..23.5 (14.5m ~ 46ft), south wing v -23.5..-15.6 (7.9m=26ft)
    nf = wing(B, 9.0, 23.5, "gable")
    sf = wing(B, -23.5, -15.6, "shed")
    # north wing fenestration: 11 upper N+S, 10 ground N, courtyard W/D/D/W
    for name in ("n", "s"):
        seg = nf[name]; B.c = T(2.5, 16.25)
        for i in range(11):
            t = 0.06 + i*0.088
            B.rect(seg[0], seg[1], t, 1.5, 3.85, 5.45, mullions=3)   # 16-lite casements
        if name == "n":
            for i in range(10):
                B.rect(seg[0], seg[1], 0.08+i*0.093, 1.5, 1.05, 2.55, mullions=3)
    seg = nf["s"]   # courtyard ground: window/door/door/window repeating
    for i in range(10):
        t = 0.07 + i*0.096
        if i % 4 in (1, 2):
            B.door(seg[0], seg[1], t, w=0.95, h0=0.08, h1=2.35, transom=False)
        else:
            B.rect(seg[0], seg[1], t, 1.5, 1.05, 2.55, mullions=3)
    portico(B, 9.0, 7.2)
    # north wing west gable: 12-lite centre flanked 6-lite; ground triple window
    seg = nf["w"]; B.c = T(2.5, 16.25)
    B.rect(seg[0], seg[1], 0.5, 1.7, 3.9, 5.5, mullions=3)
    for t in (0.22, 0.78):
        B.rect(seg[0], seg[1], t, 0.95, 4.0, 5.4, mullions=1)
    B.rect(seg[0], seg[1], 0.42, 2.6, 1.05, 2.5, mullions=2)
    # north wing east end: exit doors both floors + exterior steel stair
    seg = nf["e"]
    B.door(seg[0], seg[1], 0.5, w=1.0, h0=0.1, h1=2.35, transom=False)
    B.door(seg[0], seg[1], 0.5, w=1.0, h0=3.15, h1=5.4, transom=False)
    for i in range(8):
        c = T(U1+0.75, 13.2+i*0.42)
        g.box("accent", [c[0], 3.0-i*0.36, -c[1]], [0.95, 0.09, 0.44],
              yaw=math.atan2(-EU[1], EU[0]))
    # south wing: courtyard (north) 8 paired upper + doors/windows ground
    seg = sf["n"]; B.c = T(2.5, -19.55)
    for i in range(8):
        t = 0.08 + i*0.12
        B.rect(seg[0], seg[1], t, 1.65, 3.85, 5.45, mullions=3)
        if i % 2 == 0:
            B.door(seg[0], seg[1], t+0.045, w=0.95, h0=0.08, h1=2.35, transom=False)
        else:
            B.rect(seg[0], seg[1], t, 1.5, 1.05, 2.55, mullions=3)
    portico(B, -15.6, -13.8)
    # south wing south wall: NO upper windows; ground small windows, sign west
    seg = sf["s"]
    for i in range(6):
        B.rect(seg[0], seg[1], 0.18+i*0.15, 1.2, 1.15, 2.45, mullions=2)
    B.rect(seg[0], seg[1], 0.075, 4.6, 4.35, 5.95, mat="trim", trim=False, mullions=0)
    B.rect(seg[0], seg[1], 0.075, 4.2, 5.15, 5.70, mat="accent", trim=False, mullions=0)
    B.rect(seg[0], seg[1], 0.075, 4.2, 4.50, 4.95, mat="accent", trim=False, mullions=0)
    # heater stack on south wall
    c = T(14.0, -23.9); g.box("trim", [c[0], 3.4, -c[1]], [1.1, 6.8, 0.8],
                              yaw=math.atan2(-EU[1], EU[0]))
    # south wing west end: Stirrup coffee-shop entry + 2 small horizontal windows
    seg = sf["w"]
    B.door(seg[0], seg[1], 0.62, w=1.7, h0=0.08, h1=2.5, transom=False)
    for t in (0.30, 0.42):
        B.rect(seg[0], seg[1], t, 1.15, 1.75, 2.25, mullions=1)
    B.rect(seg[0], seg[1], 0.5, 1.5, 3.9, 5.4, mullions=2)
    seg = sf["e"]
    B.door(seg[0], seg[1], 0.5, w=1.0, h0=0.1, h1=2.35, transom=False)
    B.door(seg[0], seg[1], 0.5, w=1.0, h0=3.15, h1=5.4, transom=False)
    # 2000 entry vestibule south of south wing west portion (footprint protrusion)
    B.c = T(-11.0, -25.6)
    vf = {"s": S(-17.0,-27.7,-5.0,-27.7), "e": S(-5.0,-27.7,-5.0,-23.5),
          "w": S(-17.0,-23.5,-17.0,-27.7)}
    for seg in vf.values():
        B.wall(seg[0], seg[1], 1.6, "wall", 0, 0)
        B.wall(seg[0], seg[1], 3.25, "trim", 1.6, 0)
    g.quad("roof", P(T(-17.3,-28.0),3.25), P(T(-4.7,-28.0),3.25),
           P(T(-4.7,-23.4),3.95), P(T(-17.3,-23.4),3.95), u=4, v=1)
    seg = vf["s"]
    for i in range(5):
        B.rect(seg[0], seg[1], 0.14+i*0.18, 1.35, 1.15, 2.75, mullions=2)
    B.door(vf["e"][0], vf["e"][1], 0.5, w=1.1, h0=0.08, h1=2.4, transom=False)
    # ---- west connector, one story flat roof, pass-through v -6..-0.5
    for (v0, v1, label) in ((-0.5, 9.0, "north"), (-15.6, -6.0, "south")):
        B.c = T(-14.0, (v0+v1)/2)
        faces = {"w": S(U0,v1,U0,v0), "s": S(U0,v0,-9.5,v0),
                 "e": S(-9.5,v0,-9.5,v1), "n": S(-9.5,v1,U0,v1)}
        for seg in faces.values():
            B.wall(seg[0], seg[1], 3.65, "wall", 0, 0)          # all weeping-mortar brick
            B.strip(seg[0], seg[1], 3.45, 3.75, "wall", 0.12)   # parapet cap
        g.quad("roof", P(T(U0,v0),3.62), P(T(-9.5,v0),3.62),
               P(T(-9.5,v1),3.62), P(T(U0,v1),3.62), u=3, v=3, normal=[0,1,0])
        seg = faces["w"]    # street facade: triple windows + striped awnings
        nwin = 3
        for i in range(nwin):
            t = 0.22 + i*0.28
            B.rect(seg[0], seg[1], t, 2.3, 1.0, 2.6, mullions=2)
            n, L = B.outward(seg[0], seg[1])
            cx = seg[0][0]+(seg[1][0]-seg[0][0])*t; cy = seg[0][1]+(seg[1][1]-seg[0][1])*t
            d = [(seg[1][0]-seg[0][0])/L, (seg[1][1]-seg[0][1])/L]
            a = [cx-d[0]*1.3, cy-d[1]*1.3]; bb = [cx+d[0]*1.3, cy+d[1]*1.3]
            a2 = [a[0]+n[0]*0.95, a[1]+n[1]*0.95]; b2 = [bb[0]+n[0]*0.95, bb[1]+n[1]*0.95]
            g.quad("trim", P(a,2.95), P(bb,2.95), P(b2,2.55), P(a2,2.55), u=2, v=1)
        seg = faces["e"]    # courtyard side windows
        for i in range(3):
            B.rect(seg[0], seg[1], 0.22+i*0.28, 1.6, 1.05, 2.55, mullions=2)
    # lobby entry recessed with carved posts (north connector street face)
    B.c = T(-14.0, 4.25)
    seg = S(U0, 9.0, U0, -0.5)
    B.door(seg[0], seg[1], 0.86, w=1.25, h0=0.08, h1=2.6, transom=True)
    for dv in (-0.95, 0.95):
        c = T(U0-0.55, 7.65+dv)
        g.box("accent", [c[0], 1.55, -c[1]], [0.22, 3.1, 0.22], yaw=math.atan2(-EU[1], EU[0]))
    # large exterior brick chimney, north connector
    c = T(-13.0, 7.8); g.box("wall", [c[0], 3.1, -c[1]], [1.25, 6.2, 1.25],
                             yaw=math.atan2(-EU[1], EU[0]))
    g.box("roof", [c[0], 6.28, -c[1]], [1.45, 0.16, 1.45], yaw=math.atan2(-EU[1], EU[0]))
    # roof slab over pass-through (timbers support it, per text)
    g.quad("roof", P(T(U0,-6.0),3.68), P(T(-9.5,-6.0),3.68),
           P(T(-9.5,-0.5),3.68), P(T(U0,-0.5),3.68), u=3, v=2, normal=[0,1,0])
    for v in (-6.0,-0.5):
        seg = S(U0,v,-9.5,v); B.c = T(-14.0,-3.25)
        B.strip(seg[0], seg[1], 3.30, 3.72, "wall", 0.10)
    # pass-through beam + low-clearance sign, exposed timbers
    for u in (U0+0.2, -9.7):
        c = T(u, -3.25)
        g.box("accent", [c[0], 3.42, -c[1]], [0.35, 0.55, 5.9], yaw=math.atan2(-EU[1], EU[0]))
    c = T(U0-0.15, -3.25)
    g.box("trim", [c[0], 2.92, -c[1]], [0.10, 0.52, 2.6], yaw=math.atan2(-EU[1], EU[0]))
    for v in (-5.6, -3.25, -0.9):
        c = T(-14.0, v)
        g.box("accent", [c[0], 3.55, -c[1]], [9.0, 0.28, 0.30], yaw=math.atan2(-EU[1], EU[0]))
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Dude Rancher Lodge", GERS, B,
        [0.73,0.39,0.27,1], [0.38,0.36,0.34,1], [0.30,0.20,0.14,1], EAVE, RIDGE,
        "Manual bespoke from Section 7 ONLY: Photos PDF is NPS not-digitized placeholder. U-shaped 2-story Ranch motel: north wing 46ft low gable, south wing 26ft shed roof no upper south windows + sign, west 1-story connector flat roof 18ft pass-through with beam/sign, orangey-red brick ground + cedar board-batten upper, courtyard porticos on posts, text fenestration counts, awnings, lobby entry, brick chimney, 2000 south vestibule. Footprint U good but wings/frontage wider than text - text widths inside outer edges, flagged; eave 6.1/ridge 7.6m (Overture ML 4.69 rejected). No generator, no photo textures.",
        texture="brick")
