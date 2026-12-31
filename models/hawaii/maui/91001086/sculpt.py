#!/usr/bin/env python3
"""Hana District Police Station and Courthouse, Uakea Rd, Hana (91001086).
Evidence read/seen: nomination Section 7 + continuation + Photo (front/side
view looking north, 1988). Modest one-story single-wall frame courthouse
1871, rectangular 16 x 26 ft (4.9 x 7.9 m), front-facing corrugated-metal
gable roof, pent-roofed front porch on posts with simple lumber balustrade,
three concrete steps, tongue-and-groove walls, shingled front gable, on
posts over stone/concrete, four windows each side (orig. double-hung, now
jalousie), centered door; separate board-and-batten lock-up 1889 to rear,
gable metal roof, three cells, no windows, plank doors, two small barred
vents below roofline; outhouse also on property (not modelled). Match:
nearest candidate 6f638555 (14.7 m, 129 m2 irregular) - larger than the
39 m2 courthouse, likely merged courthouse+lock-up/addition; modelled both
documented buildings within it, flagged. Local frame u NE along depth,
front porch at -u (SW) end, lock-up behind at +u.
Sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '6f638555-327e-4c13-8060-e99fdb592458', 'version': 1, 'outline': [[-155.9866642, 20.7588896], [-155.9865803, 20.7589693], [-155.9866482, 20.7590319], [-155.9866602, 20.7590205], [-155.9866816, 20.7590403], [-155.9867106, 20.7590128], [-155.9866909, 20.7589946], [-155.9867153, 20.7589714], [-155.9866915, 20.7589495], [-155.98671, 20.7589318], [-155.9866642, 20.7588896]]},
]
import math, sys
from pathlib import Path

REF = "91001086"; NAME = "Hana District Police Station and Courthouse"
GERS = "6f638555-327e-4c13-8060-e99fdb592458"
ANG = 55; EAVE = 3.1; TOTAL = 5.2
WALL = [0.94, 0.92, 0.88, 1]; ROOF = [0.6, 0.63, 0.64, 1]  # white frame / corrugated metal
ACCENT = [0.22, 0.24, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-155.98667427272727, 20.758972845454544)
WKB = "0103000000010000000b0000004ae4ccc0927f63c04746bd9646c23440186cd910927f63c0032be2cf4bc2344008f53e9f927f63c0e91e23ea4fc23440796869b8927f63c05a7ee02a4fc2344014724ae5927f63c095d8107750c23440bbb31b22937f63c0d23eb1a94ec234405958cbf8927f63c032d758784dc23440cffef62b937f63c06e991df34bc23440b8770dfa927f63c0c8d0b1834ac234405b94d920937f63c0f8e4bc5a49c234404ae4ccc0927f63c04746bd9646c23440"
CU, CV = 0.0, 0.0  # model centre offset in uv from footprint vertex-mean anchor
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]  # panelize large planes so painter renders don't wedge over openings
install_panelization(Builder,PANEL)

PTS = footprint_from_wkb(WKB, *ANCHOR)
_T0, _th = uv_transform(ANG)
def T(u, v): return _T0(u + CU, v + CV)


def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    s.B.c = s.T(2, 0)  # opening offsets outward from model centre, not footprint centroid
    # Stage 1 massing: 16x26 ft courthouse + pent porch, lock-up to rear.
    s.walls(-3.2, 4.7, -2.45, 2.45, 0.45, EAVE)               # courthouse on posts
    s.roof_gable(-3.2, 4.7, -2.45, 2.45, EAVE, TOTAL, axis="u", over=0.3, gable="wall")
    for u in (-2.8, 0.5, 4.3):
        for v in (-2.1, 2.1):
            s.box(u - 0.18, u + 0.18, v - 0.18, v + 0.18, 0, 0.45, "trim")  # stone/concrete posts
    s.box(-5.6, -3.2, -2.45, 2.45, 0.45, 0.62, "trim")        # porch deck
    s.roof_shed_u(-5.6, -3.2, -2.6, 2.6, 2.75, 3.05, over=0.15)  # pent porch roof
    for v in (-2.3, 2.3):
        s.column(-5.45, v, 0.62, 2.75, r=0.13)                # porch posts
    s.walls(6.2, 10.2, -1.9, 1.9, 0, 2.6, mat="trim")          # lock-up (1889), ancillary + differentiated cladding
    s.roof_gable(6.2, 10.2, -1.9, 1.9, 2.6, 4.15, axis="u", over=0.3, gable="trim")
    for u in (6.55, 7.65, 8.8, 9.9):                          # board-and-batten battens, door face
        s.box(u - 0.06, u + 0.06, -1.99, -1.87, 0, 2.55, "accent")
    # Openings: centered door, four windows/side, lock-up plank doors/vents.
    s.win(((-3.2, 2.45), (-3.2, -2.45)), 0.5, 1.05, 0.62, 2.75, "door")
    for v in (-2.45, 2.45):
        seg = ((-3.2, v), (4.7, v)) if v < 0 else ((4.7, v), (-3.2, v))
        for t in (0.16, 0.4, 0.64, 0.88):
            s.win(seg, t, 0.9, 1.3, 2.75)
    s.rail(((-5.45, -2.3), (-5.45, -0.85)), 0.62, 1.45, n=5)  # porch balustrade, gap at steps
    s.rail(((-5.45, 0.85), (-5.45, 2.3)), 0.62, 1.45, n=5)
    s.rail(((-5.45, -2.3), (-3.3, -2.3)), 0.62, 1.45, n=5)
    s.rail(((-3.3, 2.3), (-5.45, 2.3)), 0.62, 1.45, n=5)
    s.steps(((-5.6, 2.45), (-5.6, -2.45)), 0.5, w=1.6, top=0.62, n=3)  # three concrete steps
    for t in (0.2, 0.5, 0.8):                                 # three cell plank doors
        s.win(((6.2, -1.9), (10.2, -1.9)), t, 0.85, 0, 2.15, "door")
        s.win(((6.2, -1.9), (10.2, -1.9)), t, 0.5, 2.3, 2.62)  # barred vents
    # Materials/refinement: shingled front gable, girts, sign board.
    s.B.g.triangle("accent", P(s.T(-3.42, -2.3), 3.18), P(s.T(-3.42, 2.3), 3.18), P(s.T(-3.42, 0), 5.12))  # dark shingled front gable, white border
    s.band(-3.2, 4.7, -2.45, 2.45, 1.02, 1.16, mat="trim", off=0.05)  # exterior girt, below sills
    s.box(-5.72, -5.5, -2.6, 2.6, 2.6, 2.82, "trim")          # porch fascia
    s.box(-5.78, -5.72, 0.7, 2.3, 2.62, 2.8, "accent")        # sign board on fascia (photo)
    s.band(6.2, 10.2, -1.9, 1.9, 0, 0.35, mat="trim", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Courthouse eave 3.1 m / metal gable ridge 5.2 m, porch pent roof 2.9 m, lock-up ridge 4.15 m from Photo proportion; no Overture height.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "HELD (stage-5 fix applied); nearest footprint 129m2 vs 39m2 courthouse, likely merged with lock-up; both modelled, placement within footprint inferred; anchor unverified"}))
