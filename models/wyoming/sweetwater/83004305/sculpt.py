#!/usr/bin/env python3
"""South Superior Union Hall, Main and Bridge Sts., South Superior (83004305).
Evidence: Section 7 read; Photos viewed (SW front+side, NE rear, SE side/rear, west front
detail). 1921 parallelogrammatic large two-storey flat-roof hall, red brick common bond
primary (west) facade, buff brick sides/back, stepped side walls, poured-concrete foundation,
attic storey with eight small square windows, large pressed-metal "UMWA" ornament on brick
parapet, enlarged stone cornice below attic, brick panels/corbelling, four brick pilasters
with capitals/bases, central recessed segmental-arch doorway with radiating voussoirs + stone
keystone, "Union Hall" above entry, 1950s first-storey alterations/infill.
Match: exact-name candidate 21.3 m from NRHP point (point sits off the building at the
Main/Bridge corner); footprint is the named parallelogram/trapezoid 18.0 m west front,
15.3 m south side, 20.3 m east rear diagonal, 7.8 m north side, 210.7 m2. Identity strong
by exact name + parallelogram form; plan taper modelled as-is.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stages: 1 massing, 2 openings/features, 3 materials/refinement, 4 judge gate (HELD 3.3),
5 fix round (candidate = stage 5, pending re-judge). Stage 5 replaces the black disc with
a light pressed-metal UMWA lettered panel and a UNION HALL sign, recesses the segmental-
arch entry with voussoirs/keystone/double doors, deepens pilasters, adds brick panels/
corbelling, steps side copings, and strengthens red-front/buff-side contrast."""
FOOTPRINTS=[
 {'gersId': 'c4dcf4b5-09d5-4a54-b1be-6bc2366d056a', 'version': 1, 'outline': [[-108.9681181, 41.7623732], [-108.9682093, 41.7623672], [-108.9682254, 41.7622051], [-108.9680457, 41.7621991], [-108.9681181, 41.7623732]]},
]
import math, sys
from pathlib import Path
REF = '83004305'; NAME = 'South Superior Union Hall'
GERS = 'c4dcf4b5-09d5-4a54-b1be-6bc2366d056a'
ANG = 0; EAVE = 9.4; TOTAL = 10.9
WALL = [0.52, 0.22, 0.16, 1]  # red brick west front
ROOF = [0.3, 0.29, 0.28, 1]
ACCENT = [0.15, 0.14, 0.13, 1]; TEXTURE = 'brick'
ANCHOR = (-108.968149625, 41.76228615)
WKB = '010300000001000000050000009a8a9ea5f53d5bc066acec7195e14440b7cb2324f73d5bc084c5973f95e14440040aab67f73d5bc016acccef8fe1444024a2f375f43d5bc033c577bd8fe144409a8a9ea5f53d5bc066acec7195e14440'
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)
def _letters_west(s, word, v_c, u_of_v, h0, hgt, mat="accent"):
    # Block-letter relief on the west front (u=u_of_v(v) face, read south->north
    # as seen looking east at the facade: first letter at the south end).
    glyphs = {
      "U": [(0,0,.2,1),(.8,0,1,1),(0,0,1,.15)],
      "M": [(0,0,.2,1),(.8,0,1,1),(.22,.62,.42,.88),(.58,.62,.78,.88),(.42,.45,.58,.7)],
      "W": [(0,0,.2,1),(.8,0,1,1),(0,0,1,.15),(.42,.3,.58,.75)],
      "A": [(0,0,.2,1),(.8,0,1,1),(0,.85,1,1),(0,.42,1,.58)],
      "N": [(0,0,.2,1),(.8,0,1,1),(.25,.62,.5,.85),(.5,.3,.75,.55)],
      "I": [(.4,0,.6,1),(0,.85,1,1),(0,0,1,.15)],
      "O": [(0,0,.18,1),(.82,0,1,1),(0,.85,1,1),(0,0,1,.15)],
      "H": [(0,0,.2,1),(.8,0,1,1),(0,.42,1,.58)],
      "L": [(0,0,.2,1),(0,0,1,.15)],
      " ": [],
    }
    w = hgt * 0.72; gap = hgt * 0.30; total = len(word) * w + (len(word) - 1) * gap
    # Looking east at the west facade, north (+v) is to the viewer's left, so
    # the word runs north->south and each glyph is mirrored in v.
    v = v_c - total / 2
    for ch in reversed(word):
        for (x0, y0, x1, y1) in glyphs[ch]:
            vv0, vv1 = v + (1 - x1) * w, v + (1 - x0) * w
            u = u_of_v((vv0 + vv1) / 2)
            s.box(u - 0.07, u, vv0, vv1, h0 + y0 * hgt, h0 + y1 * hgt, mat)
        v += w + gap

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4, shed_v_step=30.0)
    PTS2 = [(2.7, 9.7), (-5.1, 9.0), (-6.4, -9.0), (8.8, -9.7)]
    s.prism(PTS2, 0, EAVE, mat="wall", cap="roof")  # parallelogram hall, flat roof
    s.prism(PTS2, EAVE, TOTAL - 0.6, mat="wall")  # attic parapet storey
    s.box(-6.7, -5.9, -9.3, 9.3, 0, 0.7, "trim")  # concrete foundation, front
    F = ((-6.4, -9.0), (-5.1, 9.0)); S = ((-6.4, -9.0), (8.8, -9.7)); E = ((8.8, -9.7), (2.7, 9.7)); N = ((2.7, 9.7), (-5.1, 9.0))
    def front_u(v): return -6.4 + 1.3 * (v + 9.0) / 18.0
    # Central recessed segmental-arch entry: dark recess, voussoir ring, keystone,
    # paired doors with glazed uppers set into the recess.
    s.win(F, 0.5, 2.5, 0.10, 3.62, "arch")
    for i in range(9):  # radiating voussoirs (light stone blocks along the arch)
        ang = math.pi * (i + 0.5) / 9
        v = 1.38 * math.cos(ang); h = 2.42 + 1.38 * math.sin(ang)
        u = front_u(v)
        s.box(u - 0.22, u - 0.04, v - 0.17, v + 0.17, h - 0.15, h + 0.15, "trim")
    s.box(front_u(0) - 0.26, front_u(0) - 0.02, -0.16, 0.16, 3.62, 4.08, "trim")  # keystone
    for dv in (-0.52, 0.52):  # paired entry doors
        u = front_u(dv)
        s.box(u - 0.16, u - 0.05, dv - 0.48, dv + 0.48, 0.10, 2.42, "accent")
        s.box(u - 0.20, u - 0.16, dv - 0.03, dv + 0.03, 1.45, 2.28, "trim")  # glazed upper mullion
        s.box(u - 0.20, u - 0.16, dv - 0.34, dv + 0.34, 1.83, 1.90, "trim")
        s.box(u - 0.20, u - 0.16, dv - 0.34, dv + 0.34, 0.32, 1.18, "accent")  # lower panel
    # Ground-floor 1950s infill/storefront bays: panelled, regular mullions.
    s.win(F, 0.16, 3.3, 0.55, 3.30); s.win(F, 0.84, 2.9, 0.55, 3.30)
    for t in (0.16, 0.84):
        v = -9.0 + 18.0 * t; u = front_u(v)
        s.box(u - 0.18, u - 0.08, v - 1.55, v + 1.55, 0.30, 0.55, "trim")  # stallriser
    s.win(F, 0.72, 1.05, 0.12, 2.60, "door")
    # Upper front windows: two per pilaster bay, regular rhythm.
    for t in (0.14, 0.26, 0.445, 0.555, 0.74, 0.86):
        s.win(F, t, 1.28, 4.65, 7.25)
    for i in range(8):  # eight small square attic windows, enlarged to read
        s.win(F, 0.065 + i * 0.124, 0.72, 8.48, 9.20)
    for i in range(8):  # south side upper row + small lower row (photo)
        t = 0.08 + i * 0.12
        s.win(S, t, 0.95, 5.2, 7.4); s.win(S, t, 0.6, 1.4, 2.5)
    for t in (0.2, 0.45, 0.7, 0.9):
        s.win(E, t, 1.0, 5.2, 7.3)
    s.win(E, 0.3, 1.15, 0.12, 2.6, "door"); s.win(E, 0.62, 0.8, 2.0, 3.4)
    for t in (0.3, 0.7):
        s.win(N, t, 0.95, 5.2, 7.3)
    s.win(N, 0.5, 1.05, 0.12, 2.6, "door")
    for seg in [S, E, N]:
        s.seg(seg[0], seg[1], 0, EAVE, "trim", off=0.03)  # buff brick sides/back overlay
    # Four deep front pilasters with capitals/bases, rising to the stone cornice
    # below the attic (so attic windows stay clear).
    for t in (0.04, 0.36, 0.64, 0.96):
        v = -9.0 + 18.0 * t; u = front_u(v) - 0.18
        s.box(u - 0.48, u + 0.48, v - 0.48, v + 0.48, 0, 7.85, "wall")
        s.box(u - 0.62, u + 0.62, v - 0.62, v + 0.62, 7.45, 7.85, "trim")  # capital
        s.box(u - 0.56, u + 0.56, v - 0.56, v + 0.56, 7.15, 7.45, "wall")  # necking
        s.box(u - 0.62, u + 0.62, v - 0.62, v + 0.62, 0, 0.62, "trim")  # base
    # Brick panel relief between pilasters (upper storey) + corbel row.
    for (v0, v1) in [(-7.6, -3.4), (-1.9, 1.9), (3.4, 7.6)]:
        for vv in (v0, v1):
            u = front_u(vv)
            s.box(u - 0.14, u - 0.05, vv - 0.09, vv + 0.09, 4.35, 7.55, "wall")
        for h in (4.35, 7.42):
            s.seg((front_u(v0), v0), (front_u(v1), v1), h, h + 0.16, "wall", off=0.10)
    for i in range(24):  # corbels under the stone cornice
        v = -8.6 + i * 0.75; u = front_u(v)
        s.box(u - 0.30, u - 0.05, v - 0.16, v + 0.16, 7.55, 7.85, "wall")
    s.seg(F[0], F[1], 7.85, 8.32, "trim", off=0.34)  # enlarged stone cornice below attic
    s.seg(F[0], F[1], 8.32, 8.44, "trim", off=0.20)
    # "Union Hall" sign panel above the entry (light panel, dark letter relief).
    s.box(-6.10, -5.80, -2.15, 2.15, 3.98, 4.54, "trim")
    _letters_west(s, "UNION HALL", 0, lambda v: -6.10, 4.06, 0.40)
    # Large pressed-metal UMWA ornament: light panel centred on the parapet with
    # dark letter relief (not a black disc).
    s.box(-6.62, -5.95, -1.75, 1.75, 9.78, 10.88, "trim")
    s.box(-6.72, -6.62, -1.85, 1.85, 10.80, 10.95, "trim")  # panel coping
    s.box(-6.72, -6.62, -1.85, 1.85, 9.70, 9.82, "trim")
    _letters_west(s, "UMWA", 0, lambda v: -6.62, 9.98, 0.68)
    # Stepped side-wall copings descending from the front (south and north).
    for i in range(5):
        u0 = -5.6 + i * 3.0
        s.box(u0, u0 + 3.05, -10.02, -9.52, TOTAL - 0.75 - i * 0.14, TOTAL - 0.48 - i * 0.14, "wall")
        s.box(u0, u0 + 3.05, -10.06, -9.48, TOTAL - 0.52 - i * 0.14, TOTAL - 0.40 - i * 0.14, "trim")
    for i in range(3):
        u0 = -4.6 + i * 2.6
        s.box(u0, u0 + 2.65, 9.15, 9.62, TOTAL - 0.75 - i * 0.14, TOTAL - 0.48 - i * 0.14, "wall")
    # East fire escape: platform, rails, and a stepped stair flight.
    s.box(6.2, 8.6, -3.2, -0.6, 3.9, 4.08, "accent")
    s.rail(((8.6, -3.2), (8.6, -0.6)), 4.08, 4.95, n=6)
    for i in range(7):
        s.box(6.4 + i * 0.30, 6.75 + i * 0.30, -0.75, -0.15, 3.55 - i * 0.48, 3.72 - i * 0.48, "accent")
    s.chimney(1.5, 6.5, 9.8, 11.3, w=0.8, mat="wall")
    return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, 'Two storeys + attic parapet: ground 3.8 m, upper to 7.6 m, attic/parapet to 10.9 m, from nomination and facade/side photos.')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, extras={"held": True, "heldReason": "stage3-held-pending-rejudge", "stage3Mean": 3.3}))
