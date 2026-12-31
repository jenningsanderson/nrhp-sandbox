#!/usr/bin/env python3
"""Wilcox, Albert Spencer, Building, 4420 Rice St, Lihue (Hart Wood).
Individual sculpt from nomination Section 7 + Photos PDF pp.1,3
(southern side; eastern view): single-story beige concrete and native
black/brown lava rock, half basement, high-pitched blue tile roof
adapting the steep Hawaiian grass roof; entrance lanai a rectilinear
concrete frontispiece scored as cut stone with three arched openings,
Roman Ionic columns, half-round niches, molded beltcourse, broken
pediment over the centre arch above the parapet, eight brick risers;
gable-end and rear walls lava-rock veneer in horizontal bands divided
by concrete strips, Palladian window centred in each gable end,
steel-framed paned windows.
Footprint 963d48de (5.0 m): near-square 19.5 m (SSW-NNE) x 20.2 m.
Frame: u at 79.9 deg = SSW gable (u=-9.75) to NNE gable (u=9.75);
v = u+90, ESE lanai front v=-10.12, WNW rear v=10.12. Hall occupies
v=-5..10.12, lanai v=-10.12..-5. Anchor = footprint ring vertex-mean."""
import math, sys
from pathlib import Path
REF = "79000760"; NAME = "Wilcox, Albert Spencer, Building"; GERS = "963d48de-f890-4d88-8ed1-bcfe7ad1d04a"
ANG = 79.9; EAVE = 5.0; TOTAL = 10.8
# accent softened to dark brown-black lava rock / arch void / glass
WALL = [0.78, 0.70, 0.58, 1]; ROOF = [0.24, 0.36, 0.50, 1]; ACCENT = [0.27, 0.22, 0.18, 1]; TEXTURE = "ashlar"
ANCHOR = (-159.367545, 21.97662725)
WKB = "010300000001000000050000009cc3b5dac3eb63c06bb6f292fff9354097adf545c2eb63c0f5b9da8afdf9354020f0c000c2eb63c0901150e108fa354025068195c3eb63c0a7052ffa0afa35409cc3b5dac3eb63c06bb6f292fff93540"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '963d48de-f890-4d88-8ed1-bcfe7ad1d04a', 'version': 4, 'outline': [[-159.367658, 21.976556], [-159.367465, 21.976525], [-159.367432, 21.976698], [-159.367625, 21.97673], [-159.367658, 21.976556]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS = footprint_from_wkb(WKB, ANCHOR[0], ANCHOR[1])
T, TH = uv_transform(ANG)

def build():
    s = UVSculptor(PTS, T, TH)
    B = s.B
    def pane(seg, t, w, h0, h1, mat="accent", frame="trim", off=0.07):
        a, b = T(*seg[0]), T(*seg[1])
        if frame:
            B.poly(a, b, t, w + 0.16, [(-.5, h0 - .05), (.5, h0 - .05),
                   (.5, h1 + .05), (-.5, h1 + .05)], frame, off - 0.02)
        B.poly(a, b, t, w, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], mat, off)
    def arch_pane(seg, t, w, h0, h1, mat="accent", frame="trim", off=0.07):
        def outline(wid, hh0, hh1):
            r = wid / 2; spring = hh1 - r
            o = [(-.5, hh0), (.5, hh0), (.5, spring)]
            for i in range(1, 9):
                ang = math.pi * i / 8
                o.append((0.5 * math.cos(ang), spring + r * math.sin(ang)))
            o.append((-.5, spring)); return o
        a, b = T(*seg[0]), T(*seg[1])
        if frame:
            B.poly(a, b, t, w + 0.3, outline(w + 0.3, h0 - 0.05, h1 + 0.15),
                   frame, off - 0.02)
        B.poly(a, b, t, w, outline(w, h0, h1), mat, off)
    # main hall over half basement, pulled inside the footprint so roof
    # eaves stay within it; steep blue-tile gable, lava-rock gable ends
    s.walls(-9.75, 9.75, -5.0, 8.6, 0, EAVE)
    s.roof_gable(-9.75, 9.75, -5.0, 8.6, EAVE, TOTAL, axis="u", over=0.3,
                 gable="accent")
    s.box(-9.82, 9.82, -5.06, 8.66, 0, 0.85, "accent")  # half-basement
    # rear reading-lanai projection within the footprint, clerestory
    # strip under its flat roof (Section 7)
    s.walls(-6.0, 6.0, 8.6, 9.95, 0, 4.15)
    s.box(-6.25, 6.25, 8.45, 10.08, 4.15, 4.38, "trim")
    rear_lanai = ((6.0, 9.95), (-6.0, 9.95))
    pane(rear_lanai, 0.5, 10.4, 3.5, 4.05)
    for u in (-6.0, 6.0):
        side = ((u, 9.95), (u, 8.6)) if u > 0 else ((u, 8.6), (u, 9.95))
        pane(side, 0.5, 1.0, 3.5, 4.05)
    # entrance lanai frontispiece, front face inside the footprint east
    # edge (v=-10.12), raised parapet to 6.4 m with a trim cap
    s.walls(-8.5, 8.5, -9.85, -5.0, 0, 6.4, sides="SN")
    s.walls(-8.5, 8.5, -9.85, -5.0, 0, 6.4, sides="EW")
    s.box(-8.68, 8.68, -10.02, -4.82, 6.4, 6.6, "trim")      # parapet cap
    s.box(-8.62, 8.62, -10.04, -9.68, 5.02, 5.38, "trim")    # beltcourse
    s.box(-8.62, 8.62, -10.0, -9.72, 4.82, 4.96, "trim")     # belt bead
    s.box(-8.62, 8.62, -10.0, -9.72, 0.82, 1.08, "trim")     # plinth band
    s.box(-8.56, 8.56, -9.98, -9.76, 5.86, 5.98, "trim")     # scored line
    # broken pediment over the centre arch: two raking segments rising
    # toward a central gap, projecting above the parapet line
    for u0, u1 in ((-3.6, -0.5), (0.5, 3.6)):
        h_in, h_out = 7.62, 6.95
        # inner end (near the central gap) is the high end
        prof = [(u0, 6.6), (u1, 6.6),
                (u1, h_in if abs(u1) < abs(u0) else h_out),
                (u0, h_in if abs(u0) < abs(u1) else h_out)]
        for v in (-10.02, -9.55):
            B.g.quad("wall", *[P(T(u, v), h) for u, h in prof], u=3, v=2)
        B.g.quad("trim", P(T(prof[3][0], -10.08), prof[3][1]),
                 P(T(prof[2][0], -10.08), prof[2][1]),
                 P(T(prof[2][0], -9.5), prof[2][1]),
                 P(T(prof[3][0], -9.5), prof[3][1]), u=3, v=2)
    s.box(-0.32, 0.32, -10.02, -9.6, 6.6, 7.15, "trim")  # centre block
    # three arched openings with double doors read inside each arch:
    # dark arch void, beige double door distinct from it
    lanai = ((-8.5, -9.85), (8.5, -9.85))
    for t in (0.22, 0.50, 0.78):
        arch_pane(lanai, t, 2.7, 1.08, 4.78)
        pane(lanai, t, 1.85, 1.08, 3.72, mat="wall", frame="accent", off=0.11)
        pane(lanai, t, 0.09, 1.08, 3.72, mat="accent", frame=None, off=0.14)
        pane(lanai, t, 1.85, 2.62, 2.72, mat="accent", frame=None, off=0.13)
    # paired Roman Ionic columns on the four piers flanking the arches,
    # with capitals and bases; half-round niche with urn between each
    # pair, above the beltcourse line of the pier face
    for c in (-7.35, -2.38, 2.38, 7.35):
        for du in (-0.44, 0.44):
            s.column(c + du, -9.94, 1.08, 4.52, r=0.16)
            s.box(c + du - 0.27, c + du + 0.27, -10.1, -9.78, 4.52, 4.78,
                  "trim")
            s.box(c + du - 0.25, c + du + 0.25, -10.08, -9.8, 1.08, 1.32,
                  "trim")
        t = (c + 8.5) / 17.0
        arch_pane(lanai, t, 0.58, 3.05, 4.62, off=0.09)
        pane(lanai, t, 0.3, 3.3, 3.95, mat="trim", frame=None, off=0.12)
    # eight brick risers to the lanai floor (steps may project)
    s.steps(lanai, 0.50, w=4.2, top=1.08, n=8)
    # small window in each lanai side wall
    for seg in (((-8.5, -5.0), (-8.5, -9.85)), ((8.5, -9.85), (8.5, -5.0))):
        pane(seg, 0.5, 0.75, 2.6, 4.2)
    # true Palladian window centred in each lava-rock gable end:
    # tall arched centre light, narrower flat side lights, shared sill;
    # lower gable windows aligned between the concrete lava bands
    for seg in (((9.75, -5.0), (9.75, 8.6)), ((-9.75, 8.6), (-9.75, -5.0))):
        arch_pane(seg, 0.50, 1.15, 5.55, 8.65)
        for t in (0.415, 0.585):
            pane(seg, t, 0.62, 5.55, 7.55)
        pane(seg, 0.50, 3.1, 5.32, 5.5, mat="trim", frame=None, off=0.10)
        for t in (0.30, 0.70):
            pane(seg, t, 0.95, 1.55, 3.65)
    # rear hall windows either side of the reading lanai
    rear = ((9.75, 8.6), (-9.75, 8.6))
    for t in (0.10, 0.90):
        pane(rear, t, 1.1, 1.55, 3.65)
    # lava-rock veneer on gable ends + rear hall wall, wide concrete
    # band strips (windows sit between bands, not crossing them)
    for a, b in [((9.75, -5.0), (9.75, 8.6)), ((-9.75, 8.6), (-9.75, -5.0)),
                 ((9.75, 8.6), (-9.75, 8.6))]:
        B.wall(T(*a), T(*b), EAVE, "accent", 0, 0.045)
        for h in (0.95, 3.85, 4.72):
            B.strip(T(*a), T(*b), h, h + 0.34, "trim", 0.075)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
    "Single story over half basement, lanai floor ~1.1m (eight brick risers); hall eave 5.0, steep tile ridge total 10.8 from photo pitch vs 15.1m hall width.",
    photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate"))
