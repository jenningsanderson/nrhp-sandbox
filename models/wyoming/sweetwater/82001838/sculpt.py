#!/usr/bin/env python3
"""Sweetwater Brewery, 48 W. Railroad Ave., Green River (82001838).
Evidence: Section 7 read; Photos viewed (south front, SW corner, west side detail,
OFFICE storefront). 1900 native sandstone ashlar rock-faced Office/Saloon, sole survivor of
3-building brewery complex (Engine House + Brewhouse gone, unmodelled), two storeys, square
plan, four-bay front, single-storey section on north wall, later concrete-block addition
west, principal facades south + west, two wood-infill storefronts (saloon east, office west)
with raised/moulded panels and pressed-metal cornice lettered OFFICE/SALOON, upper double-hung
windows with large stone lintels, castellated facades: four towers with merlons/crenelles/
coping, largest SW tower with flagpole + ball, raised centre portions with crenellation
flanked by inner towers, west scrollwork around a keg, south scrollwork "Erected 1900",
stone urn on each raised centre.
Match: exact-name top candidate, point-in-footprint. Footprint is L/notched: main block
10.1x17.7 m in u/v (u=ESE along south facade, v=NNE) plus NW single-storey wing; deeper than
the "square plan" text, so footprintProblem=merged-or-extended-plan (north section/addition
absorbed). Identity strong by name+point.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stages: 1 massing, 2 openings/features, 3 materials/refinement, 4 judge gate (HELD 2.8),
5 fix round (candidate = stage 5, pending re-judge). Stage 5 re-masses the square
two-storey block at the south, steps the north section/addition down to one storey,
replaces black scrollwork discs with stone-relief roundels, rebuilds wood-infill
storefronts with OFFICE/SALOON cornice lettering, and gives towers turret caps/merlons."""
FOOTPRINTS=[
 {'gersId': '3efa5647-aa6f-4264-bb68-93c7500abf9a', 'version': 2, 'outline': [[-109.4686454, 41.528841], [-109.4687652, 41.528909], [-109.4688022, 41.5288724], [-109.4687792, 41.5288593], [-109.4688709, 41.5287686], [-109.4687742, 41.5287137], [-109.4686454, 41.528841]]},
]
import math, sys
from pathlib import Path
REF = '82001838'; NAME = 'Sweetwater Brewery'
GERS = '3efa5647-aa6f-4264-bb68-93c7500abf9a'
ANG = -37; EAVE = 7.4; TOTAL = 9.2
WALL = [0.84, 0.70, 0.52, 1]; ROOF = [0.32, 0.3, 0.28, 1]
ACCENT = [0.30, 0.21, 0.14, 1]  # dark wood storefront/glazing
TEXTURE = 'stone'
ANCHOR = (-109.46877285, 41.52882733333333)
WKB = '01030000000100000007000000ef9a4649fe5d5bc058e4d70fb1c3444030e0c03f005e5bc0b0c7444ab3c34440be52f1da005e5bc0e6e03e17b2c34440e242797a005e5bc0bdd75aa9b1c34440f36217fb015e5bc06b1382b0aec34440598d8065005e5bc03c39f9e3acc34440ef9a4649fe5d5bc058e4d70fb1c34440'
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)
def _letters(s, word, u_c, v_face, h0, hgt, mat="trim"):
    # Block-letter relief on a south face (v=v_face, letters read west->east).
    glyphs = {
      "O": [(0,0,.18,1),(.82,0,1,1),(0,.85,1,1),(0,0,1,.15)],
      "F": [(0,0,.2,1),(0,.85,1,1),(0,.45,.8,.6)],
      "I": [(.4,0,.6,1),(0,.85,1,1),(0,0,1,.15)],
      "C": [(0,0,.2,1),(0,.85,1,1),(0,0,1,.15)],
      "E": [(0,0,.2,1),(0,.85,1,1),(0,.45,.8,.6),(0,0,1,.15)],
      "S": [(0,.85,1,1),(0,.5,.2,1),(0,.42,1,.58),(.8,0,1,.5),(0,0,1,.15)],
      "A": [(0,0,.2,1),(.8,0,1,1),(0,.85,1,1),(0,.42,1,.58)],
      "L": [(0,0,.2,1),(0,0,1,.15)],
      "N": [(0,0,.2,1),(.8,0,1,1),(.25,.62,.5,.85),(.5,.3,.75,.55)],
    }
    w = hgt * 0.72; gap = hgt * 0.28; total = len(word) * w + (len(word) - 1) * gap
    u = u_c - total / 2
    for ch in word:
        for (x0, y0, x1, y1) in glyphs[ch]:
            s.box(u + x0 * w, u + x1 * w, v_face - 0.07, v_face, h0 + y0 * hgt, h0 + y1 * hgt, mat)
        u += w + gap

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4, shed_v_step=30.0)
    # Stage 5 re-mass: historic SQUARE two-storey block at the south (10.1 x 10.1 m);
    # the absorbed north section and NW wing step down to one storey, distinct material.
    s.walls(-2.6, 7.5, -10.1, 0.0, 0, EAVE)  # square Office/Saloon block
    s.walls(-2.6, 7.5, 0.0, 7.6, 0, 3.6, mat="trim")  # single-storey north section (concrete-block read)
    s.walls(-5.0, -2.5, 2.5, 7.7, 0, 3.3, mat="trim")  # NW single-storey wing/addition
    s.roof_shed_v(-2.6, 7.5, -10.1, 0.0, 7.05, 7.45, over=0.05)  # flat roof behind parapet
    s.roof_shed_v(-2.6, 7.5, 0.0, 7.6, 3.85, 3.6, over=0.18)  # north-section shed roof
    s.roof_shed_v(-5.0, -2.5, 2.5, 7.7, 3.3, 3.55, over=0.15)
    # Corner towers of the square block only: square pilaster to eave, round
    # castellated turret above with coping ring and merlons. SW is largest.
    for (u, v, h, r) in [(-2.6, -10.1, 9.05, 0.52), (7.5, -10.1, 8.65, 0.44),
                         (-2.6, 0.0, 8.65, 0.44), (7.5, 0.0, 8.45, 0.42)]:
        s.box(u - r, u + r, v - r, v + r, 0, EAVE, "wall")
        s.cyl(u, v, r, EAVE - 0.15, h - 0.28, mat="wall")
        s.cyl(u, v, r + 0.13, h - 0.42, h - 0.22, mat="trim")  # coping ring
        for (du, dv) in [(r, 0), (-r, 0), (0, r), (0, -r)]:  # turret merlons
            s.box(u + du - 0.13, u + du + 0.13, v + dv - 0.13, v + dv + 0.13, h - 0.22, h + 0.18, "wall")
    # Inner towers flanking the raised centres: above the parapet only, so the
    # middle upper windows stay clear (judge crowding fix).
    for (u, v) in [(0.15, -10.1), (4.75, -10.1), (-2.6, -7.35), (-2.6, -2.75)]:
        s.cyl(u, v, 0.40, EAVE - 0.1, 8.45, mat="wall")
        s.cyl(u, v, 0.52, 8.18, 8.38, mat="trim")
        for (du, dv) in [(0.4, 0), (-0.4, 0), (0, 0.4), (0, -0.4)]:
            s.box(u + du - 0.11, u + du + 0.11, v + dv - 0.11, v + dv + 0.11, 8.38, 8.68, "wall")
    F = ((-2.6, -10.1), (7.5, -10.1)); W = ((-2.6, -10.1), (-2.6, 0.0))
    E = ((7.5, 0.0), (7.5, -10.1)); N = ((7.5, 0.0), (-2.6, 0.0))
    # Wood-infill storefronts: raised/moulded panels + glazed upper lights + door,
    # under a deep pressed-metal cornice lettered OFFICE (west) / SALOON (east).
    for (t, word) in [(0.25, "OFFICE"), (0.75, "SALOON")]:
        u = -2.6 + 10.1 * t
        s.box(u - 1.85, u + 1.85, -10.30, -10.10, 0.06, 3.12, "accent")  # wood infill
        for du in (-1.25, -0.42, 0.42):  # moulded lower panels
            s.box(u + du - 0.34, u + du + 0.34, -10.38, -10.30, 0.28, 1.28, "accent")
            s.box(u + du - 0.40, u + du + 0.40, -10.34, -10.30, 1.28, 1.38, "trim")
        s.win(F, t - 0.055, 2.35, 1.55, 2.95)  # glazed storefront lights
        s.win(F, t + 0.125, 1.02, 0.10, 2.72, "door")  # panelled door with transom
        s.box(u - 2.05, u + 2.05, -10.52, -10.08, 3.12, 3.78, "accent")  # pressed-metal cornice
        s.box(u - 2.12, u + 2.12, -10.56, -10.08, 3.78, 3.90, "trim")
        _letters(s, word, u, -10.52, 3.24, 0.42)
    for t in (0.14, 0.38, 0.62, 0.86):  # four clearly readable upper front bays + stone lintels
        s.win(F, t, 1.22, 4.55, 6.72)
        u = -2.6 + 10.1 * t
        s.box(u - 0.82, u + 0.82, -10.34, -10.10, 6.78, 7.02, "trim")
    for t in (0.16, 0.39, 0.62, 0.85):  # west upper windows (square block only) + lintels
        s.win(W, t, 1.22, 4.55, 6.72)
        v = -10.1 + 10.1 * t
        s.box(-2.84, -2.60, v - 0.82, v + 0.82, 6.78, 7.02, "trim")
    for t in (0.22, 0.52):  # west ground windows
        s.win(W, t, 1.35, 0.85, 2.95)
    s.win(W, 0.84, 1.05, 0.10, 2.65, "door")
    for t in (0.28, 0.58, 0.86):  # east upper windows of square block
        s.win(E, t, 1.15, 4.55, 6.65)
    # North single-storey section: small regular openings, plainly secondary.
    NW = ((-2.6, 0.0), (-2.6, 7.6)); NE = ((7.5, 7.6), (7.5, 0.0)); NN = ((7.5, 7.6), (-2.6, 7.6))
    for t in (0.3, 0.68):
        s.win(NW, t, 1.0, 1.15, 2.55); s.win(NE, t, 1.0, 1.15, 2.55)
    s.win(NN, 0.5, 1.05, 0.10, 2.5, "door")
    s.win(((-5.0, 7.7), (-5.0, 2.5)), 0.5, 1.0, 1.1, 2.45)
    # Merlon rhythm along south + west parapets of the square block, clear of
    # the raised centres.
    for i in range(11):
        u = -2.6 + 10.1 * (i + 0.5) / 11
        if 0.0 < u < 4.9: continue
        s.box(u - 0.30, u + 0.30, -10.40, -9.80, EAVE, EAVE + 0.62, "wall")
        s.box(u - 0.36, u + 0.36, -10.44, -9.76, EAVE + 0.62, EAVE + 0.74, "trim")
    for i in range(11):
        v = -10.1 + 10.1 * (i + 0.5) / 11
        if -7.2 < v < -2.9: continue
        s.box(-2.90, -2.30, v - 0.30, v + 0.30, EAVE, EAVE + 0.62, "wall")
        s.box(-2.94, -2.26, v - 0.36, v + 0.36, EAVE + 0.62, EAVE + 0.74, "trim")
    # Raised crenellated centres with shallow stone-relief scrollwork panels
    # (light roundel + scroll bars in trim/stone, NOT a black disc).
    s.box(0.15, 4.75, -10.48, -10.10, EAVE, EAVE + 1.02, "wall")
    s.box(-2.98, -2.60, -7.35, -2.75, EAVE, EAVE + 1.02, "wall")
    for i in range(6):  # centre crenellation
        u = 0.55 + i * 0.76
        s.box(u - 0.24, u + 0.24, -10.50, -10.08, EAVE + 1.02, EAVE + 1.42, "wall")
        v = -6.95 + i * 0.76
        s.box(-3.00, -2.58, v - 0.24, v + 0.24, EAVE + 1.02, EAVE + 1.42, "wall")
    s.win(((0.15, -10.48), (4.75, -10.48)), 0.5, 0.92, 7.52, 8.28, "disc", mat="trim")
    s.win(((-2.98, -7.35), (-2.98, -2.75)), 0.5, 0.92, 7.52, 8.28, "disc", mat="trim")
    for du in (-1.55, 1.55):  # scroll bars flanking the south roundel ("Erected 1900" relief)
        s.box(2.45 + du - 0.62, 2.45 + du + 0.62, -10.56, -10.48, 7.82, 7.98, "trim")
        s.cyl(2.45 + du + (0.72 if du > 0 else -0.72), -10.52, 0.17, 7.72, 8.08, mat="trim")
    for dv in (-1.55, 1.55):  # scroll bars flanking the west keg roundel
        s.box(-3.06, -2.98, -5.05 + dv - 0.62, -5.05 + dv + 0.62, 7.82, 7.98, "trim")
    s.cyl(-3.02, -5.05, 0.20, 7.62, 8.18, mat="accent")  # keg boss at west roundel centre
    for (u, v) in [(2.45, -10.30), (-2.80, -5.05)]:  # stone urns: pedestal, bulb, neck, lip
        s.box(u - 0.26, u + 0.26, v - 0.26, v + 0.26, 8.42, 8.66, "trim")
        s.cyl(u, v, 0.30, 8.66, 9.02, mat="trim")
        s.cyl(u, v, 0.16, 9.02, 9.22, mat="trim")
        s.cyl(u, v, 0.27, 9.22, 9.38, mat="trim")
    s.cyl(-2.6, -10.1, 0.055, 9.05, 11.75, mat="accent")  # flagpole on largest SW tower
    s.cyl(-2.6, -10.1, 0.19, 11.55, 11.92, mat="trim")  # flagpole ball
    s.seg((-2.6, -10.1), (-2.6, 0.0), 3.30, 3.62, "trim", off=0.12)  # west stone band
    return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, 'Two storeys: ground 3.6 m, upper to parapet 7.4 m, corner towers/urns to 9.2 m, from nomination and castellated facade photos.')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, extras={"held": True, "heldReason": "stage3-held-pending-rejudge", "stage3Mean": 2.8}))
