#!/usr/bin/env python3
"""Fossil Oregon Short Line Depot, Approx. .4 mi. WNW. of the Jct. of US 30 & Cty. Rd. 300, Kemmerer (13000919).
Evidence read/seen: nomination Section 7 + photos (see README). 24x80 ft (7.3x24.4 m) single-story wood-frame depot, stone foundation, clapboard, side-gable cedar-shingle roof, 2 brick chimneys, 4-over-4 windows; north facade 8 bays, projecting gabled ticketing pavilion just east of center (2 windows N, 1 each side), public entry+window west of pavilion, large sliding freight door west end, 2 windows + entry east (residential), broad overhanging eave, wood sill course; west deck + sliding freight door + loft opening; south 4 bays, off-center raised door, 3 windows; east 2 windows. Photos in Text PDF (2012): mustard-yellow north facade, weathered brown other elevations, grey shingles.
Match: Top candidate accepted: exact Overture name, 6.5 m from NRHP point, 26.8x9.4 m / 252 m2 vs documented 24.4x7.3 m / 178 m2 plus pavilion projection and broad eaves - footprint somewhat oversize (footprintProblem: area +42%, likely eaves/pavilion/deck in outline) but name+place+form converge. Anchor unverified.
Local frame u at -7 deg from east. Sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '1013b721-ce99-441d-92c4-f0a4d6e8310e', 'version': 1, 'outline': [[-110.7263939, 41.8168266], [-110.7267143, 41.8168565], [-110.7267235, 41.8167715], [-110.7264, 41.816744], [-110.7263939, 41.8168266]]},
]
import math, sys
from pathlib import Path
REF = "13000919"; NAME = "Fossil Oregon Short Line Depot"
GERS = "1013b721-ce99-441d-92c4-f0a4d6e8310e"
ANG = -7; EAVE = 3.5; TOTAL = 6.4
WALL = [0.76, 0.6, 0.3, 1]; ROOF = [0.42, 0.38, 0.33, 1]; ACCENT = [0.45, 0.32, 0.2, 1]; TEXTURE = "clapboard"  # wall=mustard north, accent=weathered brown S/W/E+chimneys
ANCHOR = (-110.72655792500001, 41.81679965)
WKB = "01030000000100000005000000e420d73c7dae5bc05ec026c68de844404602b27c82ae5bc03483f8c08ee84440056f48a382ae5bc00667f0f78be844401ff46c567dae5bc0249a40118be84440e420d73c7dae5bc05ec026c68de84440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder, [True, 2.4])
PTS = footprint_from_wkb(WKB, *ANCHOR)
_T0, _th = uv_transform(ANG)
def T(u, v): return _T0(u, v)

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4, shed_v_step=30.0)
    s.B.c = s.T(0, 0)
    # Documented 24.4x7.3 m plan centred in 26.8x9.4 m footprint; pavilion
    # projection (to v=5.0), west freight deck (to u=-14.0) and broad eaves
    # explain most of the +42% footprint area (footprintProblem flagged).
    s.walls(-12.2, 12.2, -3.65, 3.65, 0, EAVE)  # mustard wall material = north facade
    # Elevation-specific colour (stage 5): weathered-brown overlay on S/W/E.
    s.seg((12.2, -3.65), (-12.2, -3.65), 0, EAVE, "accent", off=0.03)   # south
    s.seg((12.2, -3.65), (12.2, 3.65), 0, EAVE, "accent", off=0.03)     # east gable end wall
    s.seg((-12.2, 3.65), (-12.2, -3.65), 0, EAVE, "accent", off=0.03)   # west gable end wall
    # Broad-but-rectangular eave (overhang trimmed 0.7 -> 0.45, stage 5).
    s.roof_gable(-12.2, 12.2, -3.65, 3.65, EAVE, 5.7, axis="u", over=0.45, gable="accent")  # brown gable ends
    # Ticketing pavilion just east of centre, roof integrated into main slope:
    # pavilion ridge/eaves run back to v=2.7, intersecting the main roof plane.
    s.walls(0.5, 4.5, 3.65, 5.0, 0, EAVE, sides="NEW")
    s.roof_gable(0.5, 4.5, 2.7, 5.0, EAVE, 5.35, axis="v", over=0.4)
    N = ((-12.2, 3.65), (12.2, 3.65)); S = ((12.2, -3.65), (-12.2, -3.65))
    def W(seg, u, w, h0, h1, kind="rect", mat="trim"):
        # Boarded 4-over-4 openings: pale boards (trim) with regular frames.
        a, b = seg
        t = ((u - a[0]) / (b[0] - a[0])) if b[0] != a[0] else ((u - a[1]) / (b[1] - a[1]))
        s.win(seg, t, w, h0, h1, kind, mat=mat)
    W(N, -9.8, 2.5, 0.25, 2.95, "door")   # sliding freight door, west end of facade
    W(N, -5.6, 0.95, 1.15, 2.85); W(N, -2.6, 1.05, 0.25, 2.75, "door")  # window + public entry W of pavilion
    W(N, 6.3, 0.95, 1.15, 2.85); W(N, 8.3, 1.05, 0.25, 2.75, "door"); W(N, 10.3, 0.95, 1.15, 2.85)  # residential E
    PN = ((0.5, 5.0), (4.5, 5.0)); W(PN, 1.5, 0.9, 1.15, 2.85); W(PN, 3.5, 0.9, 1.15, 2.85)
    s.win(((0.5, 5.0), (0.5, 3.65)), 0.5, 0.9, 1.15, 2.85, mat="trim")
    s.win(((4.5, 3.65), (4.5, 5.0)), 0.5, 0.9, 1.15, 2.85, mat="trim")
    W(S, 4.0, 1.0, 0.45, 2.8, "door"); W(S, 0.8, 0.95, 1.15, 2.85); W(S, -2.4, 0.95, 1.15, 2.85); W(S, 7.4, 0.95, 1.15, 2.85)
    E = ((12.2, -3.65), (12.2, 3.65)); s.win(E, 0.32, 0.95, 1.15, 2.85, mat="trim"); s.win(E, 0.68, 0.95, 1.15, 2.85, mat="trim")
    Wd = ((-12.2, 3.65), (-12.2, -3.65)); s.win(Wd, 0.5, 2.3, 0.25, 2.9, "door"); s.win(Wd, 0.5, 1.1, 3.7, 4.9, mat="trim")
    # Brick chimneys enlarged to photo section/height (stage 5).
    s.chimney(-4.5, 0, 4.6, TOTAL, w=0.78, mat="accent"); s.chimney(6.5, 0, 4.6, TOTAL, w=0.78, mat="accent")
    s.band(-12.2, 12.2, -3.65, 3.65, 0, 0.55, mat="trim", off=0.07)    # stone foundation (pale)
    s.band(-12.2, 12.2, -3.65, 3.65, 0.85, 1.02, mat="accent", off=0.05)  # wood sill course
    s.box(-14.0, -12.2, -2.6, 2.6, 0, 0.45, "trim")  # west freight deck
    for u in (-12.2, 0.5, 4.5, 12.2):
        s.box(u - 0.09, u + 0.09, 3.56, 3.74, 0.55, EAVE, "trim")  # corner boards, north
    s.steps(((-12.2, 3.65), (12.2, 3.65)), 0.70, w=1.8, top=0.3, n=2)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, "Mustard-yellow clapboard north facade only, weathered-brown S/W/E, grey cedar shingles, stone-grey foundation, pale boarded 4-over-4 openings. Eave 3.5 m, ridge 5.7 m, brick chimneys 6.4 m (photo proportion; no documented height).")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=3, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "heldReason": "pending-rejudge after stage-5 fix round; exact-name match, documented 24.4x7.3 m plan centred in 26.8x9.4 m footprint (+42% area, footprintProblem: pavilion/deck/eaves in outline), anchor unverified"}))
