#!/usr/bin/env python3
"""Dayton Mercantile, 408 Main St, Dayton (16000264).
Evidence: nomination Section 7 read; embedded 2015 photos viewed (Photos
PDF not digitized separately). 1882/1901 two-storey wood-frame false-front
store, 50 x 53 ft, east facade to Main St: storefront picture windows,
two single entries + double-door/transom entry at south end to upstairs
hall, paneled band between floors, three 9-over-9 upper windows, pent-roof
band, Croghan's Hall nameplate, bracketed cornice, centre triangular
pediment with vent/dentils; hipped asphalt roof behind false front
(nomination also says gable hidden by facade; photos show hip); white
siding, green trim/roof; north wall mostly blank vertical siding; rear
(west) second-storey deck wrapping to south (1996), shed addition under,
south enclosed stair. Match: named c94ef355 'Dayton Mercantile' 2.3 m from
point, 284.5 m2, 20.2 x 15.5 m: NS width = 50 ft facade, EW depth =
53 ft body + rear deck + storefront awning (footprintProblem: merged
deck/awning depth, modelled as such). u=east, v=north, front +u.
No arguments; writes candidate.gltf. No generator."""
FOOTPRINTS=[
 {'gersId': 'c94ef355-0fb3-4f1b-b0a7-ef3e02da769f', 'version': 2, 'outline': [[-107.2628727, 44.875698], [-107.263123, 44.8756998], [-107.2631248, 44.8755796], [-107.2630089, 44.8755787], [-107.2630091, 44.8755616], [-107.2628748, 44.8755606], [-107.2628727, 44.875698]]},
]
import math, sys
from pathlib import Path

