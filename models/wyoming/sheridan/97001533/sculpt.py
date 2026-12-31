#!/usr/bin/env python3
"""Sheridan Flouring Mills, Inc., 2161 Coffeen Ave, Sheridan (97001533).
Evidence: nomination Section 7 (pp.8-14) and 1997 Photos viewed.
Stage-5 fix round (HELD stage 3, mean 2.4, pending re-judge).
1920-21 reinforced-concrete flour mill (Mill Inn since 1978), elongated
NS: north two-storey brick boiler house 49x48 ft with flat-roofed
monitor on its west roof slope, central six-storey tower 35x52 ft,
63 ft high, south two-storey wing 110x35 ft, 23 ft high, plus 1943
two-storey south addition 41x42 ft extending east and its 7x16 ft
one-storey west brick addition; concrete girder bays (tower 4/floor
E&W, wing 5 E&W) with fluted-block (tower floors 3-6) / wood-lap
(floors 1-2, wing, addition) infill, horizontal sliding windows,
louvered ventilators, 7 ft concrete balcony + loading-dock slabs E&W,
dark metal mansard canopies below eaves and at entries, west glass
elevator shaft (2nd bay from north) with roof penthouse, west enclosed
entry, east lobby canopy, north fire escape, gently sloping concrete
gable roofs. South-end second-storey bays of the 1943 addition are
bricked over, as documented.
Principal northern resources now modelled on their own merged
footprint 905a6c60 (u -8.0..7.4, v 40.6..97.3 relative to the mill
anchor; narrow gap north of the boiler house, as documented): its
15.4 m width is the elevator's documented 50 ft EW dimension, and
the 14 documented 30 ft-diameter, 110 ft tanks fit as seven pairs
(two columns, centres 6.3 m EW x 5.9 m NS, interlocking bins)
exactly filling the outline north of the elliptical 40x50 ft,
144 ft elevator at its south end; circular smokestack attached at
the elevator's southeast side, extending above it; covered conveyor
across the gap to the mill; east one-storey unloading shed; south
sign panel (no lettering). The second northern candidate 38e5ccdd
(u -34.5..-13.6) lies west of the tanks and is NOT modelled: the
nomination boundary text places an excluded modern Firestone
building directly west of the elevator/tanks, which that outline is
taken to be (inference, flagged). Match: 7293eebd 'Mill Inn',
point-in-footprint; west outline bulge (to x=-9.4) remains wider
than balcony/entry and is flagged as footprint excess.
u=east, v=north. No arguments; writes candidate.gltf (stage 5)."""
FOOTPRINTS=[
 {'gersId': '7293eebd-94a9-4001-9a1a-1c0cf8bc1e61', 'version': 2, 'outline': [[-106.9416209, 44.7744993], [-106.9418192, 44.7744993], [-106.9418204, 44.7744295], [-106.9418594, 44.7744329], [-106.9418605, 44.7742312], [-106.9417871, 44.7741719], [-106.9417907, 44.7738293], [-106.9416139, 44.7738272], [-106.9416112, 44.7739533], [-106.9416361, 44.773954], [-106.9416209, 44.7744993]]},
 {'gersId': '905a6c60-adf5-4b83-857a-c7de6ae57636', 'version': 1, 'outline': [[-106.9416517, 44.7745501], [-106.9416482, 44.7750601], [-106.9418428, 44.7750626], [-106.9418393, 44.7745526], [-106.9416517, 44.7745501]]},
]
import math, sys
from pathlib import Path

