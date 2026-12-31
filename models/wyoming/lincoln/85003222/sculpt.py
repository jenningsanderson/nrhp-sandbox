#!/usr/bin/env python3
"""Rock Church, Second W and First S Sts., Auburn (85003222).
Evidence read/seen: nomination Section 7 + photos (see README). 1889 rough-cut irregular-coursed stone church, simple rectangle 30x15 ft (9.1x4.6 m), 3 bays each side with concrete sills/lintels, front central door with radiating-stone arch above inscribed Auburn Ward, fairly steep gable roof with paneled overhang and gable molding, corbelled brick end chimney, earth-tone beige-rose-brown stone, originally double wooden doors with glass above. Photos: steep shingle gable, tall narrow boarded side windows, small arched niche above front door, rear door offset, chimney at rear gable peak.
Match: Top candidate accepted with strong footprintProblem: NRHP point 1.3 m from footprint, but outline 16.5x8.8 m / 147 m2 is 3.5x documented 9.1x4.6 m / 42 m2 - likely merged with adjacent structure or OSM overdraw (adjoining 70 m2 and 200 m2 outlines nearby; Mapillary search 400 m returned 0 images, checked 2026-12-30). Modelled at documented size centred on footprint anchor, identity confidence moderate, anchor unverified; coordinator to flag footprintProblem in index.
Local frame u at 0 deg from east. Sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'e3ec77a7-bfe3-43d3-86a9-523e5c8245b0', 'version': 1, 'outline': [[-111.0015669, 42.791637], [-111.0017691, 42.7916357], [-111.0017682, 42.7915562], [-111.001566, 42.7915575], [-111.0015669, 42.791637]]},
]
import math, sys
from pathlib import Path
REF = "85003222"; NAME = "Rock Church"
GERS = "e3ec77a7-bfe3-43d3-86a9-523e5c8245b0"
ANG = 0; EAVE = 3.4; TOTAL = 7.3
WALL = [0.66, 0.55, 0.44, 1]; ROOF = [0.34, 0.28, 0.22, 1]; ACCENT = [0.8, 0.74, 0.64, 1]; TEXTURE = "stone"  # beige-rose-brown stone / shingle / pale boarded
ANCHOR = (-111.00166755000001, 42.791596600000005)
WKB = "0103000000010000000500000064100eac19c05bc0dba6785c546545402da924fc1cc05bc04cec9051546545400f4b5ef81cc05bc018f9abb65165454046b247a819c05bc0a7b393c15165454064100eac19c05bc0dba6785c54654540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder, [True, 2.4])
PTS = footprint_from_wkb(WKB, *ANCHOR)
_T0, _th = uv_transform(ANG)
def T(u, v): return _T0(u, v)

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    s.B.c = s.T(0, 0)
    def strip(seg, t, w, h0, h1, mat="trim", off=0.16):
        s.B.poly(s.T(*seg[0]), s.T(*seg[1]), t, w, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], mat, off)
    # documented 30x15 ft rectangle (footprint outline is 3.5x this area and
    # likely merged/overdrawn -- see README footprintProblem; model is NOT
    # scaled up to the outline, NRHP dimensions are canonical)
    s.walls(-4.55, 4.55, -2.3, 2.3, 0, EAVE)
    # rough-cut irregular-coursed stone: proud coursing lines + staggered
    # vertical joints on the long walls (no corner strips, no cream plinth)
    for i in range(8):
        h = 0.42 + i * 0.42
        s.band(-4.55, 4.55, -2.3, 2.3, h, h + 0.055, mat="roof", off=0.035)
        for u in (-3.4 + (i % 2) * 1.1, -1.2 + (i % 2) * 1.1, 1.0 + (i % 2) * 1.1, 3.2 - (i % 2) * 0.6):
            for v in (-2.3, 2.3):
                s.box(u - 0.035, u + 0.035, v - 0.05, v + 0.05, h - 0.42, h, "roof")
    s.roof_gable(-4.55, 4.55, -2.3, 2.3, EAVE, 6.6, axis="u", over=0.45)
    # panelled eave overhang + gable moulding (barge trim following slopes)
    for v in (-2.72, 2.72):
        s.box(-5.0, 5.0, v - 0.06, v + 0.06, EAVE - 0.22, EAVE + 0.02, "trim")
    F = ((-4.55, 2.3), (-4.55, -2.3))                          # front gable
    s.win(F, 0.5, 1.25, 0, 2.45, "door")                       # pale double door (accent=pale boarded)
    strip(F, 0.5, 1.7, 2.55, 2.95, mat="wall")                 # inscribed 'Auburn Ward' panel
    strip(F, 0.5, 1.3, 2.68, 2.82, mat="roof")                 # inscription line
    s.win(F, 0.5, 0.72, 3.35, 4.5, "arch", mat="roof")         # dark arched niche above door
    for k in range(7):                                         # radiating stones round niche arch
        a = math.radians(15 + k * 25)
        cu, ch = 0.62 * math.cos(a), 4.14 + 0.62 * math.sin(a)
        s.B.poly(s.T(*F[0]), s.T(*F[1]), 0.5 + cu / 4.6, 0.16,
                 [(-.5, ch - 0.16), (.5, ch - 0.16), (.5, ch + 0.16), (-.5, ch + 0.16)], "trim", 0.2)
    for v in (-2.3, 2.3):                                      # 3 bays each side
        seg = ((-4.55, v), (4.55, v)) if v < 0 else ((4.55, v), (-4.55, v))
        for u in (-2.9, 0, 2.9):
            t = (u - seg[0][0]) / (seg[1][0] - seg[0][0])
            s.win(seg, t, 0.68, 0.95, 2.95, mat="trim")        # tall narrow pale boarded window
            strip(seg, t, 1.0, 2.98, 3.16)                     # concrete lintel
            strip(seg, t, 1.0, 0.78, 0.92)                     # concrete sill
            strip(seg, t, 0.68, 1.9, 1.98, mat="roof")         # boarding joint
    s.win(((4.55, -2.3), (4.55, 2.3)), 0.68, 0.95, 0, 2.3, "door")  # rear door offset
    # slim corbelled brick chimney at rear gable peak
    s.box(4.12, 4.58, -0.23, 0.23, 5.6, 6.95, "wall")
    s.box(4.05, 4.65, -0.3, 0.3, 6.95, 7.12, "wall")           # corbel course
    s.box(4.1, 4.6, -0.25, 0.25, 7.12, TOTAL, "roof")         # cap
    s.steps(((-4.55, 2.3), (-4.55, -2.3)), 0.5, w=1.9, top=0.28, n=2)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, "Beige-rose-brown rough stone, dark wood shingles, boarded pale openings (accent dark). Eave 3.4 m, ridge 6.6 m, chimney 7.3 m (photo proportion).")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "pending-rejudge", "heldReason": "pending-rejudge after stage-5 fix; Top candidate accepted with strong footprintProblem: NRHP point 1.3 m from footprint, but outline 16.5x8.8 m / 147 m2 is 3.5x documented 9.1x4.6 m / 42 m2 - likely merged with adja"}))
