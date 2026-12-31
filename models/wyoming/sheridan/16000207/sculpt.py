#!/usr/bin/env python3
"""Robinson-Smith House, 520 South Brooks St, Sheridan (16000207).
Evidence: nomination Section 7 read; embedded 2015 photos viewed (Photos PDF
not digitized separately). 1909 American Foursquare, 3 stories + basement,
front (east) full-width porch on 12 round columns, 3 ft eave overhang with
knee brackets/dentils, cedar clapboard (sage green in photos, white trim),
hip roof with dormers E/S/N (east dormer 3 windows), south bay window,
blond brick chimney east of south bay. Match: point-in-footprint 0bfd887f
(82.9 m2, 12.2x7.2 m) REJECTED as far too small for 1,400 sq ft/floor +
350 sq ft porch; reassigned to named 04768a16 'Robinson-Smith House'
(251.5 m2, 16.5x15.7 m, 30.4 m from NRHP point) - name + published coords
44.79222,-106.95750 convergence; footprint oversize vs stated areas
(footprintProblem), house modelled inside it, anchor unverified.
u=east, v=north, front +u. No arguments; writes candidate.gltf. No generator."""
FOOTPRINTS=[
 {'gersId': '04768a16-2f0d-454f-a87a-22de4df9c64a', 'version': 2, 'outline': [[-106.9574627, 44.7925003], [-106.9576672, 44.7924991], [-106.9576655, 44.7923592], [-106.957461, 44.7923604], [-106.9574627, 44.7925003]]},
]
import math, sys
from pathlib import Path

