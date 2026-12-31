#!/usr/bin/env python3
"""Turner--Cottman Building, 120-130 W. 2nd St, Casper (15000856).
Evidence: nomination Section 7 read; colour photos embedded in Text PDF
(south facade, canopy, south-east, north rear, facade detail) viewed;
Photos PDF is a 1-page placeholder. 1924, two storeys + basement, about
100 ft N-S x 75 ft E-W, C-shaped second floor around a lower central
courtyard roof (875 sq ft, two skylights), facade south on Second St:
two storefronts flanking a central entry bay with original lighted copper
canopy (T.C.), terra-cotta floral tile + scalloped/egg-and-dart cornice
as second-floor sill, tan brick above, plain parapet (designed for eight
storeys, trim never added), flat PVC roof. West elevation red brick +
exposed concrete grid, ghost sign, openings only in a small central inset
(3/3 metal double-hung). East abuts one-storey neighbour, upper concrete
grid, deeply inset courtyard with eleven 3/3 windows. North rear concrete
grid in four bays, arched entries, mezzanine nine-pane windows, planked
loading arch. Match: point-in + exact Overture name 'Turner-Cottman
Building' 84539ff3 (635.6 m2, 22.9 x 31.7 m bbox = 75 x 104 ft, east
courtyard notch) accepted; footprintProblem none. Anchor is the footprint
ring vertex-mean, which falls in the courtyard void: unverified.
u=east, v=north, metres about the anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '84539ff3-411f-415c-acbe-a443b3b3dfba', 'version': 1, 'outline': [[-106.3257914, 42.8490863], [-106.3260675, 42.8490888], [-106.3260722, 42.8488046], [-106.3258067, 42.8488022], [-106.3258046, 42.8489248], [-106.3259041, 42.8489257], [-106.325903, 42.8489907], [-106.325793, 42.8489897], [-106.3257914, 42.8490863]]},
]
import math, sys
from pathlib import Path

REF = "15000856"; NAME = "Turner--Cottman Building"
GERS = "84539ff3-411f-415c-acbe-a443b3b3dfba"
ANG = 0; EAVE = 9.2; TOTAL = 9.5
WALL = [0.68, 0.56, 0.42, 1]; ROOF = [0.38, 0.34, 0.31, 1]
ACCENT = [0.16, 0.20, 0.22, 1]; TEXTURE = "brick"
ANCHOR = (-106.3258928125, 42.8489516)
WKB = "010300000001000000090000005b142cc4d9945ac0a7fd20dcae6c45407632384ade945ac02fb319f1ae6c4540a0c8ee5dde945ac0e1d80ea1a56c454055545804da945ac0ede2ec8ca56c4540ba7889fbd9945ac0b5615e91a96c454078c8de9cdb945ac0f11deb98a96c4540c5aa4198db945ac0d88d2dbaab6c45400211e2cad9945ac00712cab1ab6c45405b142cc4d9945ac0a7fd20dcae6c4540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def flat_roof(s, u0, u1, v0, v1, h):
    # Flat PVC roof slab + plain parapet upstand (no decorative cornice).
    s.box(u0, u1, v0, v1, h - 0.12, h, "roof")
    s.band(u0, u1, v0, v1, h, h + 0.3, mat="wall", off=0.02)

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4, shed_v_step=30.0)
    # --- Stage 1: footprint lock + massing -------------------------------
    # C-plan decomposed on the Overture outline (local m about anchor):
    # west strip full depth, south-east and north-east arms, courtyard
    # void between them at x -0.9..7.6, v -2.9..4.3.
    s.B.c = (-7.0, 0.0)
    s.walls(-14.5, -0.9, -16.4, 15.0, 0, EAVE)          # west strip
    s.walls(-0.9, 7.1, -16.4, -2.9, 0, EAVE)            # south-east arm
    s.walls(-0.9, 8.2, 4.3, 15.0, 0, EAVE)              # north-east arm
    flat_roof(s, -14.5, -0.9, -16.4, 15.0, EAVE)
    flat_roof(s, -0.9, 7.1, -16.4, -2.9, EAVE)
    flat_roof(s, -0.9, 8.2, 4.3, 15.0, EAVE)
    # Lower courtyard roof (one-storey level) closing the C, two skylights.
    s.box(-0.9, 7.6, -2.9, 4.3, 4.45, 4.62, "roof")
    s.box(0.6, 2.4, -0.9, 0.9, 4.62, 5.05, "accent")    # skylight 1
    s.box(3.9, 5.7, -0.9, 0.9, 4.62, 5.05, "accent")    # skylight 2
    # Central entry canopy massing (copper, lighted underside) on south.
    s.box(-5.6, -1.8, -18.15, -16.35, 3.35, 3.62, "roof")
    # --- Stage 2: openings / identity features ---------------------------
    # South facade (v=-16.4, x -14.5..7.1): two storefronts flanking the
    # central entry bay at x -5.4..-2.0. Large glass + transom row.
    S = ((-14.5, -16.4), (7.1, -16.4))
    for t, w in ((0.16, 6.4), (0.34, 3.2), (0.70, 4.6), (0.90, 3.4)):
        s.win(S, t, w, 0.35, 3.55, mat="accent")        # storefront glass
        s.win(S, t, w, 3.85, 4.65, mat="accent")        # transoms (reinstated)
    s.win(S, 0.255, 1.15, 0.1, 3.1, kind="door")        # west recessed entry
    s.win(S, 0.80, 1.15, 0.1, 3.1, kind="door")         # east recessed entry
    s.win(S, 0.50, 1.9, 0.1, 3.25, kind="door")         # central double doors
    s.win(S, 0.50, 3.1, 3.35, 4.15, mat="accent")       # entry transom/sidelight band
    # Second-floor south casement/awning units (photo: wide, wide, two
    # narrow centre, wide, wide) above the terra-cotta cornice-sill.
    for t, w in ((0.13, 3.0), (0.32, 3.0), (0.47, 1.25), (0.56, 1.25),
                 (0.72, 3.0), (0.90, 3.0)):
        s.win(S, t, w, 5.85, 8.05, mat="accent")
    # West elevation: blank except small central inset 3/3 windows.
    s.B.c = (-7.0, 0.0)
    W = ((-14.5, -16.4), (-14.5, 15.0))
    for t in (0.44, 0.50, 0.56):
        s.win(W, t, 1.05, 1.5, 3.3, mat="accent")
        s.win(W, t, 1.05, 5.9, 7.9, mat="accent")
    # East elevation upper portion only (one-storey neighbour abuts below).
    E1 = ((7.1, -16.4), (7.1, -2.9)); E2 = ((8.2, 4.3), (8.2, 15.0))
    for seg in (E1, E2):
        for t in (0.22, 0.5, 0.78):
            s.win(seg, t, 1.1, 5.9, 7.9, mat="accent")
    # North rear: four concrete-grid bays; upper 3/3 each, arched entries
    # + six-pane windows + mezzanine nine-pane in three bays, planked
    # loading arch in the eastern bay.
    N = ((8.2, 15.0), (-14.5, 15.0))
    for t in (0.13, 0.38, 0.63, 0.88):
        s.win(N, t, 1.15, 5.9, 7.9, mat="accent")       # upper 3/3 per bay
    for t in (0.38, 0.63, 0.88):
        s.win(N, t, 1.25, 0.1, 2.9, kind="arch", mat="accent")
        s.win(N, t - 0.07, 1.0, 1.2, 2.7, mat="accent")
        s.win(N, t + 0.07, 1.0, 1.2, 2.7, mat="accent")
        s.win(N, t - 0.045, 1.25, 3.5, 4.6, mat="accent")  # mezzanine 9-pane
        s.win(N, t + 0.045, 1.25, 3.5, 4.6, mat="accent")
    s.win(N, 0.10, 2.3, 0.1, 3.4, kind="arch", mat="trim")  # planked loading arch
    s.win(N, 0.20, 1.1, 0.1, 2.6, kind="arch", mat="accent")
    # Courtyard elevations: eleven 3/3 windows total (5 west wall of the
    # void, 3 south arm north face, 3 north arm south face), upper floor.
    s.B.c = (-7.0, 0.0)                                  # interior west
    CW = ((-0.9, -2.9), (-0.9, 4.3))
    for t in (0.14, 0.32, 0.5, 0.68, 0.86):
        s.win(CW, t, 1.05, 5.9, 7.9, mat="accent")
    s.B.c = (3.0, -10.0)                                 # interior south arm
    CS = ((-0.9, -2.9), (7.1, -2.9))
    for t in (0.25, 0.5, 0.75):
        s.win(CS, t, 1.05, 5.9, 7.9, mat="accent")
    s.B.c = (3.0, 10.0)                                  # interior north arm
    CN = ((8.2, 4.3), (-0.9, 4.3))
    for t in (0.25, 0.5, 0.75):
        s.win(CN, t, 1.05, 5.9, 7.9, mat="accent")
    # --- Stage 3: materials / refinement ---------------------------------
    s.B.c = (-7.0, 0.0)
    # Terra-cotta cornice-sill band + floral tile piers on south facade.
    s.seg((-14.5, -16.4), (7.1, -16.4), 5.35, 5.8, "trim", off=0.09)
    s.seg((-14.5, -16.4), (7.1, -16.4), 4.72, 5.05, "trim", off=0.07)
    for x in (-14.2, -6.1, -1.3, 6.8):
        s.box(x - 0.28, x + 0.28, -16.62, -16.38, 0, 5.35, "trim")
    # Canopy fascia + tie rods (T.C. initials not modelled as text).
    s.box(-5.6, -1.8, -18.22, -18.05, 3.1, 3.62, "trim")
    for x in (-5.2, -2.2):
        s.box(x - 0.035, x + 0.035, -17.9, -16.4, 3.62, 3.72, "accent")
    # Exposed concrete structural grid: west + north + east upper.
    for v in range(-14, 15, 4):
        s.box(-14.62, -14.38, v - 0.22, v + 0.22, 0, EAVE, "trim")
    for h in (4.7, EAVE - 0.35):
        s.seg((-14.5, -16.4), (-14.5, 15.0), h, h + 0.4, "trim", off=0.06)
        s.seg((8.2, 15.0), (-14.5, 15.0), h, h + 0.4, "trim", off=0.06)
    for x in (-8.9, -3.2, 2.5):
        s.box(x - 0.22, x + 0.22, 14.88, 15.12, 0, EAVE, "trim")
    # Ghost sign band, upper west elevation south portion (lettering not
    # modelled); plain parapet cap band south.
    s.seg((-14.5, -15.5), (-14.5, -4.0), 7.9, 8.85, "trim", off=0.045)
    s.seg((-14.5, -16.4), (7.1, -16.4), 8.85, 9.2, "trim", off=0.05)
    # Storefront bulkheads.
    s.seg((-14.5, -16.4), (7.1, -16.4), 0, 0.35, "trim", off=0.06)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Two storeys, parapet 9.2 m (photo proportion vs 75 ft facade; no Overture height); flat PVC roof, courtyard roof 4.6 m, copper canopy 3.6 m.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=3, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "heldReason": "stage 3 candidate pending independent judge; exact-name point-in match, footprintProblem none, anchor ring-mean in courtyard void unverified", "footprintProblem": "none"}))
