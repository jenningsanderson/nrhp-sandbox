#!/usr/bin/env python3
"""Sheridan Inn, Broadway and 5th St, Sheridan (66000762, NHL).
Evidence: nomination Section 7 read, 1975 photos viewed. 1893 Thomas
Kimball, 145 ft long, three-storey L-shaped wood-frame inn, 64 bedrooms
on floors 2-3 under a gambrel roof, each with its own dormer (69 dormers:
shed-roofed 2nd floor, gabled 3rd), roof melting into broad porches
(~30 ft, two sides) with gently sloping board floors, stone chimney.
Match: named 1c30d637 'Sheridan Inn', point-in-footprint, polygon overlap
1.00, 1804.5 m2, 41.6 x 47.2 m. FootprintProblem: outline is the L wings
plus the later single-storey SW annex merged/filled (only a NW notch);
modelled as east (Broadway) + north (5th St) gambrel wings meeting at NE
corner, porches east/north, SW annex one storey - wing split estimated
from photos, anchor unverified. u=east, v=north. No arguments; writes
candidate.gltf. No generator."""
FOOTPRINTS=[
 {'gersId': '1c30d637-fae2-4c25-80b2-bda254e10ad6', 'version': 1, 'outline': [[-106.9536689, 44.8062823], [-106.953661, 44.8066853], [-106.9541073, 44.8066898], [-106.9541099, 44.806561], [-106.9541757, 44.8065616], [-106.9541816, 44.8062687], [-106.9537918, 44.8062648], [-106.9537915, 44.8062835], [-106.9536689, 44.8062823]]},
]
import math, sys
from pathlib import Path

