#!/usr/bin/env python3
"""Penney, J. C., House, Railroad Park, Kemmerer (76001958).
Evidence read/seen: nomination Section 7 + photos (see README). Rectangular barely-two-story gable-roof clapboard house, full-length slope-roof shed extension along back; exterior 30 ft along shed x 25 ft wide x 20 ft to peak; full-width front porch, fancy balustrade, 4 columns, hanging fringe duplicating balustrade; moved 1975 to Railroad Park. Photo: white clapboard, porch across front eave side, gable-end side elevation with upper window + tall narrow windows, shed slope descending to rear.
Match: Top candidate accepted: Overture name J.C. Penney House, 39.5 m from NRHP point (park locator offset), 12.4x6.9 m / 86.7 m2 vs documented 9.1x7.6 m / 69 m2 - footprint longer/narrower (footprintProblem: length +36%, likely porch+shed extension in outline, width -9%); name+park location+form converge. Second candidate 665 m2 rejected as neighbouring commercial block. Anchor unverified; front is the SW eave side (porch across eave side, gable ends at sides, per photo); stage-5 rebuild at documented 30x25 ft.
Local frame u at 60 deg from east. Sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '1590425e-0770-4789-9ebd-7b9bf330a677', 'version': 2, 'outline': [[-110.5366808, 41.7950247], [-110.5367531, 41.7950558], [-110.5368281, 41.7949588], [-110.5367557, 41.7949277], [-110.5366808, 41.7950247]]},
]
import math, sys
from pathlib import Path
REF = "76001958"; NAME = "Penney, J. C., House"
GERS = "1590425e-0770-4789-9ebd-7b9bf330a677"
ANG = 60; EAVE = 4.3; TOTAL = 6.1
WALL = [0.9, 0.88, 0.82, 1]; ROOF = [0.45, 0.43, 0.4, 1]; ACCENT = [0.22, 0.2, 0.18, 1]; TEXTURE = "clapboard"
ANCHOR = (-110.536754425, 41.79499175)
WKB = "0103000000010000000500000008196dfa58a25bc090018f5ec3e54440b4a1ac295aa25bc060bf7163c4e54440b9443f645ba25bc06ed5bf35c1e54440435c94345aa25bc09e17dd30c0e5444008196dfa58a25bc090018f5ec3e54440"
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
    # Stage-5 rebuild at documented proportions: 30 ft (9.1 m) along shed
    # (u, front porch to rear shed, incl. porch) x 25 ft (7.6 m) wide (v,
    # front width) x 20 ft (6.1 m) peak, centred in the longer/narrower
    # 12.4x6.9 m footprint (footprintProblem flagged in README; model not
    # stretched to fill it). Front = -u eave side with full-width porch;
    # gable ends are the v side elevations (photo), shed extension at back.
    # Main barely-two-storey block u -3.0..1.0, eave 4.3, peak 6.1.
    s.walls(-3.0, 1.0, -3.8, 3.8, 0, 4.3)
    s.roof_gable(-3.0, 1.0, -3.8, 3.8, 4.3, TOTAL, axis="v", over=0.3)
    # Rear shed extension u 1.0..4.55: walls to 2.55, slope roof springing
    # at 4.0 (distinct break below main eave, not from near-ridge) to 2.7.
    s.walls(1.0, 4.55, -3.8, 3.8, 0, 2.55, sides="NES")
    s.B.roof_quad("roof", (s.T(0.85, -4.05), 4.05), (s.T(4.8, -4.05), 2.68),
                  (s.T(4.8, 4.05), 2.68), (s.T(0.85, 4.05), 4.05))
    for v in (-3.8, 3.8):  # shed side cheek triangles under slope
        s.B.g.triangle("wall", P(s.T(1.0, v), 2.55), P(s.T(4.55, v), 2.55), P(s.T(1.0, v), 4.0))
    # Full-width front porch u -4.55..-3.0: deck, sloped roof, 4 columns.
    s.box(-4.55, -3.0, -3.8, 3.8, 0, 0.45, "trim")
    s.B.roof_quad("roof", (s.T(-4.75, -4.0), 3.0), (s.T(-2.9, -4.0), 3.45),
                  (s.T(-2.9, 4.0), 3.45), (s.T(-4.75, 4.0), 3.0))
    for v in (-3.45, -1.15, 1.15, 3.45):
        s.box(-4.48, -4.24, v - 0.12, v + 0.12, 0.45, 3.02, "trim")  # square columns, thickened
        s.box(-4.52, -4.2, v - 0.17, v + 0.17, 2.82, 3.02, "trim")   # column capitals
    # Front wall behind porch: door + tall window; no gable window (eave side).
    F = ((-3.0, 3.8), (-3.0, -3.8))
    s.win(F, 0.32, 1.0, 0.45, 2.6, "door"); s.win(F, 0.7, 0.9, 0.85, 2.6)
    # Side elevations (gable ends): upper gable window + tall lower windows
    # in main block and shed extension, regular rhythm (photo).
    for v in (-3.8, 3.8):
        seg = ((-4.55, v), (4.55, v)) if v < 0 else ((4.55, v), (-4.55, v))
        def at(u): return (u - seg[0][0]) / (seg[1][0] - seg[0][0])
        s.win(seg, at(-1.0), 0.85, 4.55, 5.65)      # upper side/gable window
        s.win(seg, at(-1.9), 0.85, 0.9, 2.75)       # tall main-block window
        s.win(seg, at(2.9), 0.85, 0.9, 2.45)        # tall shed-extension window
    s.win(((4.55, -3.8), (4.55, 3.8)), 0.5, 0.85, 0.9, 2.3)  # rear window
    s.band(-3.0, 4.55, -3.8, 3.8, 0, 0.4, mat="trim", off=0.06)  # foundation band
    # Fancy balustrade + hanging fringe, thickened/whitened to read at scale:
    # solid top/bottom rails with closely spaced balusters (trim material).
    def rail(u0, v0, u1, v1, h0, h1, n):
        s.box(min(u0, u1) - 0.05, max(u0, u1) + 0.05, min(v0, v1) - 0.05, max(v0, v1) + 0.05,
              h1 - 0.12, h1, "trim")
        s.box(min(u0, u1) - 0.04, max(u0, u1) + 0.04, min(v0, v1) - 0.04, max(v0, v1) + 0.04,
              h0, h0 + 0.1, "trim")
        for i in range(n):
            f = (i + 0.5) / n; u = u0 + (u1 - u0) * f; v = v0 + (v1 - v0) * f
            s.box(u - 0.045, u + 0.045, v - 0.045, v + 0.045, h0, h1, "trim")
    rail(-4.42, -3.55, -4.42, 3.55, 0.5, 1.3, 25)       # front balustrade
    rail(-4.42, 3.62, -3.05, 3.62, 0.5, 1.3, 6)         # side balustrades
    rail(-3.05, -3.62, -4.42, -3.62, 0.5, 1.3, 6)
    rail(-4.42, -3.55, -4.42, 3.55, 2.45, 2.98, 25)     # hanging fringe, front
    rail(-4.42, 3.62, -3.05, 3.62, 2.45, 2.98, 6)       # hanging fringe, sides
    rail(-3.05, -3.62, -4.42, -3.62, 2.45, 2.98, 6)
    s.steps(((-4.55, 3.8), (-4.55, -3.8)), 0.5, w=1.8, top=0.45, n=3)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, "White clapboard, grey shingle roof, dark openings. Documented 30x25 ft (9.1x7.6 m) incl. porch, eave 4.3 m, peak 20 ft = 6.1 m, porch roof 3.0-3.45 m; centred in 12.4x6.9 m footprint (footprintProblem).")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=3, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "heldReason": "pending-rejudge after stage-5 fix round; documented 9.1x7.6 m model centred in longer/narrower 12.4x6.9 m footprint (footprintProblem), front SW eave side per photo, anchor unverified"}))
