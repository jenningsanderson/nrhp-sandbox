#!/usr/bin/env python3
"""Main School, Fairbanks (90001472). Evidence: Three-story reinforced concrete Art Deco 1934, lower floor partly below grade; 4,000sqft gymnasium extending 51ft west centred on rear facade; modelled after Federal Building
Match: named Fairbanks City Hall footprint 2551m2/61.3x59.5m at 0.1m (Main School converted to city hall, identity convergence); three-story school + gym modeled inside merged/too-big footprint. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "90001472"; NAME = 'Main School'
GERS = "9c71ee80-fa9f-4378-af30-571821612b3a"
ANG = 85.4; EAVE = 12.4; TOTAL = 12.9
WALL = [0.82, 0.8, 0.75, 1]; ROOF = [0.45, 0.45, 0.44, 1]; ACCENT = [0.2, 0.22, 0.25, 1]; TEXTURE = "concrete"
ANCHOR = (-147.72119248947368, 64.83972485263158)
WKB = "01030000000100000014000000cb129d65167762c0142bfe4ac2355040def5e340197762c0551a8c6cc2355040d2191879197762c0abe2d759be3550400b838d46197762c0f96e4e80bc3550401dda1198187762c029b407b5ba35504083740c23187762c0b252f7b7ba355040475c5bd3177762c078cab447b9355040d48e2caa0f7762c035a7dc8eba3550407edef9ea0f7762c0c4d155babb35504060dc572f107762c035176eafbb3550409e020583107762c0a5564e31bd355040fb44f9dd0f7762c0ab894f4bbd355040957cec2e107762c02def05c1be3550408f7461ff107762c081bf4ea0be3550407a9cb34f117762c044e68013c0355040987043e7107762c01b7edc23c03550403ca41820117762c014bb6c2ac1355040ad6fbb2b167762c0f75f4260c03550409e85f35f167762c05c81d71dc1355040cb129d65167762c0142bfe4ac2355040"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '9c71ee80-fa9f-4378-af30-571821612b3a', 'version': 1, 'outline': [[-147.721484, 64.8399837], [-147.7218327, 64.8399917], [-147.7218595, 64.8397431], [-147.7218354, 64.8396302], [-147.7217522, 64.8395207], [-147.7216964, 64.8395214], [-147.7216584, 64.8394336], [-147.7206622, 64.8395116], [-147.7206931, 64.839583], [-147.7207257, 64.8395804], [-147.7207656, 64.8396724], [-147.7206869, 64.8396786], [-147.7207255, 64.8397677], [-147.7208249, 64.8397599], [-147.7208632, 64.8398484], [-147.7208134, 64.8398523], [-147.7208405, 64.8399149], [-147.7214564, 64.8398667], [-147.7214813, 64.8399119], [-147.721484, 64.8399837]]},
]
U0, U1, V0, V1 = -20, 20, -9, 9  # main block, footprint UV metres
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
    footprint_from_wkb, uv_transform, ModelSpec, write_model, P)

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def seg_walls(s, u0, u1, v0, v1, h0, h1, sides="NESW", mat="wall"):
    """Walls in ~4m panels so renderers sort openings correctly."""
    if (u1 - u0) >= (v1 - v0):
        n = max(1, int((u1 - u0) / 4) + 1)
        for i in range(n):
            a, b = u0 + (u1 - u0) * i / n, u0 + (u1 - u0) * (i + 1) / n
            sd = "".join(c for c in sides if c in "NS" or (c == "W" and i == 0) or (c == "E" and i == n - 1))
            s.walls(a, b, v0, v1, h0, h1, mat=mat, sides=sd)
    else:
        n = max(1, int((v1 - v0) / 4) + 1)
        for i in range(n):
            a, b = v0 + (v1 - v0) * i / n, v0 + (v1 - v0) * (i + 1) / n
            sd = "".join(c for c in sides if c in "EW" or (c == "S" and i == 0) or (c == "N" and i == n - 1))
            s.walls(u0, u1, a, b, h0, h1, mat=mat, sides=sd)

def proud_windows(s, centre=(0, 0)):
    """Stage-5 lesson: openings as shallow proud boxes offset outward;
    flat polys were diagonal-clipped by centroid-sorted renderers."""
    orig = s.win
    def win(seg, t, w, h0, h1, kind="rect", mat="accent"):
        if kind not in ("rect", "door", "gothic"):
            return orig(seg, t, w, h0, h1, kind, mat)
        cu = seg[0][0] + (seg[1][0] - seg[0][0]) * t
        cv = seg[0][1] + (seg[1][1] - seg[0][1]) * t
        du, dv = seg[1][0] - seg[0][0], seg[1][1] - seg[0][1]
        L = math.hypot(du, dv) or 1; tu, tv = du / L, dv / L
        nu, nv = tv, -tu
        if (cu - centre[0]) * nu + (cv - centre[1]) * nv < 0: nu, nv = -nu, -nv
        def bx(half_w, off, half_d, a, b, m):
            pts = [(cu + nu * (off + sn * half_d) + tu * st * half_w,
                    cv + nv * (off + sn * half_d) + tv * st * half_w)
                   for sn in (-1, 1) for st in (-1, 1)]
            c = [(pts[0], a), (pts[1], a), (pts[3], a), (pts[2], a),
                 (pts[0], b), (pts[1], b), (pts[3], b), (pts[2], b)]
            for f in ((3, 2, 6, 7), (1, 0, 4, 5), (2, 0, 4, 6), (1, 3, 7, 5), (7, 6, 5, 4)):
                s.B.g.quad(m, *[P(s.T(*c[i][0]), c[i][1]) for i in f])
        bx(w / 2 + 0.09, 0.03, 0.09, h0 - 0.07, h1 + 0.07, "trim")
        bx(w / 2, 0.09, 0.09, h0, h1, mat)
        bx(0.035, 0.17, 0.03, h0, h1, "trim")
        if kind == "rect":
            bx(w / 2, 0.17, 0.03, (h0 + h1) / 2 - 0.035, (h0 + h1) / 2 + 0.035, "trim")
    s.win = win


install_panelization(Builder, [True, 1.7])  # panelized walls (painter-sort)


def build():
    s = UVSculptor(PTS, T, _th); proud_windows(s)
    # === stage 1: footprint lock + massing ===
    seg_walls(s, -20, 20, -9, 9, 0, 12.4)
    s.box(-20.25,20.25,-9.25,9.25,12.4,12.9,'roof')
    seg_walls(s, -35.5, -20, -7.5, 7.5, 0, 7.5)
    s.box(-35.75,-19.75,-7.75,7.75,7.5,8.0,'roof')
    # === stage 2: openings/features ===
    for t in [0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955]: s.win(((U0,V1),(U1,V1)),t,1.0,2.2,3.9000000000000004,'rect')
    for t in [0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955]: s.win(((U1,V0),(U0,V0)),t,1.0,2.2,3.9000000000000004,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(((U1,V0),(U1,V1)),t,1.0,2.2,3.9000000000000004,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(((U0,V1),(U0,V0)),t,1.0,2.2,3.9000000000000004,'rect')
    for t in [0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955]: s.win(((U0,V1),(U1,V1)),t,1.0,6.2,7.9,'rect')
    for t in [0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955]: s.win(((U1,V0),(U0,V0)),t,1.0,6.2,7.9,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(((U1,V0),(U1,V1)),t,1.0,6.2,7.9,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(((U0,V1),(U0,V0)),t,1.0,6.2,7.9,'rect')
    for t in [0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955]: s.win(((U0,V1),(U1,V1)),t,1.0,10.0,11.7,'rect')
    for t in [0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955]: s.win(((U1,V0),(U0,V0)),t,1.0,10.0,11.7,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(((U1,V0),(U1,V1)),t,1.0,10.0,11.7,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(((U0,V1),(U0,V0)),t,1.0,10.0,11.7,'rect')
    # === stage 3: materials/refinement ===
    s.band(-20,20,-9,9,11.6,12.4,mat='trim',off=0.09); s.box(-3.4,3.4,9,11.4,0,4.6,'wall'); s.box(-3.8,3.8,8.8,11.8,4.6,5.0,'roof'); [s.win(((-3.4,11.4),(3.4,11.4)),t,1.3,0.1,3.2,'door') for t in (0.28,0.5,0.72)]; [s.win(((-35.5,7.5),(-20,7.5)),t,1.6,3.6,6.2,'rect') for t in (0.2,0.4,0.6,0.8)]

    # stage 5: Art Deco pier/spandrel rhythm, stepped entry surround,
    # roof flagpole over entry (text), gym openings
    for u in range(-18,19,4):
        s.box(u-0.3,u+0.3,8.85,9.35,0,12.4,'trim')
        s.box(u-0.3,u+0.3,-9.35,-8.85,0,12.4,'trim')
    for h in (4.35,8.15,11.95):
        s.band(-20,20,-9,9,h,h+0.42,mat='trim',off=0.1)
    for w,h in ((4.6,5.6),(3.8,6.3),(3.0,7.0)):
        s.box(-w,w,10.9,11.55,0,h,'trim')
    s.column(0,10.2,5.0,10.6,r=0.07)
    [s.win(((-35.5,-7.5),(-20,-7.5)),t,1.6,3.6,6.2,'rect') for t in (0.2,0.4,0.6,0.8)]
    s.win(((-35.5,7.5),(-20,7.5)),0.5,1.6,0.1,3.0,'door')
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix applied; pending independent re-judge"}))