REF = "66000762"; NAME = "Sheridan Inn"
GERS = "1c30d637-fae2-4c25-80b2-bda254e10ad6"
ANG = 0; EAVE = 7.8; TOTAL = 12.0
WALL = [0.88, 0.84, 0.74, 1]; ROOF = [0.3, 0.26, 0.22, 1]
ACCENT = [0.45, 0.4, 0.36, 1]; TEXTURE = "clapboard"
ANCHOR = (-106.9539359625, 44.806449625)
WKB = "01030000000100000009000000962d48e908bd5ac0fdeb2642346746401f9e25c808bd5ac0fcd4c27641674640fe97101810bd5ac02682829c416746408d52f82210bd5ac0529d0e643d674640d388f43611bd5ac0cf1a17693d6746407a9cb34f11bd5ac0eb2411d0336746405a0cc3ec0abd5ac03ff559af33674640faec80eb0abd5ac0f7e6374c34674640962d48e908bd5ac0fdeb264234674640"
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
    # L wings: east (Broadway) wing and north (5th St) wing, gambrel roofs
    # built as two-slope roof quads; SW single-storey annex filling outline.
    def gambrel_v(u0, u1, v0, v1, eave, mid, ridge):
        um = (u0 + u1) / 2
        for a, b, ha, hb in ((u0, u0 + 2.2, eave, mid), (u0 + 2.2, um, mid, ridge),
                             (um, u1 - 2.2, ridge, mid), (u1 - 2.2, u1, mid, eave)):
            s.B.roof_quad("roof", (s.T(a, v0), ha), (s.T(b, v0), hb),
                          (s.T(b, v1), hb), (s.T(a, v1), ha))
        for v in (v0, v1):  # true gambrel-profile end wall
            prof = [(u0, eave), (u0 + 2.2, mid), (um, ridge), (u1 - 2.2, mid), (u1, eave)]
            for i in range(1, 4):
                s.B.g.triangle("wall", P(s.T(prof[0][0], v), prof[0][1]),
                               P(s.T(prof[i][0], v), prof[i][1]), P(s.T(prof[i + 1][0], v), prof[i + 1][1]))
    def gambrel_u(u0, u1, v0, v1, eave, mid, ridge):
        vm = (v0 + v1) / 2
        for a, b, ha, hb in ((v0, v0 + 2.2, eave, mid), (v0 + 2.2, vm, mid, ridge),
                             (vm, v1 - 2.2, ridge, mid), (v1 - 2.2, v1, mid, eave)):
            s.B.roof_quad("roof", (s.T(u0, a), ha), (s.T(u1, a), ha),
                          (s.T(u1, b), hb), (s.T(u0, b), hb))
        for u in (u0, u1):  # true gambrel-profile end wall
            prof = [(v0, eave), (v0 + 2.2, mid), (vm, ridge), (v1 - 2.2, mid), (v1, eave)]
            for i in range(1, 4):
                s.B.g.triangle("wall", P(s.T(u, prof[0][0]), prof[0][1]),
                               P(s.T(u, prof[i][0]), prof[i][1]), P(s.T(u, prof[i + 1][0]), prof[i + 1][1]))
    s.walls(7.0, 17.0, -19.0, 24.0, 0, EAVE)                    # east wing body
    gambrel_v(6.6, 17.4, -19.4, 24.4, EAVE, 10.3, TOTAL)
    s.walls(-13.0, 17.0, 13.0, 21.0, 0, EAVE)                   # north wing body
    gambrel_u(-13.4, 17.4, 12.6, 21.4, EAVE, 10.3, TOTAL)
    s.roof_shed_u(17.0, 21.6, -19.0, 21.0, 4.6, 3.9, over=0.15)  # east porch roof
    s.roof_shed_v(-13.0, 17.0, 21.0, 25.8, 4.6, 3.9, over=0.15)  # north porch roof
    s.box(17.0, 21.6, -19.0, 21.0, 0, 0.35, "accent")           # east porch board floor
    s.box(-13.0, 17.0, 21.0, 25.8, 0, 0.35, "accent")           # north porch board floor
    # Later SW annex as secondary low strips along south/west outline edges
    # only, leaving the inner corner of the L open (1975 photo 6); annex
    # roof in stone/tan accent, distinct from the dark gambrel.
    s.walls(-14.0, 7.0, -20.0, -9.0, 0, 3.4)                    # south annex strip
    s.walls(-19.0, -14.0, -20.0, 4.0, 0, 3.4)                   # west annex strip
    s.roof_shed_v(-14.0, 7.0, -20.0, -9.0, 3.55, 3.95, over=0.25, mat="accent")
    s.roof_shed_u(-19.0, -14.0, -20.0, 4.0, 3.55, 3.95, over=0.25, mat="accent")
    s.band(-14.0, 7.0, -20.0, -9.0, 3.15, 3.42, mat="trim", off=0.08)
    s.band(-19.0, -14.0, -20.0, 4.0, 3.15, 3.42, mat="trim", off=0.08)
    # Porch columns east + north.
    for v in range(-18, 22, 4):
        s.column(21.2, float(v), 0.35, 3.9, r=0.17)
    for u in range(-12, 18, 4):
        s.column(float(u), 25.4, 0.35, 3.9, r=0.17)
    # Ground floor tall windows/doors behind porches (11-window facade rhythm).
    for i in range(11):
        t = (i + 0.5) / 11
        s.win(((17.0, -19.0), (17.0, 21.0)), t, 1.25, 0.55, 3.5, mat="roof")
    for t in (0.3, 0.62):
        s.win(((17.0, -19.0), (17.0, 21.0)), t, 1.5, 0.15, 3.4, "door", mat="accent")
    for i in range(8):
        t = (i + 0.5) / 8
        s.win(((-13.0, 21.0), (17.0, 21.0)), t, 1.25, 0.55, 3.5, mat="roof")
    # Dormer rows on ALL gambrel slopes, regular 3.6 m bay rhythm: shed
    # dormers (2nd) + gabled (3rd), outer E/N and inner-L W/S slopes (62
    # modelled of documented 69; end/overlap slopes omitted rather than
    # intersecting the crossing wing).
    for i in range(11):
        v = -16.2 + i * 3.6
        s.dormer(16.9, v, "E", 7.55, w=1.15, h=1.45, depth=1.5)
        s.dormer(15.6, v + 1.8, "E", 9.35, w=0.95, h=1.35, depth=1.4)
    for i in range(8):
        u = -10.8 + i * 3.6
        s.dormer(u, 20.9, "N", 7.55, w=1.15, h=1.45, depth=1.5)
        s.dormer(u + 1.8, 19.6, "N", 9.35, w=0.95, h=1.35, depth=1.4)
    for i in range(7):
        v = -16.2 + i * 3.6
        s.dormer(7.1, v, "W", 7.55, w=1.15, h=1.45, depth=1.5)
        s.dormer(8.4, v + 1.8, "W", 9.35, w=0.95, h=1.35, depth=1.4)
    for i in range(5):
        u = -10.8 + i * 3.6
        s.dormer(u, 13.1, "S", 7.55, w=1.15, h=1.45, depth=1.5)
        s.dormer(u + 1.8, 14.4, "S", 9.35, w=0.95, h=1.35, depth=1.4)
    for i in range(7):
        t = (i + 0.5) / 7
        s.win(((7.0, 12.0), (7.0, -19.0)), t, 1.2, 0.7, 3.4, mat="roof")
    for i in range(5):
        t = (i + 0.5) / 5
        s.win(((-13.0, 13.0), (6.0, 13.0)), t, 1.2, 0.7, 3.4, mat="roof")
    for t in (0.3, 0.5, 0.7):
        s.win(((-13.0, 21.0), (-13.0, 13.0)), t, 1.1, 1.0, 3.4, mat="roof")
        s.win(((-13.0, 21.0), (-13.0, 13.0)), t, 1.0, 4.6, 6.9, mat="roof")
    # End/south/west windows and annex openings.
    for t in (0.3, 0.5, 0.7):
        s.win(((7.0, -19.0), (17.0, -19.0)), t, 1.1, 1.0, 3.4, mat="roof")
        s.win(((7.0, -19.0), (17.0, -19.0)), t, 1.0, 4.6, 6.9, mat="roof")
    for i in range(6):
        t = (i + 0.5) / 6
        s.win(((-14.0, -20.0), (7.0, -20.0)), t, 1.5, 1.0, 2.9, mat="roof")
    for i in range(5):
        t = (i + 0.5) / 5
        s.win(((-19.0, 4.0), (-19.0, -20.0)), t, 1.5, 1.0, 2.9, mat="roof")
    s.chimney(14.5, 2.0, 8.0, 13.2, w=1.7, mat="accent")        # massive stone chimney
    # Materials/refinement: porch rails, eave bands, entrance steps, sign post.
    s.rail(((21.5, -19.0), (21.5, 21.0)), 0.35, 1.15, n=28)
    s.rail(((-13.0, 25.7), (17.0, 25.7)), 0.35, 1.15, n=22)
    s.band(7.0, 17.0, -19.0, 24.0, 7.45, 7.78, mat="trim", off=0.09)
    s.band(-13.0, 17.0, 13.0, 21.0, 7.45, 7.78, mat="trim", off=0.09)
    s.band(7.0, 17.0, -19.0, 24.0, 0, 0.55, mat="accent", off=0.08)
    s.steps(((21.6, -19.0), (21.6, 21.0)), 0.5, w=3.2, top=0.5, n=3)
    s.box(20.9, 21.15, -14.2, -13.95, 0, 4.6, "accent")
    s.box(19.9, 22.1, -14.25, -13.9, 3.1, 4.55, "trim")         # inn sign board
    s.box(19.9, 22.1, -14.3, -14.25, 3.05, 4.6, "accent")
    s.box(19.9, 22.1, -13.9, -13.85, 3.05, 4.6, "accent")

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Three-storey gambrel inn: porch roof ~4.2 m, gambrel eave 7.8 m, ridge 12.0 m, from nomination/photos proportion.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "heldReason": "HELD stage3 mean 2.50; stage5 pending-rejudge; footprintProblem wrong-shape, merged L+annex, anchor unverified"}))
