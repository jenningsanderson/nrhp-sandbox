#!/usr/bin/env python3
"""Centreville Mill (05000582), West Warwick, Kent County, RI.
Evidence: Centreville Mill: parged rubblestone granite/shale, granite quoins/lintels/sills, corbeled brick cornices with machicolations, subtly pitched flat mill roofs, regular tall windows, diamond beam anchors.
Evidence: Building 1 (1873) largest: 5-story, 286x70ft, 19 bays, south/Bridal Ave, stair towers; Building 4/4A 4-story west (4A 68x33ft at 45deg); Building 2/3 north wing 5-story connector/tower. Photo 1 viewed: long 5-story south block, round-capped stair tower, white 1-story modern addition in front (not modelled as historic).
Evidence: One contributing building of connected components - main Building 1 + attached west/north masses within chosen footprint; dam/headrace/tailrace structures unmodelled.
Match: Chosen 142db43b score 54.5 dist 70.3m area 4605m2 name 'Centreville Mill' name-sim 1.00, polygon-overlap 0.98; no rival. Identity: convergent name+polygon; T-shaped merged footprint.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement,
stage-5 judge fix (candidate; see README stage-5 note)."""
import math, sys
from pathlib import Path
REF="05000582"; NAME="Centreville Mill"; GERS="142db43b-1c68-485d-b0f4-63dbcf2a3234"
ANG=0; EAVE=17.0; TOTAL=21.0
WALL=[0.68, 0.62, 0.54]; ROOF=[0.2, 0.19, 0.18]; ACCENT=[0.48, 0.28, 0.2]; TEXTURE="stucco"
ANCHOR=(-71.5202845325, 41.69744165)
FOOTPRINTS=[
 {'gersId': '142db43b-1c68-485d-b0f4-63dbcf2a3234', 'version': 3, 'outline': [[-71.5207917, 41.6974026], [-71.5207917, 41.6972828], [-71.5207066, 41.6972828], [-71.5207066, 41.6972424], [-71.5207966, 41.6972424], [-71.5207935, 41.6971617], [-71.5208477, 41.6971314], [-71.5208917, 41.6971069], [-71.5209685, 41.697064], [-71.5208863, 41.6969922], [-71.5207127, 41.6970843], [-71.5207139, 41.6971346], [-71.5206529, 41.6971354], [-71.5206517, 41.6970852], [-71.5204887, 41.6971275], [-71.5204887, 41.6972326], [-71.5200875, 41.6972326], [-71.5200875, 41.6971813], [-71.5199728, 41.6971813], [-71.5199728, 41.6972326], [-71.5193734, 41.6972326], [-71.5193734, 41.6974418], [-71.5199057, 41.6974418], [-71.5199057, 41.6975653], [-71.519809, 41.6975653], [-71.519809, 41.697871], [-71.5199417, 41.697871], [-71.5199417, 41.6979248], [-71.5198582, 41.6979248], [-71.5198582, 41.6981413], [-71.5200252, 41.6981413], [-71.5200252, 41.6979248], [-71.5199826, 41.6979248], [-71.5199826, 41.697871], [-71.5201317, 41.697871], [-71.5201317, 41.6975653], [-71.5200842, 41.6975653], [-71.5200842, 41.6974418], [-71.5205739, 41.6974418], [-71.5205739, 41.6974026], [-71.5207917, 41.6974026]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000029000000cfe1b5a654e151c09b92077d44d94440cfe1b5a654e151c01b08139040d94440ed73c64153e151c01b08139040d94440ed73c64153e151c039b12c3d3fd944408d3743bb54e151c039b12c3d3fd944400a9e42ae54e151c00bc336983cd94440996c979155e151c0e2010a9a3bd944408110244a56e151c071a884cc3ad94440c16f438c57e151c0069ca56439d94440cedb7d3356e151c09648580a37d9444029475c5b53e151c00c87ef0e3ad94440a6c4646053e151c07cf4e1b43bd9444053848a6052e151c023f197bb3bd94440d606825b52e151c047437c163ad94440011cd6af4fe151c035d252793bd94440011cd6af4fe151c03f5af7ea3ed94440bde3141d49e151c03f5af7ea3ed94440bde3141d49e151c0fe70a13c3dd94440d0b3fe3b47e151c0fe70a13c3dd94440d0b3fe3b47e151c03f5af7ea3ed9444064daed693de151c03f5af7ea3ed9444064daed693de151c083eedcc545d9444041a08e2246e151c083eedcc545d9444041a08e2246e151c08729dbd149d94440a7caf78c44e151c08729dbd149d94440a7caf78c44e151c0d5e940d653d94440e8548db946e151c0d5e940d653d94440e8548db946e151c09f888f9955d94440ade3535b45e151c09f888f9955d94440ade3535b45e151c054beb1b15cd9444023c6c61748e151c054beb1b15cd9444023c6c61748e151c09f888f9955d944404d5f196547e151c09f888f9955d944404d5f196547e151c0d5e940d653d94440394778d649e151c0d5e940d653d94440394778d649e151c08729dbd149d94440a58a3d0f49e151c08729dbd149d94440a58a3d0f49e151c083eedcc545d94440ade9301551e151c083eedcc545d94440ade9301551e151c09b92077d44d94440cfe1b5a654e151c09b92077d44d94440",-71.5202845325,41.69744165)
T,_th=uv_transform(ANG)

# --- stage-5 helpers: segmented walls/bands and explicit-offset window
# panels, so long facades survive painter-sorted rendering (judge
# regression note: single-quad walls swallowed facade windows). ---
def _panels(s, axis, fixed, c, w, h0, h1, mat, off):
    if axis == "u":
        a, b = (c - w / 2, fixed + off), (c + w / 2, fixed + off)
    else:
        a, b = (fixed + off, c - w / 2), (fixed + off, c + w / 2)
    s.B.g.quad(mat, P(s.T(*a), h0), P(s.T(*b), h0), P(s.T(*b), h1),
               P(s.T(*a), h1), u=1, v=1)

def winp(s, axis, fixed, c, w, h0, h1, off, mat="roof", arch=False):
    sgn = 1 if off >= 0 else -1
    _panels(s, axis, fixed, c, w + 0.26, h0 - 0.1, h1 + 0.1, "trim", off * 0.55)
    _panels(s, axis, fixed, c, w, h0, h1, mat, off)
    if arch:  # stepped segmental-arch head
        _panels(s, axis, fixed, c, w * 0.72, h1, h1 + w * 0.2, mat, off)
        _panels(s, axis, fixed, c, w * 0.4, h1 + w * 0.2, h1 + w * 0.32, mat, off)
    _panels(s, axis, fixed, c, 0.07, h0, h1, "trim", off + sgn * 0.035)
    _panels(s, axis, fixed, c, w + 0.34, h0 - 0.22, h0 - 0.1, "trim", off * 0.8)

def segwalls(s, u0, u1, v0, v1, h0, h1, mat="wall", step=2.6):
    sides = [((u0, v0), (u1, v0)), ((u1, v0), (u1, v1)),
             ((u1, v1), (u0, v1)), ((u0, v1), (u0, v0))]
    nz = max(1, math.ceil((h1 - h0) / 3.4))
    for a, b in sides:
        n = max(1, math.ceil(math.hypot(b[0] - a[0], b[1] - a[1]) / step))
        for i in range(n):
            p = (a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n)
            q = (a[0] + (b[0] - a[0]) * (i + 1) / n,
                 a[1] + (b[1] - a[1]) * (i + 1) / n)
            for j in range(nz):
                s.seg(p, q, h0 + (h1 - h0) * j / nz,
                      h0 + (h1 - h0) * (j + 1) / nz, mat)

def flatroof(s, u0, u1, v0, v1, h, mat="roof", t=0.45):
    if u1 - u0 >= v1 - v0:
        n = max(1, math.ceil((u1 - u0) / 3.0))
        for i in range(n):
            s.box(u0 + (u1 - u0) * i / n - 0.05, u0 + (u1 - u0) * (i + 1) / n + 0.05,
                  v0 - 0.25, v1 + 0.25, h, h + t, mat=mat)
    else:
        n = max(1, math.ceil((v1 - v0) / 3.0))
        for i in range(n):
            s.box(u0 - 0.25, u1 + 0.25, v0 + (v1 - v0) * i / n - 0.05,
                  v0 + (v1 - v0) * (i + 1) / n + 0.05, h, h + t, mat=mat)

def band2(s, u0, u1, v0, v1, h0, h1, mat="trim", off=0.1):
    for axis, fixed, c0, c1, sgn in (("u", v0, u0, u1, -1), ("u", v1, u0, u1, 1),
                                      ("v", u0, v0, v1, -1), ("v", u1, v0, v1, 1)):
        n = max(1, math.ceil((c1 - c0) / 2.6))
        for i in range(n):
            _panels(s, axis, fixed, c0 + (c1 - c0) * (i + 0.5) / n,
                    (c1 - c0) / n + 0.02, h0, h1, mat, sgn * off)

def block(s, u0, u1, v0, v1, h, mat="wall", cornice=None):
    segwalls(s, u0, u1, v0, v1, 0, h, mat)
    flatroof(s, u0, u1, v0, v1, h)
    if cornice:
        band2(s, u0, u1, v0, v1, h - 0.55, h, cornice, 0.12)

def quoins(s, u, v, h):
    z = 0.4
    while z < h - 0.4:
        s.box(u - 0.32, u + 0.32, v - 0.32, v + 0.32, z, z + 0.55, mat="trim")
        z += 1.1

def anchors(s, axis, fixed, centres, h, off):
    for c in centres:  # diamond anchor washers, as small trim squares
        _panels(s, axis, fixed, c, 0.34, h - 0.17, h + 0.17, "trim", off)

def panel_seg(s, a, b, h0, h1, mat, offv=(0.0, 0.0)):
    a2 = (a[0] + offv[0], a[1] + offv[1]); b2 = (b[0] + offv[0], b[1] + offv[1])
    s.B.g.quad(mat, P(s.T(*a2), h0), P(s.T(*b2), h0), P(s.T(*b2), h1),
               P(s.T(*a2), h1), u=1, v=1)

def win_seg(s, centre, dirv, w, h0, h1, offv, mat="roof", arch=False):
    def seg(ww, hh0, hh1, mm, oo):
        a = (centre[0] - dirv[0] * ww / 2, centre[1] - dirv[1] * ww / 2)
        b = (centre[0] + dirv[0] * ww / 2, centre[1] + dirv[1] * ww / 2)
        panel_seg(s, a, b, hh0, hh1, mm, oo)
    seg(w + 0.26, h0 - 0.1, h1 + 0.1, "trim", (offv[0] * 0.55, offv[1] * 0.55))
    seg(w, h0, h1, mat, offv)
    if arch:
        seg(w * 0.72, h1, h1 + w * 0.2, mat, offv)
        seg(w * 0.4, h1 + w * 0.2, h1 + w * 0.32, mat, offv)
    seg(0.07, h0, h1, "trim", (offv[0] * 1.35, offv[1] * 1.35))

def rrect(s, cx, cy, ax, ay, L, W, h0, h1, mat="wall", cap="roof"):
    """Rotated rectangle (skew/V-plan masses): segmented walls + cap strips."""
    bx, by = -ay, ax
    cs = [(cx + ax * L / 2 * su + bx * W / 2 * sv,
           cy + ay * L / 2 * su + by * W / 2 * sv)
          for su, sv in ((1, 1), (1, -1), (-1, -1), (-1, 1))]
    nz = max(1, math.ceil((h1 - h0) / 3.4))
    for i in range(4):
        a, b = cs[i], cs[(i + 1) % 4]
        n = max(1, math.ceil(math.hypot(b[0] - a[0], b[1] - a[1]) / 2.6))
        for k in range(n):
            p = (a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n)
            q = (a[0] + (b[0] - a[0]) * (k + 1) / n,
                 a[1] + (b[1] - a[1]) * (k + 1) / n)
            for j in range(nz):
                s.seg(p, q, h0 + (h1 - h0) * j / nz,
                      h0 + (h1 - h0) * (j + 1) / nz, mat)
    if cap:
        n = max(1, math.ceil(L / 3.0))
        for k in range(n):
            t0, t1 = -L / 2 + L * k / n, -L / 2 + L * (k + 1) / n
            pts = [(cx + ax * t + bx * W / 2 * sv, cy + ay * t + by * W / 2 * sv)
                   for t, sv in ((t0, -1), (t1, -1), (t1, 1), (t0, 1))]
            s.B.g.quad(cap, *[P(s.T(*p), h1 + 0.25) for p in pts], u=1, v=1)
    return cs

def build():
    s = UVSculptor(PTS, T, _th)
    floors = ((1.4, 3.8), (4.8, 7.2), (8.2, 10.6), (11.6, 14.0), (14.9, 16.7))
    # stage-5 largest first: full-length glazed box monitor on Building 1;
    # round cone-capped tower deleted, square 22x22ft ashlar stair tower
    # rebuilt at centre of south elevation, aligned with primary entrance.
    block(s, -11, 76, -23, 0, 17.0)                     # Building 1 87x23m
    segwalls(s, -8, 73, -16, -7, 17.45, 20.2, mat="trim")  # box monitor
    flatroof(s, -8, 73, -16, -7, 20.2, t=0.25)
    for k in range(36):  # glazed monitor sides, regular sash rhythm
        u = -6.9 + k * 2.2
        winp(s, "u", -16, u, 1.6, 17.85, 19.9, -0.09)
        winp(s, "u", -7, u, 1.6, 17.85, 19.9, 0.09)
    segwalls(s, 29.2, 35.9, -26.5, -19.8, 0, 19.5)     # stair tower 6.7m sq
    s.roof_hip(29.2, 35.9, -26.5, -19.8, 19.5, 21.0, inset=2.2)
    band2(s, 29.2, 35.9, -26.5, -19.8, 18.85, 19.5, "accent", 0.14)
    for k in range(4):  # machicolations under tower cornice, south face
        u = 30.1 + k * 1.65
        s.box(u - 0.28, u + 0.28, -26.85, -26.5, 18.35, 18.85, mat="accent")
    for h0, h1 in floors:  # south hoist doors + oriel at top level
        winp(s, "u", -26.5, 32.55, 1.6, h0, min(h1, 16.9), -0.09)
    winp(s, "u", -26.5, 32.55, 1.5, 17.2, 18.6, -0.09, arch=True)
    winp(s, "v", 35.9, -23.2, 1.2, 17.2, 18.6, 0.09, arch=True)
    for h0, h1 in floors[1:]:  # east-side tower windows
        winp(s, "v", 35.9, -23.2, 1.1, h0, h1, 0.09)
    _panels(s, "u", -26.5, 32.55, 1.5, 14.55, 15.05, "trim", -0.1)  # 1871 block
    for qx in (29.2, 35.9):
        quoins(s, qx, -26.5, 19.5)
    # west Building 4 loft + Building 4A at 45deg, 68x33ft = 20.7x10.1m
    block(s, -42, -11, -20, 0, 13.6, cornice="accent")
    block(s, -34, -26, -26, -18, 10.0)
    rrect(s, -36, -30, 0.7071, 0.7071, 20.7, 10.1, 0, 13.6, mat="wall")
    for t in (-7, -3.5, 0, 3.5, 7):  # 4A southeast face
        c = (-36 + 0.7071 * t + 3.57, -30 + 0.7071 * t - 3.57)
        for h0, h1 in floors[:4]:
            win_seg(s, c, (0.7071, 0.7071), 1.3, h0, h1, (0.07, -0.07))
    for t in (-2.5, 2.5):  # 4A southwest end
        c = (-43.3 - 0.7071 * t, -37.3 + 0.7071 * t)
        for h0, h1 in floors[:4]:
            win_seg(s, c, (-0.7071, 0.7071), 1.3, h0, h1, (-0.07, -0.07))
    # north wing: Building 2 (5st) + Building 3 (4st, 104x76ft) + Bldg 13 (3st)
    block(s, 13, 36, 0, 14, 17.0, cornice="accent")
    block(s, 13, 36, 14, 47, 13.6, cornice="accent")
    block(s, 22, 35, 47, 76, 10.2, cornice="accent")
    # openings: Building 1 south 19 bays, north segments, east end, basement
    for k in range(19):
        u = -6.5 + k * 4.45
        if abs(u - 32.55) > 4.2:
            for h0, h1 in floors:
                winp(s, "u", -23, u, 1.5, h0, h1, -0.09)
        winp(s, "u", -23, u, 1.1, 0.25, 1.05, -0.09)  # basement
    for u in (-7, -2.5, 2, 6.5, 41, 45.5, 50, 54.5, 59, 63.5, 68, 72.5):
        for h0, h1 in floors:
            winp(s, "u", 0, u, 1.5, h0, h1, 0.09)     # north elevation
    for v in (-19, -14.5, -10, -5.5):
        for h0, h1 in floors:
            winp(s, "v", 76, v, 1.5, h0, h1, 0.09)    # east elevation
        winp(s, "v", 76, v, 1.0, 0.25, 1.0, 0.09)
    winp(s, "u", -23, 32.55, 2.2, 0.1, 3.8, -0.09)    # primary entrance, aligned
    for k in range(7):
        u = -38 + k * 4.2
        for h0, h1 in floors[:4]:
            winp(s, "u", -20, u, 1.4, h0, h1, -0.09)  # Building 4 south
    for k in range(10):
        v = 4 + k * 4.4
        for h0, h1 in floors[:4]:
            winp(s, "v", 36, v, 1.4, h0, h1, 0.09)
            winp(s, "v", 13, v, 1.4, h0, h1, -0.09)
    for k in range(6):
        v = 50 + k * 4.4
        for h0, h1 in floors[:3]:
            winp(s, "v", 35, v, 1.3, h0, h1, 0.09)
            winp(s, "v", 22, v, 1.3, h0, h1, -0.09)
    for u in (25, 28.5, 32):
        for h0, h1 in floors[:3]:
            winp(s, "u", 76, u, 1.3, h0, h1, 0.09)    # Building 13 north end
    # features/materials: corbelled brick cornices, quoins, diamond anchors,
    # machicolation row, floor bands kept regular (regression vs stage-3)
    band2(s, -11, 76, -23, 0, 16.4, 17.0, "accent", 0.14)
    for h in (4.2, 7.6, 11.0, 14.4):
        band2(s, -11, 76, -23, 0, h, h + 0.28, "trim", 0.08)
        anchors(s, "u", -23, [-4.3 + k * 4.45 for k in range(18)], h + 0.55, -0.1)
    for k in range(39):
        u = -9.8 + k * 2.2
        s.box(u - 0.26, u + 0.26, -23.38, -23.05, 15.95, 16.4, mat="accent")
    for qx, qy in ((-11, -23), (76, -23), (76, 0), (-42, -20), (36, 47), (35, 76)):
        quoins(s, qx, qy, 13.6 if qx < 0 or qy > 40 else 17.0)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 17.0m (5 stories)/stair tower 21.0m hip, monitor 20.45m; Overture height 9.57m rejected as ML under-read of 5-story block.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
