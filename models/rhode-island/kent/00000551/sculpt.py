#!/usr/bin/env python3
"""Rice City Historic District (Boundary Increase) (00000551), Coventry, Kent County, RI.
Evidence: William Carpenter Farm c.1845: 1.5-story, 5-bay, flank-gabled, center-chimney Greek Revival house, wood weatherboard, stone foundation, asphalt roof; two 1-story side additions.
Evidence: Entrance Greek Revival frame, narrow sidelights, paired Victorian brackets; east ell full-width porch with oversize scrolled brackets; west ell repeats main roofline/detailing. Photo 1 south side viewed: white clapboard, dark shingle roofs, centre door, lower ell left, porch right.
Match: Chosen 172b016d score 25.7 dist 14.3m area 262m2, nearest footprint <=25m on Plainfield Pike frontage, flagged assumptive; merged house+ells outline. Rejected 06d13d18 (46.8m) etc. as farm/neighbour buildings. Identity: assumptive, provisional.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 27 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement,
stage-5 judge fix (candidate; see README stage-5 note)."""
import math, sys
from pathlib import Path
REF="00000551"; NAME="Rice City Historic District (Boundary Increase)"; GERS="172b016d-4ff7-4120-ac50-8ab25620d19c"
ANG=27; EAVE=3.4; TOTAL=6.2
WALL=[0.96, 0.95, 0.92]; ROOF=[0.3, 0.29, 0.28]; ACCENT=[0.24, 0.26, 0.28]; TEXTURE="clapboard"
ANCHOR=(-71.78136866, 41.70147543)
FOOTPRINTS=[
 {'gersId': '172b016d-4ff7-4120-ac50-8ab25620d19c', 'version': 4, 'outline': [[-71.7813668, 41.7014514], [-71.7813507, 41.7014303], [-71.7812739, 41.701463], [-71.7812947, 41.7014902], [-71.7812401, 41.7015135], [-71.7813071, 41.701601], [-71.7815315, 41.7015052], [-71.7814714, 41.7014268], [-71.781431, 41.701444], [-71.7814194, 41.7014289], [-71.7813668, 41.7014514]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000880be5e901f251c0e15dd328c9d944403bcd5da601f251c03476d377c8d94440fa6d3e6400f251c0512d228ac9d9444071427cbb00f251c075bb4d6ecad94440b9f479d6fff151c0eb19c231cbd944407da87eef00f251c0a2ebc20fced94440ce52b29c04f251c0aafc21eccad9444099709ea003f251c0db44775ac8d9444028452bf702f251c0dbfcbfeac8d9444070dd83c602f251c011fc146cc8d94440880be5e901f251c0e15dd328c9d94440",-71.78136866,41.70147543)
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
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.0)
    # stage-5 largest first: solid front porch block deleted; main depth
    # shrunk 10m -> 8m; ell ridges parallel to main ridge (axis="u");
    # open full-width porch on the east ell only.
    segwalls(s, -8, 6, 0, 8, 0, 3.4, step=2.0)          # main 14x8m, 5 bays
    s.roof_gable(-8, 6, 0, 8, 3.4, 6.2, axis="u")
    segwalls(s, -11, -8, 1, 7, 0, 2.9, step=2.0)        # west ell
    s.roof_gable(-11, -8, 1, 7, 2.9, 4.5, axis="u")
    segwalls(s, 6, 11, 0, 6.5, 0, 2.9, step=2.0)        # east ell
    s.roof_gable(6, 11, 0, 6.5, 2.9, 4.4, axis="u")
    # open east-ell porch: deck, columns, shed roof, scrolled brackets
    s.box(6, 11, -2.0, 0, 0, 0.28, mat="trim")
    for u in (6.4, 8.5, 10.6):
        s.column(u, -1.75, 0.28, 2.35, r=0.09)
        s.box(u - 0.38, u + 0.38, -1.98, -1.52, 1.92, 2.35, mat="trim")
        s.box(u - 0.22, u + 0.22, -1.92, -1.58, 1.62, 1.92, mat="trim")
    s.roof_shed_v(6, 11, -2.0, 0, 2.35, 2.95)
    s.rail(((6.4, -1.75), (10.6, -1.75)), 0.28, 1.0, n=11)
    # openings: centre door + sidelights freed, 4 south windows
    for u in (-6.6, -3.8, 1.8, 4.6):
        winp(s, "u", 0, u, 1.0, 1.0, 2.6, -0.09, mat="accent")
    winp(s, "u", 0, -1, 1.15, 0.1, 2.7, -0.09, mat="accent")
    for u in (-1.95, -0.05):  # narrow sidelights
        _panels(s, "u", 0, u, 0.42, 0.35, 2.7, "trim", -0.05)
        _panels(s, "u", 0, u, 0.3, 0.45, 2.6, "accent", -0.09)
    s.box(-2.35, 0.35, -0.42, 0, 2.78, 3.02, mat="trim")  # door-head hood
    for u in (-2.05, 0.05):  # paired Victorian brackets
        s.box(u - 0.13, u + 0.13, -0.4, 0, 2.3, 2.78, mat="trim")
        s.box(u - 0.09, u + 0.09, -0.3, 0, 2.02, 2.3, mat="trim")
    s.steps(((-8, 0), (6, 0)), 0.5, w=1.8, top=0.35, n=2)
    for u in (-6.6, -3.8, -1, 1.8, 4.6):  # north 5 bays
        winp(s, "u", 8, u, 1.0, 1.0, 2.6, 0.09, mat="accent")
    winp(s, "v", -8, 4, 0.9, 3.8, 5.0, -0.09, mat="accent")   # attic gables
    winp(s, "v", 6, 4, 0.9, 3.8, 5.0, 0.09, mat="accent")
    winp(s, "u", 1, -9.5, 1.0, 0.9, 2.4, -0.09, mat="accent")  # west ell
    winp(s, "v", -11, 4, 1.0, 0.9, 2.4, -0.09, mat="accent")
    for u in (7.4, 9.6):  # east ell, behind open porch
        winp(s, "u", 0, u, 1.0, 0.9, 2.4, -0.09, mat="accent")
    winp(s, "v", 11, 3.2, 1.0, 0.9, 2.4, 0.09, mat="accent")
    # materials: white clapboard, stone-grey foundation, cornice, chimney
    for rect in ((-8, 6, 0, 8), (-11, -8, 1, 7), (6, 11, 0, 6.5)):
        band2(s, *rect, 0, 0.45, "accent", 0.08)
    band2(s, -8, 6, 0, 8, 3.15, 3.4, "trim", 0.1)
    s.chimney(-1, 4, 5.4, 7.0, w=0.9, mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.4m/ridge 6.2m from 1.5 stories in photo; Overture height 4.73m is ML mid-roof read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