REF = "16000264"; NAME = "Dayton Mercantile"
GERS = "c94ef355-0fb3-4f1b-b0a7-ef3e02da769f"
ANG = 0; EAVE = 6.9; TOTAL = 9.2
WALL = [0.9, 0.89, 0.84, 1]; ROOF = [0.3, 0.44, 0.38, 1]
ACCENT = [0.2, 0.38, 0.32, 1]; TEXTURE = "clapboard"
ANCHOR = (-107.26300221666668, 44.87561305)
WKB = "01030000000100000007000000b86004e8d2d05ac018963fdf16704640d3f4d901d7d05ac08f0e59ee167046400fb16609d7d05ac0bb8509fe12704640a5034823d5d05ac07fc97cf6127046403ac31e24d5d05ac014d10a6712704640533cd3f0d2d05ac04455a75e12704640b86004e8d2d05ac018963fdf16704640"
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
    # Main 50 x 53 ft body (15.2 NS x 16.2 EW), hip roof, false front east,
    # rear deck volume west, storefront awning east.
    s.walls(-7.8, 8.4, -5.6, 9.6, 0, EAVE)
    s.roof_hip(-7.8, 7.9, -5.6, 9.6, EAVE, 8.6, inset=4.2, over=0.2)  # hip set behind false front
    s.seg((8.4, -5.6), (8.4, 9.6), 0, 9.0, "wall", off=0.05)   # false front
    s.B.g.triangle("wall", P(s.T(8.48, -0.4), 9.0), P(s.T(8.48, 4.4), 9.0),
                   P(s.T(8.48, 2.0), 10.1))                     # centre pediment
    s.B.g.triangle("accent", P(s.T(8.56, 0.15), 9.08), P(s.T(8.56, 3.85), 9.08),
                   P(s.T(8.56, 2.0), 9.92))                     # pediment trim field
    s.B.g.triangle("wall", P(s.T(8.62, 0.55), 9.14), P(s.T(8.62, 3.45), 9.14),
                   P(s.T(8.62, 2.0), 9.8))
    s.roof_shed_u(8.4, 10.2, -5.6, 9.6, 3.75, 3.45, over=0.12)  # storefront awning
    for v in (-5.2, -1.5, 2.0, 5.5, 9.2):
        s.column(10.05, v, 0, 3.45, r=0.11)
    s.box(-9.7, -7.8, -5.6, 9.6, 3.25, 3.45, "accent")         # rear deck slab
    s.walls(-9.7, -7.8, -5.6, 1.0, 0, 3.25, sides="SW")        # shed addition under deck
    s.box(-9.7, -6.0, -7.0, -5.6, 3.25, 3.45, "accent")        # deck wrap south
    s.walls(-4.5, -1.0, -7.0, -5.6, 0, 5.6, sides="SEW")       # south enclosed stair
    s.roof_shed_v(-4.5, -1.0, -7.0, -5.6, 5.35, 6.1, over=0.2)
    # East storefront: double door + transom at south end, two single entries
    # flanked by large picture windows; three 9-over-9 windows above.
    s.win(((8.4, -5.6), (8.4, 9.6)), 0.1, 1.7, 0.15, 2.9, "door", mat="accent")
    s.win(((8.4, -5.6), (8.4, 9.6)), 0.1, 1.7, 2.95, 3.45, mat="roof")
    for t in (0.42, 0.78):
        s.win(((8.4, -5.6), (8.4, 9.6)), t, 1.05, 0.15, 2.85, "door", mat="accent")
    for t in (0.26, 0.6, 0.93):
        s.win(((8.4, -5.6), (8.4, 9.6)), t, 2.0, 0.7, 3.35, mat="roof")
    for t in (0.25, 0.5, 0.75):
        s.win(((8.4, -5.6), (8.4, 9.6)), t, 1.05, 4.7, 6.6, mat="roof")
    for vc in (-1.8, 2.0, 5.8):                                # 9-over-9 sash bars
        for h in (5.32, 5.95):
            s.box(8.5, 8.56, vc - 0.52, vc + 0.52, h, h + 0.06, "trim")
    s.win(((8.62, -0.4), (8.62, 4.4)), 0.5, 0.62, 9.18, 9.62, mat="roof")  # pediment vent
    s.box(8.5, 10.1, 7.42, 7.58, 5.55, 6.45, "trim")            # projecting signboard
    s.box(8.5, 10.1, 7.38, 7.42, 5.5, 6.5, "accent")
    s.box(8.5, 10.1, 7.58, 7.62, 5.5, 6.5, "accent")
    # North blank wall: paired window at west end only.
    s.win(((-7.8, 9.6), (8.4, 9.6)), 0.1, 1.5, 4.6, 6.1, mat="roof")
    # South: upper door to deck, sliding window below deck.
    s.win(((8.4, -5.6), (-7.8, -5.6)), 0.78, 1.0, 3.5, 5.7, "door", mat="accent")
    s.win(((8.4, -5.6), (-7.8, -5.6)), 0.55, 1.6, 1.1, 2.5, mat="roof")
    # West rear: two sliding windows + door at deck level, window below.
    for t in (0.3, 0.62):
        s.win(((-7.8, 9.6), (-7.8, -5.6)), t, 1.6, 4.4, 5.9, mat="roof")
    s.win(((-7.8, 9.6), (-7.8, -5.6)), 0.85, 1.0, 3.45, 5.65, "door", mat="accent")
    s.win(((-7.8, 9.6), (-7.8, -5.6)), 0.45, 1.2, 1.0, 2.4, mat="roof")
    # Materials/refinement: paneled floor band, pent band + nameplate,
    # bracketed cornice, deck rails/posts, chimney.
    s.seg((8.4, -5.6), (8.4, 9.6), 3.92, 4.38, "trim", off=0.1)   # paneled floor band
    s.seg((8.4, -5.6), (8.4, 9.6), 3.84, 3.92, "accent", off=0.12)
    s.seg((8.4, -5.6), (8.4, 9.6), 4.38, 4.46, "accent", off=0.12)
    for i in range(10):
        v = -4.8 + i * 1.52
        s.box(8.52, 8.58, v, v + 0.07, 3.95, 4.35, "accent")
    s.roof_shed_u(8.4, 8.85, -5.6, 9.6, 7.22, 7.05, over=0.03)  # thin pent roof
    s.seg((8.4, -1.4), (8.4, 5.4), 7.48, 8.08, "trim", off=0.12)  # light nameplate panel
    s.seg((8.4, -1.4), (8.4, 5.4), 8.08, 8.16, "accent", off=0.13)
    s.seg((8.4, -1.4), (8.4, 5.4), 7.4, 7.48, "accent", off=0.13)
    for i in range(13):                                          # carved-letter ticks
        v = -0.9 + i * 0.47
        s.box(8.56, 8.6, v, v + 0.16, 7.64, 7.94, "accent")
    s.brackets(((8.55, -5.6), (8.55, 9.6)), 8.62, n=12)         # bracketed cornice
    s.seg((8.4, -5.6), (8.4, 9.6), 8.62, 8.82, "accent", off=0.14)
    s.seg((8.4, -5.6), (8.4, 9.6), 8.82, 8.9, "trim", off=0.15)
    s.rail(((-9.65, -5.6), (-9.65, 9.6)), 3.45, 4.45, n=16)
    s.rail(((-9.65, 9.6), (-7.8, 9.6)), 3.45, 4.45, n=3)
    s.rail(((-9.65, -7.0), (-6.0, -7.0)), 3.45, 4.45, n=6)
    for v in (-5.0, 0.0, 5.0, 9.2):
        s.column(-9.5, v, 0, 3.25, r=0.16)                       # substantial deck posts
    s.box(-9.72, -9.58, -5.6, 9.6, 2.95, 3.25, "accent")        # deck joist band
    for i in range(7):                                           # deck stair, south wrap
        s.box(-9.5 + i * 0.42, -9.08 + i * 0.42, -6.9, -5.75, 0, 3.25 - i * 0.46, "accent")
    s.win(((-4.5, -7.0), (-1.0, -7.0)), 0.5, 0.95, 0.9, 2.9, mat="roof")
    s.chimney(-2.0, 2.0, 7.5, 8.95, w=0.52, mat="trim")          # small stack in north photo

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Two-storey false-front store: body eave 6.9 m, hip ridge 8.6 m, false-front top 9.2 m with centre pediment, from photos.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "heldReason": "HELD stage3 mean 3.10; stage5 pending-rejudge; footprintProblem wrong-shape (body/deck/awning merged depth)"}))
