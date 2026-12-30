#!/usr/bin/env python3
"""MANUAL bespoke model: Lenox Flats, Missoula (00000874).

Read nomination Section 7 + continuation pp.1-3
(.cache-nrhp-text/00000874.txt) and viewed Photos PDF pp.1,3,5,7,9
(exterior; pp.11,13 interior) (cache-first, no NPS fetch). NOT the
generic generator; no photo textures.
Evidence: "rectangular, three story, masonry commercial building, with a
flat roof, and a rubble foundation"; primary south (Broadway) and east
facades "stretcher bond, red brick"; south "symmetrically organized into
four bays", street-level storefronts (four doorways, three large plate
glass windows with horizontal upper lights, eastern pair of original
window units, narrow horizontal transoms), concrete walkway/steps/ramp;
"flat arches and concrete sills", 1/1 double-hung wood windows;
"cornice consists of plain wood upper fascia and ornamental corbelled
dentilation over stretcher belt courses"; north "exterior post-and-beam
three-story balcony with stairs, landings and walkways", 6x6 posts, shed
roof, 2x2 balustrade, west-end stairway; north street level eleven
window openings (eight historic, two glass-block infill, one brick
infill) + four entryways (two west, two east, transoms), second story
eight openings (two retrofitted doors at ends), third eight (one east
door); east end "dominated by a centered, two-story wooden porch", two
Doric columns on 10'x10' bases (text; photo p.7 slimmer), shed roof
exposed rafters, second-story 4x4 posts + balustrade + centered door,
wide 5'x3' windows first/second floors with diamond-leaded transoms
first floor, third-floor windows matching other facades; "flat, stepped,
parapeted roof has interior chimneys and skylights, and a white
membrane-like roofing". West end nearly blank, one window column
(photo p.3). Neighbors in photo p.5 are not the subject.
Footprint: Overture GERS a6b96fff-21e7-499e-b923-e346d5ab9629 (OSM
w767763090), 30.87 x 11.23 m rectangle; east porch + north balcony
project beyond it as photographed - FLAGGED (footprint is the masonry
block only). Local frame: u = metres east along south facade from west
end, w = metres north from south wall. Height: parapet 10.3 m from
photo p.1 facade ratio (height/length ~0.33) + three stories; Overture
ML 8.06 m superseded (too low for 3 stories + parapet).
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
 {'gersId':'a6b96fff-21e7-499e-b923-e346d5ab9629','version':2,
  'outline':[[-113.9969937,46.8732748],[-113.9973673,46.8733837],[-113.9974255,46.8732903],[-113.9970519,46.8731814],[-113.9969937,46.8732748]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "00000874", "a6b96fff-21e7-499e-b923-e346d5ab9629"
PARAPET = 10.3
D, W = 30.87, 11.23  # length east, depth north

class SB(Builder):
    ref = None
    def outward(self, a, b):
        n, L = super().outward(a, b)
        if self.ref is not None:
            mid = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]
            if (mid[0] - self.ref[0]) * n[0] + (mid[1] - self.ref[1]) * n[1] < 0:
                n = [-n[0], -n[1]]
        return n, L

def build():
    pts, _ = footprint(GERS)
    B = SB(pts); g = B.g
    o = pts[2]  # SW corner
    ux, uy = pts[3][0] - o[0], pts[3][1] - o[1]
    L = math.hypot(ux, uy); ux, uy = ux / L, uy / L
    wx, wy = -uy, ux
    if (pts[1][0] - o[0]) * wx + (pts[1][1] - o[1]) * wy < 0:
        wx, wy = -wx, -wy
    def F(u, w): return [o[0] + ux * u + wx * w, o[1] + uy * u + wy * w]
    C = F(D / 2, W / 2)
    def beam(u0, w0, u1, w1, h0, h1, mat="trim", thick=0.12):
        a, b = F(u0, w0), F(u1, w1)
        yaw = math.atan2(-(b[1] - a[1]), b[0] - a[0])
        g.box(mat, [(a[0] + b[0]) / 2, (h0 + h1) / 2, -(a[1] + b[1]) / 2],
              [math.hypot(b[0] - a[0], b[1] - a[1]), h1 - h0, thick], yaw=yaw)
    def post(u, w, h0, h1, s=0.16, mat="accent"):
        p = F(u, w); g.box(mat, [p[0], (h0 + h1) / 2, -p[1]], [s, h1 - h0, s])
    def slab(u0, u1, w0, w1, h0, h1, mat="accent"):
        # axis-aligned-in-frame box via 4 walls + top quad (rotated frame)
        B.ref = F((u0 + u1) / 2, (w0 + w1) / 2)
        for a, b in [((u0, w0), (u1, w0)), ((u1, w0), (u1, w1)),
                     ((u1, w1), (u0, w1)), ((u0, w1), (u0, w0))]:
            B.wall(F(*a), F(*b), h1, mat, h0, 0.0)
        B.ref = None
        B.roof_quad(mat, (F(u0, w0), h1), (F(u1, w0), h1), (F(u1, w1), h1), (F(u0, w1), h1))

    # masonry block + rubble foundation
    B.ref = C
    for a, b in [((0, 0), (D, 0)), ((D, 0), (D, W)), ((D, W), (0, W)), ((0, W), (0, 0))]:
        B.wall(F(*a), F(*b), 0.65, "roof", 0.0, 0.05)
        B.wall(F(*a), F(*b), PARAPET, "wall", 0.65, 0.0)
        # cornice: belt courses + dentil band + fascia cap
        B.strip(F(*a), F(*b), 9.35, 9.58, "wall", 0.13)
        B.strip(F(*a), F(*b), 10.02, PARAPET, "trim", 0.17)
    B.ref = None
    # dentils around south + east (primary facades)
    for (a, b, n) in [((0, 0), (D, 0), 52), ((D, 0), (D, W), 19)]:
        B.ref = C
        for i in range(n):
            B.poly(F(*a), F(*b), (i + 0.5) / n, 0.24,
                   [(-.5, 9.62), (.5, 9.62), (.5, 9.98), (-.5, 9.98)], "trim", 0.16)
        B.ref = None
    # stepped parapet caps at ends + flat white membrane roof + chimneys/skylights
    slab(0.35, D - 0.35, 0.35, W - 0.35, 9.9, 10.02, "trim")
    for u in (7.0, 23.0):
        slab(u - 0.45, u + 0.45, W / 2 - 0.45, W / 2 + 0.45, 10.0, 11.0, "wall")
    for u in (12.0, 19.0):
        slab(u - 0.8, u + 0.8, W / 2 - 0.6, W / 2 + 0.6, 10.02, 10.32, "accent")

    bays = [3.86 + i * 7.72 for i in range(4)]
    win_u = [c + d for c in bays for d in (-1.18, 1.18)]  # 8 upper bays
    # SOUTH facade
    S = (F(0, 0), F(D, 0)); B.ref = C
    for u in win_u:
        for h0, h1 in [(4.55, 6.65), (7.55, 9.25)]:
            B.rect(*S, u / D, 0.98, h0, h1)
            B.poly(*S, u / D, 1.28, [(-.5, h1 + 0.03), (.5, h1 + 0.03),
                                     (.5, h1 + 0.2), (-.5, h1 + 0.2)], "wall", 0.1)
    # ground storefront sequence west->east (photo p.1 + text counts)
    ground = [("plate", 2.7), ("plate", 6.4), ("door2", 10.1), ("plate", 13.9),
              ("plate2", 18.6), ("door2", 22.3), ("doorwin", 25.9), ("pair", 28.9)]
    for kind, u in ground:
        if kind.startswith("plate"):
            B.rect(*S, u / D, 2.5, 0.75, 3.35, mullions=1 if kind == "plate2" else 0)
            B.rect(*S, u / D, 2.5, 3.48, 3.78)  # horizontal transom
        elif kind == "door2":
            B.door(*S, u / D, w=1.7, h0=0.35, h1=3.0, double=True, transom=True)
        elif kind == "doorwin":
            B.door(*S, (u - 0.8) / D, w=1.0, h0=0.35, h1=3.0, transom=True)
            B.rect(*S, (u + 0.85) / D, 1.1, 0.95, 3.1)
        else:  # eastern original pair
            for du in (-0.75, 0.75):
                B.rect(*S, (u + du) / D, 1.05, 1.15, 3.2)
    B.ref = None
    beam(-0.2, -0.85, D + 0.2, -0.85, 0.0, 0.3, "trim", 1.7)  # concrete walkway
    for u in (10.1, 22.3):  # entry steps
        beam(u - 1.1, -1.75, u + 1.1, -1.75, 0.0, 0.18, "trim", 0.55)

    # NORTH facade fenestration (behind balcony)
    N = (F(D, W), F(0, W)); B.ref = C
    def nt(u): return (D - u) / D
    for i, u in enumerate(win_u):
        if i in (0, 7):  # 2nd-floor end doors to balcony
            B.door(*N, nt(u), w=0.95, h0=3.65, h1=5.85, transom=False)
        else:
            B.rect(*N, nt(u), 0.98, 4.55, 6.65)
        if i == 7:  # 3rd-floor east door
            B.door(*N, nt(u), w=0.95, h0=6.85, h1=9.05, transom=False)
        else:
            B.rect(*N, nt(u), 0.98, 7.55, 9.25)
    for i, u in enumerate([2.2 + i * 2.65 for i in range(11)]):
        if i in (3, 7):  # glass-block infill
            B.poly(*N, nt(u), 1.0, [(-.5, 1.1), (.5, 1.1), (.5, 3.1), (-.5, 3.1)], "trim", 0.06)
        elif i == 5:  # brick infill
            B.poly(*N, nt(u), 1.0, [(-.5, 1.1), (.5, 1.1), (.5, 3.1), (-.5, 3.1)], "wall", 0.06)
        else:
            B.rect(*N, nt(u), 0.98, 1.1, 3.1)
    for u in (1.2, 4.6, 26.4, 29.7):  # four entryways, two each end
        B.door(*N, nt(u), w=0.95, h0=0.3, h1=2.55, transom=True)
    B.ref = None

    # north three-story balcony: decks, posts, balustrades, shed roof, stairs
    for deck_h in (3.55, 6.75):
        slab(0.4, D - 0.4, W, W + 1.75, deck_h - 0.22, deck_h, "accent")
        beam(0.4, W + 1.68, D - 0.4, W + 1.68, deck_h + 0.95, deck_h + 1.05, "accent", 0.09)
        beam(0.4, W + 1.68, D - 0.4, W + 1.68, deck_h + 0.45, deck_h + 0.52, "accent", 0.07)
        for i in range(61):
            post(0.55 + i * (D - 1.1) / 60, W + 1.68, deck_h, deck_h + 0.98, 0.055)
    for i in range(9):  # 6x6 support posts ground->roof
        post(0.7 + i * (D - 1.4) / 8, W + 1.62, 0.0, 9.75, 0.19)
    B.roof_quad("roof", (F(0.2, W - 0.15), 10.05), (F(D - 0.2, W - 0.15), 10.05),
                (F(D - 0.2, W + 2.0), 9.72), (F(0.2, W + 2.0), 9.72))  # shed roof
    def stair(u_from, u_to, h_from, h_to):
        steps = 12
        for i in range(steps):
            u = u_from + (u_to - u_from) * (i + 0.5) / steps
            h = h_from + (h_to - h_from) * (i + 0.5) / steps
            beam(u, W + 0.25, u, W + 1.6, h - 0.09, h, "accent", 0.34)
        for w in (W + 0.3, W + 1.6):
            g.quad("accent", P(F(u_from, w), h_from + 0.95), P(F(u_to, w), h_to + 0.95),
                   P(F(u_to, w), h_to + 1.05), P(F(u_from, w), h_from + 1.05))
    stair(6.2, 0.9, 0.25, 3.55)    # west-end stair (text, photo p.3)
    stair(D - 6.2, D - 0.9, 0.25, 3.55)   # east stair (photo p.9)
    stair(D - 0.9, D - 6.2, 3.55, 6.75)   # east upper flight (photo p.9)

    # EAST end: wide windows + centered two-story porch
    E = (F(D, 0), F(D, W)); B.ref = C
    for w in (1.9, 5.62, 9.35):
        B.rect(*E, w / W, 0.98, 7.55, 9.25)
    for w in (1.9, 9.35):
        B.rect(*E, w / W, 1.55, 1.15, 3.05, mullions=1)   # wide ground, leaded transom
        B.rect(*E, w / W, 1.55, 3.18, 3.52)
        B.rect(*E, w / W, 1.55, 4.55, 6.35, mullions=1)   # wide second
    B.door(*E, 0.5, w=1.1, h0=0.35, h1=2.85, transom=False)
    B.door(*E, 0.5, w=0.95, h0=3.7, h1=5.9, transom=False)  # upper porch door
    B.ref = None
    # porch structure projecting east (beyond footprint, flagged)
    slab(D, D + 1.95, 3.0, 8.25, 0.0, 0.35, "trim")          # porch floor
    slab(D, D + 1.95, 3.0, 8.25, 3.45, 3.68, "accent")       # upper deck
    for w in (3.35, 7.9):  # Doric columns on bases (photo p.7)
        slab(D + 1.45, D + 2.05, w - 0.3, w + 0.3, 0.35, 0.85, "trim")
        p = F(D + 1.75, w)
        g.cylinder("trim", [p[0], 0.85, -p[1]], 0.17, 2.45, segments=12)
        slab(D + 1.45, D + 2.05, w - 0.3, w + 0.3, 3.28, 3.45, "trim")
        post(D + 1.78, w, 3.68, 6.75, 0.15, "trim")          # upper 4x4 posts
    beam(D + 1.85, 3.1, D + 1.85, 8.15, 4.55, 4.65, "accent", 0.08)  # balustrade
    for i in range(17):
        post(D + 1.85, 3.25 + i * 4.75 / 16, 3.68, 4.6, 0.05)
    B.roof_quad("roof", (F(D - 0.15, 2.55), 7.55), (F(D - 0.15, 8.7), 7.55),
                (F(D + 2.3, 8.7), 6.78), (F(D + 2.3, 2.55), 6.78))  # shed roof
    for i in range(7):  # exposed rafter tails
        w = 3.1 + i * 0.82
        beam(D + 1.55, w, D + 2.3, w, 6.72, 6.84, "accent", 0.09)
    beam(D + 0.6, 4.7, D + 0.6, 6.55, 0.0, 0.18, "trim", 1.1)  # entry steps
    # WEST end: single window column (photo p.3), otherwise blank
    Wf = (F(0, W), F(0, 0)); B.ref = C
    for h0, h1 in [(4.55, 6.65), (7.55, 9.25)]:
        B.rect(*Wf, (W - 6.8) / W, 0.98, h0, h1)
    B.ref = None
    return B

def main():
    B = build()
    result = write_model(REF, "Lenox Flats", GERS, B,
        wall=[0.67, 0.39, 0.29, 1], roof=[0.36, 0.34, 0.32, 1],
        accent=[0.30, 0.25, 0.20, 1], eave=PARAPET, total=11.0,
        note="Manual model from nomination Section 7 + Photos pp.1,3,5,7,9; red brick 3-story, south 4 bays/8 upper windows, dentil cornice, east 2-story porch and north 3-story balcony projecting beyond masonry footprint (flagged); parapet 10.3m photo ratio, chimneys 11.0m; Overture ML 8.06m superseded.",
        texture="brick")
    print(result)

if __name__ == "__main__":
    main()

# --- county-package candidate tail (Montana redo group D, 2026-12-29) ---
# Legacy bespoke script above writes its final model to a legacy path
# (by-gers/<GERS>/model.gltf, county models-by-gers/<GERS>.gltf, or
# public/models/montana/<REF>.gltf). pipeline.county_package's legacy
# adapter looks for candidate.gltf beside sculpt.py first; without it, it
# either fails or silently packages the alphabetically-first county
# models-by-gers/*.gltf (another building's model -- observed in Madison:
# 86002933 packaged 85003380's geometry). Copy THIS building's freshest
# just-written model to candidate.gltf. Geometry/evidence unchanged;
# stages remain honestly legacy single-stage (builder labels 3/4/5).
def _county_package_candidate():
    import shutil as _sh, time as _time
    from pathlib import Path as _P
    _here = _P(__file__).resolve().parent
    _repo = next(q for q in _here.parents if (q / "pipeline/sculpt_lib.py").exists())
    _cands = [
        _repo / "models/montana/by-gers/a6b96fff-21e7-499e-b923-e346d5ab9629/model.gltf",
        _here.parent / "models-by-gers/a6b96fff-21e7-499e-b923-e346d5ab9629.gltf",
        _repo / "public/models/montana/00000874.gltf",
        _here / "model.gltf",
        _here / "00000874.gltf",
        _here / "a6b96fff-21e7-499e-b923-e346d5ab9629.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 00000874 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 00000874 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
