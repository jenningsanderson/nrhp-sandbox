#!/usr/bin/env python3
"""Evidence: Section 7 + Photos PDF (front, front+side, detail) viewed. 1924
Italian Renaissance, 3-storey brick, 94x96 ft, facade west to C St, flat tar/
gravel roof behind parapet, central pavilion recessed upper / advanced 5-bay
arcade entry ground, balcony with terra-cotta balustrade, french doors under
broken pediment 'BPOE 624', alternating pedimented 2nd-floor windows, 3rd-floor
arched recesses with casements + green terra-cotta diamonds, full entablature,
shields; north (Second St) entry, plain rear/south. Match: named footprint
29.4x30.2 m = 96x99 ft vs nomination 94x96, score 41.2. u along facade (NE),
v inward NW, front v=-14.8, north end u=+15.1.
No arguments; writes candidate.gltf. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '89f1a4db-0b8d-4e97-b768-aefd9711adb8', 'version': 2, 'outline': [[-109.2189243, 41.5845865], [-109.2191269, 41.5848043], [-109.2194254, 41.5846491], [-109.2192228, 41.5844312], [-109.2189243, 41.5845865]]},
]
import math, sys
from pathlib import Path
REF = "93001383"; NAME = "Rock Springs Elks' Lodge No. 624"; GERS = "89f1a4db-0b8d-4e97-b768-aefd9711adb8"
ANG = 35; EAVE = 12.2; TOTAL = 14.6
WALL = [0.52, 0.3, 0.22, 1]; ROOF = [0.3, 0.27, 0.25, 1]; ACCENT = [0.78, 0.7, 0.58, 1]; TEXTURE = "brick"
ANCHOR = (-109.21917485, 41.58461777)
WKB = "010300000001000000050000002e3311db024e5bc07097fdbad3ca4440214bd52c064e5bc0b48707dedaca44405a3ad5100b4e5bc063111ec8d5ca4440672211bf074e5bc08a613da4ceca44402e3311db024e5bc07097fdbad3ca4440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder, [True, 2.4])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)
def t_of(seg, coord, axis=0):
    a, b = seg; return (coord - a[axis]) / (b[axis] - a[axis])
def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    # Stage 5 (judge fix): plan trimmed to nomination 94x96 ft = 28.6x29.3 m
    # (u -14.3..14.3, v -14.65..14.65 incl. advanced arcade); stepped central
    # parapet/roof above wings; open rusticated arcade; corrected openings.
    s.walls(-14.3, -7.6, -14.2, 14.65, 0, 12.2); s.walls(7.6, 14.3, -14.2, 14.65, 0, 12.2)
    s.walls(-7.6, 7.6, -12.4, 14.65, 0, 13.0, sides="NEW")
    s.seg((-7.6, -12.4), (7.6, -12.4), 4.2, 13.0, "wall")   # recessed upper centre
    s.seg((-7.6, -13.1), (7.6, -13.1), 0, 4.2, "roof")      # dark arcade void
    s.walls(-7.6, 7.6, -14.65, -12.4, 0, 4.2, sides="EW")   # arcade cheeks
    s.seg((-7.6, -14.65), (7.6, -14.65), 3.35, 4.2, "wall") # arch band
    for i in range(6):                                        # thick rusticated piers
        u = -7.6 + i*3.04
        s.box(u-0.55, u+0.55, -14.85, -14.35, 0, 3.35, "wall")
        for h in (0.8, 1.6, 2.4):                             # rustication joints
            s.box(u-0.58, u+0.58, -14.9, -14.3, h, h+0.09, "accent")
    # two roof heights + stepped parapets, shield centred on each block
    for u0, u1, top in ((-14.3, -7.6, 12.2), (7.6, 14.3, 12.2), (-7.6, 7.6, 13.0)):
        v0 = -14.2 if abs(u0) > 7.7 or u1 > 7.7 else -12.4
        s.box(u0, u1, v0, 14.65, top, top+0.18, "roof")
        s.band(u0, u1, v0, 14.65, top-0.75, top, "accent", 0.16)   # entablature
        s.band(u0, u1, v0, 14.65, top, top+0.5, "wall", 0.06)      # parapet
        s.band(u0, u1, v0, 14.65, top+0.5, top+0.68, "accent", 0.1)  # coping
    for u, top in ((-10.95, 12.2), (0, 13.0), (10.95, 12.2)):  # parapet shields+crests
        v = -12.4 if u == 0 else -14.2
        s.box(u-0.65, u+0.65, v-0.28, v+0.05, top+0.35, top+1.25, "accent")
        s.box(u-0.4, u+0.4, v-0.34, v-0.02, top+0.55, top+1.05, "wall")
        s.box(u-0.18, u+0.18, v-0.3, v, top+1.25, top+1.6, "accent")
        for du in (-1.15, 1.15):                               # scrolls flanking shield
            s.box(u+du-0.35, u+du+0.35, v-0.22, v+0.02, top+0.45, top+0.8, "accent")
    # modillion/dentil rhythm under front entablatures
    s.brackets(((-14.3, -14.42), (-7.6, -14.42)), 11.5, n=9)
    s.brackets(((7.6, -14.42), (14.3, -14.42)), 11.5, n=9)
    s.brackets(((-7.6, -12.62), (7.6, -12.62)), 12.3, n=20)
    # openings: wing 3rd floor rectangular double-hung (not arched)
    front_w = ((-14.3, -14.2), (-7.6, -14.2)); front_e = ((7.6, -14.2), (14.3, -14.2))
    for seg in (front_w, front_e):
        for t in (0.28, 0.72):
            s.win(seg, t, 1.15, 1.0, 3.3); s.win(seg, t, 1.15, 5.1, 7.7)
            s.win(seg, t, 1.15, 9.2, 11.4)
    centre = ((-7.6, -12.4), (7.6, -12.4))
    s.win(centre, 0.5, 1.8, 4.25, 7.0, "door")                # rescaled french doors
    for t in (0.16, 0.33, 0.67, 0.84):
        s.win(centre, t, 1.2, 5.1, 7.7)
    for t in (0.2, 0.4, 0.6, 0.8):                             # central arched recesses
        s.win(centre, t, 1.3, 9.2, 11.9, "arch", mat="roof")
    for i in range(5):                                         # open arcade arches
        u = -6.08 + i*3.04
        s.win(((-7.6, -14.65), (7.6, -14.65)), t_of(((-7.6, -14.65), (7.6, -14.65)), u),
              1.85, 0.0, 3.35, "arch", mat="roof")
        s.box(u-0.34, u+0.34, -14.95, -14.55, 3.0, 3.85, "accent")  # oversized keystone
    # differentiated side/rear elevations (text): north entry, south 3 entries
    # + 5 ground windows, rear yellow-brick face w/ large industrial windows
    north = ((14.3, -14.2), (14.3, 14.65)); south = ((-14.3, 14.65), (-14.3, -14.2))
    rear = ((14.3, 14.65), (-14.3, 14.65))
    s.seg((14.3, 14.65), (-14.3, 14.65), 0, 12.2, "accent", 0.03)  # yellow face brick
    for i in range(5):
        t = (i+0.5)/5
        s.win(north, t, 1.1, 5.1, 7.7); s.win(north, t, 1.1, 9.2, 11.4)
        if i != 0: s.win(north, t, 1.1, 1.0, 3.3)
        s.win(south, t, 1.1, 5.1, 7.7); s.win(south, t, 1.1, 9.2, 11.4)
        s.win(south, t, 1.0, 1.0, 3.3)
    s.win(north, 0.1, 1.5, 0, 3.1, "door")                     # Second St entry
    for t in (0.2, 0.5, 0.8):
        s.win(south, t, 1.25, 0, 3.0, "door")                  # south three entries
    for i in range(4):
        t = (i+0.5)/4
        s.win(rear, t, 2.3, 4.9, 7.9); s.win(rear, t, 2.3, 9.0, 11.6)
        s.win(rear, t, 1.4, 0.9, 3.3)
    # solid terra-cotta balustrade balcony over arcade
    s.box(-7.6, 7.6, -14.85, -12.3, 4.05, 4.28, "accent")
    s.box(-7.6, 7.6, -14.82, -14.55, 4.28, 4.62, "accent")     # solid lower rail
    s.rail(((-7.6, -14.68), (7.6, -14.68)), 4.62, 5.28, n=37)  # balusters+top rail
    for u in (-7.3, 7.3):
        s.box(u-0.3, u+0.3, -14.9, -14.4, 4.28, 5.4, "accent")  # end newels
    # belt courses, rusticated base, alternating pediments, cartouches
    s.band(-14.3, 14.3, -14.2, 14.65, 4.2, 4.55, "accent", 0.12)
    s.band(-14.3, 14.3, -14.2, 14.65, 8.35, 8.6, "accent", 0.09)
    s.band(-14.3, 14.3, -14.2, 14.65, 0, 0.85, "wall", 0.09)   # rusticated base
    for h in (0.28, 0.56):
        s.band(-14.3, 14.3, -14.2, 14.65, h, h+0.07, "accent", 0.11)
    for k, u in enumerate((-12.42, -9.48, 9.48, 12.42)):       # wing pediments
        if k % 2 == 0:  # triangular
            s.B.g.triangle("accent", P(s.T(u-0.9, -14.38), 7.75), P(s.T(u+0.9, -14.38), 7.75),
                           P(s.T(u, -14.38), 8.3))
        else:           # segmental
            s.box(u-0.9, u+0.9, -14.45, -14.12, 7.75, 8.02, "accent")
            s.box(u-0.55, u+0.55, -14.45, -14.12, 8.02, 8.24, "accent")
    for k, u in enumerate((-5.17, -2.58, 2.58, 5.17)):         # centre pediments
        if k % 2:
            s.B.g.triangle("accent", P(s.T(u-0.9, -12.58), 7.75), P(s.T(u+0.9, -12.58), 7.75),
                           P(s.T(u, -12.58), 8.3))
        else:
            s.box(u-0.9, u+0.9, -12.65, -12.32, 7.75, 8.02, "accent")
            s.box(u-0.55, u+0.55, -12.65, -12.32, 8.02, 8.24, "accent")
    # broken pediment + consoles + 'BPOE 624' frieze (lettering as ticks)
    s.box(-1.7, 1.7, -12.68, -12.3, 7.35, 7.72, "accent")
    for i in range(7):
        s.box(-1.35+i*0.45-0.11, -1.35+i*0.45+0.11, -12.74, -12.66, 7.44, 7.64, "roof")
    for sgn in (-1, 1):
        s.B.g.triangle("accent", P(s.T(sgn*0.35, -12.6), 7.72), P(s.T(sgn*1.85, -12.6), 7.72),
                       P(s.T(sgn*0.35, -12.6), 8.45))
        s.box(sgn*1.55-0.16, sgn*1.55+0.16, -12.66, -12.3, 6.7, 7.35, "accent")  # console
    for u in (-3.87, 0, 3.87):                                  # cartouches
        s.box(u-0.3, u+0.3, -12.6, -12.34, 8.75, 9.15, "accent")
    for u in (-4.56, -1.52, 1.52, 4.56):                        # diamonds in blind arches
        a, b = s.T(-7.6, -12.4), s.T(7.6, -12.4)
        s.B.poly(a, b, (u+7.6)/15.2, 0.72, [(0, 12.42), (0.5, 12.05), (0, 11.68), (-0.5, 12.05)],
                 "roof", 0.1)
    return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, "Stage-5 fix: 94x96 ft plan, wing eave 12.2 m, stepped central parapet/shield to 14.6 m by photo proportion.")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"stage": 5, "status": "HELD-PENDING-REJUDGE", "heldReason": "stage-3 mean 3.3 HELD; stage-5 fix pending re-judge; anchor unverified"}))