REF = "97001533"; NAME = "Sheridan Flouring Mills, Inc."
GERS = "7293eebd-94a9-4001-9a1a-1c0cf8bc1e61"
ANG = 0; EAVE = 18.3; TOTAL = 48.0
WALL = [0.84, 0.81, 0.75, 1]; ROOF = [0.32, 0.30, 0.28, 1]
ACCENT = [0.56, 0.38, 0.30, 1]; TEXTURE = "brick"  # accent=muted salvaged-brick piers/infill
ANCHOR = (-106.94174194, 44.774182790000005)
WKB = "0103000000010000000b000000baae4e8443bc5ac0302306cb22634640acaf09c446bc5ac0302306cb22634640292d12c946bc5ac060c77f8120634640881ba66c47bc5ac02539059e206346403b39437147bc5ac07cc509021a634640dc92663d46bc5ac0b8fd971018634640530b804c46bc5ac0e217a8d60c634640607df26643bc5ac0ac600ac50c63464007639f5b43bc5ac0ce10d8e610634640e98e0fc443bc5ac0e04db7ec10634640baae4e8443bc5ac0302306cb22634640"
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
    s.B.c = s.T(2.4, -2.0)
    # Massing: documented components, gently sloping concrete gables.
    s.walls(-5.7, 9.2, 20.4, 35.0, 0, 8.4)                        # boiler house 49x48 ft
    s.roof_gable(-5.7, 9.2, 20.4, 35.0, 8.4, 9.0, axis="v", over=0.3)
    s.box(-4.8, 0.8, 22.5, 33.0, 8.55, 9.95, "wall")              # monitor, west roof slope
    s.roof_shed_u(-4.8, 0.8, 22.5, 33.0, 10.1, 9.15, over=0.15)   # flat top, sloped east side
    s.walls(-2.9, 7.8, 4.6, 20.4, 0, EAVE)                        # six-storey tower 35x52 ft
    s.roof_gable(-2.9, 7.8, 4.6, 20.4, EAVE, 19.2, axis="v", over=0.4)
    s.box(-2.4, 0.8, 13.0, 16.5, 18.9, 20.2, "wall")              # elevator penthouse (flat roof)
    s.box(-2.55, 0.95, 12.85, 16.65, 20.2, 20.35, "roof")
    s.walls(-2.9, 7.8, -28.9, 4.6, 0, 6.4)                        # south wing 110x35 ft
    s.roof_gable(-2.9, 7.8, -28.9, 4.6, 6.4, 7.0, axis="v", over=0.4)
    s.walls(-2.9, 9.9, -39.3, -28.9, 0, 6.4)                      # 1943 addition 41x42 ft
    s.roof_gable(-2.9, 9.9, -39.3, -28.9, 6.4, 7.0, axis="v", over=0.4)
    s.walls(-5.0, -2.9, -37.0, -32.1, 0, 3.2, sides="NSW")        # 1943 west brick addition 7x16 ft
    s.box(-5.15, -2.8, -37.15, -31.95, 3.2, 3.38, "roof")         # its flat roof
    s.walls(-5.6, -2.9, 9.5, 13.8, 0, 3.1, sides="NSW")           # west enclosed entry 7x14 ft
    s.box(-5.95, -2.65, 9.15, 14.15, 3.1, 3.5, "roof")            # entry mansard canopy
    s.box(7.8, 10.1, 9.5, 13.8, 2.95, 3.35, "roof")               # east lobby mansard canopy
    # Balcony + loading-dock slabs, brackets (7 ft, E&W).
    s.box(-5.0, -2.9, -28.9, 20.4, 3.25, 3.5, "trim")
    s.box(7.8, 9.9, -28.9, 20.4, 3.25, 3.5, "trim")
    s.box(-5.0, -2.9, -28.9, 20.4, 0, 0.25, "trim")               # dock slab west
    s.box(7.8, 9.9, -28.9, 20.4, 0, 0.25, "trim")                 # dock slab east
    for v in range(-26, 20, 6):
        s.box(7.8, 9.7, v - 0.18, v + 0.18, 2.55, 3.25, "trim")   # balcony brackets E
        s.box(-4.8, -2.9, v - 0.18, v + 0.18, 2.55, 3.25, "trim") # balcony brackets W
    # Girder bays: infill panel + horizontal sliding window + louver.
    def bay(face_x, vc, h0, panel_mat, door=False):
        sgn = 1 if face_x > 0 else -1
        s.box(min(face_x, face_x + sgn * 0.14), max(face_x, face_x + sgn * 0.14),
              vc - 1.55, vc + 1.55, h0, h0 + 2.55, panel_mat)
        fx = face_x + sgn * 0.14
        seg = ((fx, vc - 1.55), (fx, vc + 1.55)) if sgn > 0 else ((fx, vc + 1.55), (fx, vc - 1.55))
        if door:
            s.win(seg, 0.28, 1.0, h0 + 0.05, h0 + 2.15, "door", mat="roof")
            s.win(seg, 0.72, 1.35, h0 + 1.25, h0 + 2.3, mat="roof")
        else:
            s.win(seg, 0.5, 2.3, h0 + 1.3, h0 + 2.35, mat="roof")
            s.box(min(fx, fx + sgn * 0.06), max(fx, fx + sgn * 0.06),
                  vc - 0.55, vc + 0.55, h0 + 0.35, h0 + 0.95, "roof")  # louvered ventilator
    tower_bays = [20.4 - (i + 0.5) * 3.95 for i in range(4)]      # 4 bays E&W
    for fl in range(6):
        h0 = 0.35 + fl * 2.98
        for vc in tower_bays:
            bay(7.8, vc, h0, "trim" if fl >= 2 else "accent", door=(fl < 2))
            if not (abs(vc - 14.48) < 0.1):                       # west glass shaft bay, below
                bay(-2.9, vc, h0, "trim" if fl >= 2 else "accent", door=(fl < 2))
    wing_bays = [4.6 - (i + 0.5) * 6.7 for i in range(5)]         # 5 bays E&W
    for fl in range(2):
        h0 = 0.35 + fl * 3.05
        for vc in wing_bays:
            bay(7.8, vc, h0, "accent", door=True)
            bay(-2.9, vc, h0, "accent", door=True)
    add_bays = [-28.9 - (i + 0.5) * 5.2 for i in range(2)]        # 1943 addition E&W bays
    for fl in range(2):
        h0 = 0.35 + fl * 3.05
        for vc in add_bays:
            bay(9.9, vc, h0, "accent", door=True)
            if fl == 1:
                bay(-2.9, vc, h0, "accent", door=True)
    # South end: ground windows, second-storey bays bricked over.
    for t in (0.25, 0.75):
        s.win(((-2.9, -39.3), (9.9, -39.3)), t, 2.0, 0.9, 2.6, mat="roof")
    for uc in (0.3, 6.7):
        s.box(uc - 1.6, uc + 1.6, -39.48, -39.3, 3.7, 6.2, "accent")  # bricked-over bay
    # Boiler house: exposed basement north, documented window counts.
    s.band(-5.7, 9.2, 20.4, 35.0, 0, 1.15, mat="trim", off=0.08)  # concrete foundation/basement
    N = ((9.2, 35.0), (-5.7, 35.0))
    for t in (0.18, 0.4, 0.62, 0.84):                             # north: 4 + 3 = 7 sliding
        s.win(N, t, 1.6, 3.5, 5.0, mat="roof")
    for t in (0.28, 0.52, 0.76):
        s.win(N, t, 1.6, 6.1, 7.6, mat="roof")
    for t in (0.25, 0.75):
        s.win(N, t, 1.1, 0.55, 1.7, mat="roof")                   # basement windows
    s.win(N, 0.5, 1.1, 0.0, 2.3, "door", mat="accent")            # basement entrance
    E = ((9.2, 20.4), (9.2, 35.0))                                # east: 3 sliding + entrance
    s.win(E, 0.3, 1.6, 3.5, 5.0, mat="roof"); s.win(E, 0.62, 1.6, 3.5, 5.0, mat="roof")
    s.win(E, 0.46, 1.6, 6.1, 7.6, mat="roof")
    s.win(E, 0.85, 1.1, 1.15, 3.3, "door", mat="accent")
    s.steps(E, 0.85, w=1.6, top=1.15, n=6)                        # metal stair (stone-form steps)
    W = ((-5.7, 35.0), (-5.7, 20.4))                              # west: 2 sliding, aligned
    s.win(W, 0.5, 1.6, 3.5, 5.0, mat="roof"); s.win(W, 0.5, 1.6, 6.1, 7.6, mat="roof")
    for t in (0.18, 0.82):                                        # 3 smaller bricked units (2 shown + 1)
        s.seg((-5.78, 35.0 - 14.6 * t - 0.7), (-5.78, 35.0 - 14.6 * t + 0.7), 4.0, 5.6, "accent", off=0.03)
    s.seg((-5.78, 26.0), (-5.78, 27.4), 6.4, 7.9, "accent", off=0.03)
    for i in range(7):                                            # monitor 7 bricked bays, west face
        v = 23.2 + i * 1.4
        s.seg((-4.86, v), (-4.86, v + 0.95), 9.0, 9.8, "accent", off=0.03)
    # West glass elevator shaft, 2nd bay from north, full height.
    s.box(-3.45, -2.9, 13.0, 16.0, 0, EAVE, "roof")
    for fl in range(6):
        s.box(-3.52, -3.45, 13.15, 15.85, 0.6 + fl * 2.98, 2.5 + fl * 2.98, "trim")
    s.win(((-5.6, 9.5), (-2.9, 9.5)), 0.5, 1.0, 0.0, 2.3, "door", mat="accent")
    s.win(((7.8, 13.8), (7.8, 9.5)), 0.5, 1.4, 0.0, 2.6, "door", mat="accent")  # east lobby door
    # Fire escape, north side of tower above boiler roof.
    for fl in range(2, 6):
        h = 0.35 + fl * 2.98
        s.box(-1.0, 3.0, 20.4, 21.35, h - 0.12, h, "roof")
        s.rail(((-1.0, 21.3), (3.0, 21.3)), h, h + 0.95, n=7)
    s.box(2.75, 2.95, 20.9, 21.1, 6.3, 17.8, "roof")              # ladder upright
    # Dark metal mansard canopy bands below eaves (not red, thinner).
    s.band(-2.9, 7.8, 4.6, 20.4, EAVE - 0.85, EAVE - 0.2, mat="roof", off=0.3)
    s.band(-2.9, 7.8, -28.9, 4.6, 5.7, 6.25, mat="roof", off=0.28)
    s.band(-2.9, 9.9, -39.3, -28.9, 5.7, 6.25, mat="roof", off=0.28)
    s.rail(((-5.0, -28.9), (-5.0, 20.4)), 3.5, 4.45, n=28)
    s.rail(((9.9, -28.9), (9.9, 20.4)), 3.5, 4.45, n=28)
    for v in (-25.0, -18.4, -11.8, -5.2, 1.4):                    # muted brick girder accents, wing
        s.box(7.8, 8.0, v - 0.26, v + 0.26, 0, 6.4, "accent")
        s.box(-3.1, -2.9, v - 0.26, v + 0.26, 0, 6.4, "accent")
    s.steps(((7.8, -28.9), (9.9, -28.9)), 0.5, w=1.8, top=3.5, n=10)   # exterior stairs, south ends
    s.steps(((-5.0, -28.9), (-2.9, -28.9)), 0.5, w=1.8, top=3.5, n=10)
    s.box(9.9, 11.1, -37.5, -30.5, 3.35, 3.55, "accent")          # 1943 east wood deck, 2nd storey
    s.rail(((11.05, -37.5), (11.05, -30.5)), 3.55, 4.45, n=10)
    s.brackets(((7.8, 4.6), (7.8, 20.4)), EAVE - 0.95, n=8)      # concrete eave brackets
    s.brackets(((-2.9, 20.4), (-2.9, 4.6)), EAVE - 0.95, n=8)
    # --- Principal northern resources on footprint 905a6c60 ---
    # Elliptical elevator 50 ft EW x 40 ft NS, 144 ft, south end.
    ell = [(-0.3 + 7.6 * math.cos(a), 46.7 + 6.1 * math.sin(a))
           for a in [i * math.pi / 12 for i in range(24)]]
    s.prism(ell, 0, 43.9, "wall", cap="roof")
    for h in (29.0, 34.0, 39.0):                                  # 3 tiers, upper third
        for uc in (-3.2, 0.8):
            s.box(uc - 0.45, uc + 0.45, 40.45, 40.75, h, h + 1.1, "roof")   # south
        s.box(7.05, 7.35, 45.2, 46.1, h, h + 1.1, "roof")         # east
        s.box(-7.95, -7.65, 45.2, 46.1, h, h + 1.1, "roof")       # west
    s.box(-3.4, 2.8, 40.3, 40.62, 11.0, 19.5, "trim")             # south sign panel, no lettering
    s.box(-3.4, 2.8, 40.24, 40.56, 11.0, 13.6, "accent")
    s.box(6.2, 10.4, 42.8, 50.2, 0, 3.4, "wall")                  # east unloading shed
    s.roof_shed_u(6.2, 10.4, 42.8, 50.2, 4.1, 3.4, over=0.2)
    # Fourteen 30 ft tanks, 110 ft, seven interlocking pairs.
    for uc in (-3.5, 2.8):
        for i in range(7):
            s.cyl(uc, 57.5 + i * 5.9, 4.57, 0, 33.5, mat="wall", seg=20)
    s.box(-2.0, 1.3, 54.0, 95.0, 33.4, 34.9, "trim")              # top gallery
    s.box(-2.15, 1.45, 53.85, 95.15, 34.9, 35.15, "roof")
    # Circular smokestack, SE side, above elevator.
    s.cyl(6.6, 43.6, 1.35, 0, 47.5, mat="wall", seg=16)
    s.cyl(6.6, 43.6, 1.55, 47.5, TOTAL, mat="trim", seg=16)
    # Covered conveyor across the narrow gap to the mill.
    s.box(-1.1, 1.1, 34.6, 41.4, 5.6, 7.1, "trim")
    s.box(-1.25, 1.25, 34.5, 41.5, 7.1, 7.35, "roof")
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Tower eave 18.3 m ridge 19.2 m (63 ft documented), boiler eave 8.4 m, south wing ridge 7.0 m (23 ft); grain elevator 43.9 m (144 ft), tanks 33.5 m (110 ft), smokestack 48.0 m; stage-5 fix, HELD pending re-judge.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "heldReason": "HELD stage3 mean 2.4; stage5 pending-rejudge: elevator/tanks/smokestack modelled on merged footprint 905a6c60, west candidate 38e5ccdd taken as excluded Firestone building and unmodelled, west mill outline bulge exceeds balcony/entry, anchor unverified"}))