REF = "16000207"; NAME = "Robinson--Smith House"
GERS = "04768a16-2f0d-454f-a87a-22de4df9c64a"
ANG = 0; EAVE = 6.6; TOTAL = 9.3
WALL = [0.42, 0.52, 0.44, 1]; ROOF = [0.23, 0.3, 0.26, 1]
ACCENT = [0.62, 0.42, 0.3, 1]; TEXTURE = "clapboard"
ANCHOR = (-106.9575641, 44.79242975)
WKB = "01030000000100000005000000f3e8a11147bd5ac0fc485ba670654640ec1c5e6b4abd5ac0024e4a9c706546407bc03c644abd5ac0a557b9066c654640828c800a47bd5ac09f52ca106c654640f3e8a11147bd5ac0fc485ba670654640"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4, shed_v_step=30.0)
    # Main Foursquare block (11 x 12 m) inside the oversize named footprint,
    # hip roof with wide eaves, full-width east porch volume, south bay.
    s.walls(-6.5, 4.5, -6.0, 6.0, 0, EAVE)
    s.roof_hip(-6.5, 4.5, -6.0, 6.0, EAVE, TOTAL, inset=3.2, over=0.9)
    s.walls(4.5, 7.3, -6.0, 6.0, 0, 0.9, sides="NEW")          # porch deck/piers zone
    s.roof_shed_u(4.3, 7.6, -6.3, 6.3, 4.15, 3.55, over=0.25)  # porch roof
    s.walls(-2.5, 1.5, -7.2, -6.0, 0, 3.4, sides="SEW")        # south bay
    s.band(-2.5, 1.5, -7.2, -6.0, 3.22, 3.45, mat="trim", off=0.12)  # bay dentil cap
    s.roof_hip(-2.5, 1.5, -7.2, -6.0, 3.45, 4.3, inset=1.0, over=0.45)
    # Blond brick chimney east of bay: broad base, stone shoulder, narrower stack.
    s.box(2.85, 3.95, -6.75, -5.65, 0, 4.2, "accent")
    s.box(2.75, 4.05, -6.85, -5.55, 4.2, 4.48, "trim")         # carved stone shoulder
    s.box(3.0, 3.8, -6.6, -5.8, 4.48, 9.55, "accent")
    # Porch columns on piers (12 round columns: 6 front, returns at sides).
    for v in (-5.6, -3.4, -1.2, 1.2, 3.4, 5.6):
        s.box(6.8, 7.5, v - 0.42, v + 0.42, 0, 1.05, "wall")   # solid porch piers
        s.box(6.74, 7.56, v - 0.48, v + 0.48, 1.05, 1.18, "trim")
        s.column(7.15, v, 1.18, 3.55, r=0.24)                  # massive round columns
    for u in (5.3, 6.2):
        for v in (-5.85, 5.85):
            s.column(u, v, 1.05, 3.55, r=0.22)
    # East front: oak door with sidelights centre, 2 windows floor 1, 3 floor 2.
    s.win(((4.5, -6.0), (4.5, 6.0)), 0.5, 1.15, 0.9, 3.25, "door", mat="accent")
    for t in (0.42, 0.58):
        s.win(((4.5, -6.0), (4.5, 6.0)), t, 0.4, 1.2, 3.1, mat="roof")
    for t in (0.18, 0.82):
        s.win(((4.5, -6.0), (4.5, 6.0)), t, 1.15, 1.35, 3.15, mat="roof")
    for t in (0.2, 0.5, 0.8):
        s.win(((4.5, -6.0), (4.5, 6.0)), t, 1.05, 4.35, 6.15, mat="roof")
    # South: bay windows, chimney flankers, 3 upper windows.
    s.win(((-2.5, -7.2), (1.5, -7.2)), 0.5, 1.7, 1.1, 3.0, mat="roof")
    for seg in (((-2.5, -6.0), (-2.5, -7.2)), ((1.5, -7.2), (1.5, -6.0))):
        s.win(seg, 0.5, 0.85, 1.1, 3.0, mat="roof")
    for t in (0.12, 0.88):
        s.win(((4.5, -6.0), (-6.5, -6.0)), t, 0.9, 1.35, 3.1, mat="roof")
    for t in (0.22, 0.5, 0.78):
        s.win(((4.5, -6.0), (-6.5, -6.0)), t, 1.0, 4.35, 6.15, mat="roof")
    # North: 3 lower, 2 upper. West rear: 2 doors + 2 windows lower, 4 upper.
    for t in (0.25, 0.5, 0.75):
        s.win(((-6.5, 6.0), (4.5, 6.0)), t, 1.0, 1.35, 3.15, mat="roof")
    for t in (0.32, 0.68):
        s.win(((-6.5, 6.0), (4.5, 6.0)), t, 1.0, 4.35, 6.15, mat="roof")
    for t in (0.18, 0.82):
        s.win(((-6.5, 6.0), (-6.5, -6.0)), t, 1.0, 0.55, 2.75, "door", mat="accent")
    for t in (0.4, 0.62):
        s.win(((-6.5, 6.0), (-6.5, -6.0)), t, 1.1, 1.35, 3.0, mat="roof")
    for t in (0.16, 0.39, 0.62, 0.85):
        s.win(((-6.5, 6.0), (-6.5, -6.0)), t, 0.95, 4.35, 6.1, mat="roof")
    # Dormers set INTO the hip slopes (fronts inside the wall planes, not
    # beyond them): sage clapboard faces/cheeks, white trim, dark windows.
    def dormer_e(u_front, v_c, w, nwin):
        s.walls(u_front - 2.0, u_front, v_c - w / 2, v_c + w / 2, 6.7, 8.2, sides="NSE")
        s.roof_gable(u_front - 2.0, u_front, v_c - w / 2, v_c + w / 2, 8.2, 8.2 + w * 0.32,
                     axis="u", over=0.14)
        for i in range(nwin):
            t = (i + 0.5) / nwin
            s.win(((u_front, v_c - w / 2), (u_front, v_c + w / 2)), t, 0.62, 6.95, 8.0, mat="roof")
    def dormer_sn(v_front, face):
        sgn = 1 if face == "S" else -1
        v_back = v_front + sgn * 1.9
        s.walls(-1.85, -0.15, min(v_front, v_back), max(v_front, v_back), 6.7, 8.15,
                sides="EW" + face)
        s.roof_gable(-1.85, -0.15, min(v_front, v_back), max(v_front, v_back), 8.15, 8.7,
                     axis="v", over=0.14)
        s.win(((-1.85, v_front), (-0.15, v_front)), 0.5, 0.85, 6.95, 7.95, mat="roof")
    dormer_e(4.35, 0.0, 3.0, 3)      # east dormer, three multi-pane windows
    dormer_sn(-5.75, "S")
    dormer_sn(5.75, "N")
    # Materials/refinement: basement band, dentil/eave band, knee brackets,
    # porch rail + centre steps, chimney cap, porch centre pediment gable.
    s.band(-6.5, 4.5, -6.0, 6.0, 0, 0.85, mat="trim", off=0.08)
    s.band(-6.5, 4.5, -6.0, 6.0, 6.25, 6.58, mat="trim", off=0.1)
    s.brackets(((4.5, -6.0), (4.5, 6.0)), 6.55, n=4)
    s.brackets(((4.5, -6.0), (-6.5, -6.0)), 6.55, n=4)
    s.brackets(((-6.5, 6.0), (4.5, 6.0)), 6.55, n=4)
    # White X-pattern porch rail panels between piers (centre steps left open).
    def x_panel(v0, v1):
        for h0, h1 in ((1.02, 1.14), (1.78, 1.9)):
            s.box(7.32, 7.44, v0, v1, h0, h1, "trim")
        for va, ha, vb, hb in ((v0, 1.14, v1, 1.78), (v0, 1.78, v1, 1.14)):
            dv, dh = vb - va, hb - ha; L = math.hypot(dv, dh)
            nv, nh = -dh / L * 0.055, dv / L * 0.055
            pts = [(va + nv, ha + nh), (vb + nv, hb + nh), (vb - nv, hb - nh), (va - nv, ha - nh)]
            s.B.g.quad("trim", *[P(s.T(7.38, v), h) for v, h in pts])
    for v0, v1 in ((-5.6, -3.4), (-3.4, -1.2), (1.2, 3.4), (3.4, 5.6)):
        x_panel(v0 + 0.42, v1 - 0.42)
    s.steps(((7.3, -6.0), (7.3, 6.0)), 0.5, w=2.4, top=0.9, n=5)
    s.box(2.92, 3.88, -6.68, -5.72, 9.45, 9.68, "trim")
    s.roof_gable(4.6, 7.7, -1.7, 1.7, 3.85, 4.75, axis="u", over=0.15)

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Two full floors (9 ft ceilings) plus dormer third floor: eave 6.6 m, hip ridge 9.3 m, from nomination/photos proportion.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "heldReason": "HELD stage3 mean 2.90; stage5 pending-rejudge; footprintProblem too-big, reassigned, anchor unverified"}))
