#!/usr/bin/env python3
"""Stearns Hall, Wolf Creek. Evidence (index): 1.5-story balloon-framed barn form, east-west, main facade east, rectangular gambrel roof, box cornice, cut wood shingles, narrow lap siding; central east entrance panel door + two symmetric windows above; south originally three high fixed 3-pane, two visible; north one-story shed addition full length; two chimneys above roofline. Photo distant/unusable for facade detail; gambrel silhouette only. Footprint rotated rect incl. north addition; main/addition split interpreted.

REBUILD FROM SCRATCH (tranche B, Lewis & Clark): new bespoke sculpting
script; old pipeline/manual/<ref>.py was read as evidence (docstring)
only, no geometry copied. Evidence below is from the county index
(models/montana/lewis_and_clark/index.yaml) synthesis/photo record.
Stages: 1 massing, 2 openings/features, 3 refinement. Running this
script writes iteration-1/2/3.png (via pipeline/render_gltf_png.py)
and candidate.gltf in this directory. It does NOT touch
models-by-gers/ or index.yaml. No generic generator, no photo textures.
Plan coords x=east, y=north (m); glTF [x, height, -y]. Local frame:
u at 24.5 deg from east, v = u rotated +90 deg. Sculpt origin =
footprint ring vertex-mean = anchor (-112.2765658, 47.2076923) (county index.yaml anchor),
never the NRHP locator point.
"""
import json, math, struct, sys
from pathlib import Path

REF = "95000382"; NAME = "Stearns Hall"; GERS = "69134957-3429-43f3-a42c-2f32e69a35c0"
ANG = 24.5; EAVE = 3.4; TOTAL = 7.19
WALL = [0.55, 0.48, 0.38, 1]; ROOF = [0.35, 0.3, 0.25, 1]; ACCENT = [0.13, 0.13, 0.14, 1]; TEXTURE = "clapboard"
ANCHOR = (-112.2765658, 47.2076923)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, run_uv_stages
import footprints
FOOTPRINTS=[
 {'gersId':'69134957-3429-43f3-a42c-2f32e69a35c0','version':4,
  'outline':[[-112.2766875,47.2077104],[-112.2766091,47.2075946],[-112.2763832,47.2076651],[-112.2764616,47.2077809],[-112.2766875,47.2077104]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
import render_gltf_png

def footprint_pts():
    return footprint_from_wkb("0103000000010000000500000091ed7c3fb5115cc001851f41969a4740aa91a7f6b3115cc0c1e9b875929a47407c4a2943b0115cc0a2821ec5949a474064a6fe8bb1115cc0e21d8590989a474091ed7c3fb5115cc001851f41969a4740", -112.27656578000001, 47.20769228)  # embedded footprint+anchor (county index)

PTS = footprint_pts()
T, _th = uv_transform(ANG); _U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
_loc = [(p[0] * _U[0] + p[1] * _U[1], p[0] * _V[0] + p[1] * _V[1]) for p in PTS]
U0, U1 = min(p[0] for p in _loc), max(p[0] for p in _loc)
V0, V1 = min(p[1] for p in _loc), max(p[1] for p in _loc)


def build(stage):
    s = UVSculptor(PTS, T, _th); vm = -3.7; v_split = 1.05  # main v V0..v_split, addition to V1
    s.walls(U0, U1, V0, v_split, 0, EAVE)
    s.walls(U0, U1, v_split, V1, 0, 2.55, sides="NEW")
    s.band(U0, U1, V0, V1, 0, 0.5, mat="trim", off=0.05)
    # gambrel: steep lower slopes to break, shallow upper slopes to ridge
    for sgn, ve in [(-1, V0-0.35), (1, v_split+0.35)]:
        vb = vm + sgn * 1.65
        s.B.roof_quad("roof", (T(U0-0.35, ve), EAVE), (T(U1+0.35, ve), EAVE),
                      (T(U1+0.35, vb), 5.65), (T(U0-0.35, vb), 5.65))
        s.B.roof_quad("roof", (T(U0-0.35, vb), 5.65), (T(U1+0.35, vb), 5.65),
                      (T(U1+0.35, vm), TOTAL), (T(U0-0.35, vm), TOTAL))
    for u in (U0, U1):  # gambrel gable ends
        pts = [(V0, EAVE), (vm-1.65, 5.65), (vm, TOTAL), (vm+1.65, 5.65), (v_split, EAVE)]
        for i in range(len(pts)-1):
            s.B.g.triangle("wall", ml.P(T(u, pts[i][0]), pts[i][1]),
                           ml.P(T(u, pts[i+1][0]), pts[i+1][1]), ml.P(T(u, vm), EAVE))
    s.roof_shed_v(U0, U1, v_split, V1, 3.35, 2.55)  # north shed addition roof
    if stage >= 2:
        east = ((U1, V0), (U1, v_split))
        s.win(east, 0.5, 1.15, 0.12, 2.5, "door")
        for t in (0.36, 0.64): s.win(east, t, 0.85, 4.15, 5.55)  # symmetric upper, boarded
        s.box(U1, U1+1.15, vm-0.95, vm+0.95, 0, 0.18, mat="trim")  # cement pad (porch replaced)
        south = ((U1, V0), (U0, V0))
        for t in (0.28, 0.72): s.win(south, t, 1.25, 2.05, 3.0)  # high fixed 3-pane, 2 visible
        north = ((U1, V1), (U0, V1))
        for t in (0.25, 0.5, 0.75): s.win(north, t, 0.95, 0.85, 2.35)  # tall boarded
        west = ((U0, V1), (U0, V0))
        s.win(west, 0.78, 1.05, 0.12, 2.4, "door")  # SW secondary door
        s.win(west, 0.42, 0.85, 4.0, 5.3)
        s.win(west, 0.6, 0.85, 0.9, 2.3)
        s.win(((U0, V1), (U0, v_split)), 0.5, 1.0, 0.12, 2.35, "door")  # NW entrance
    if stage >= 3:
        s.band(U0, U1, V0, v_split, EAVE-0.28, EAVE, mat="trim", off=0.09)  # box cornice
        s.chimney(U0+3.2, vm+0.4, 6.2, 8.05, 0.72)
        s.chimney(U1-2.6, V1-0.45, 2.4, 7.55, 0.72)  # north addition wall chimney
        s.cyl(2.2, vm-0.5, 0.1, 6.7, 7.85, mat="accent", seg=8)
        south = ((U1, V0), (U0, V0))
        s.win(south, 0.5, 1.25, 2.05, 3.0)  # third south placement, boarded over
        s.box(U0-1.0, U0, V0+0.7, V0+2.1, 0, 0.22, mat="trim")  # west stoop
    if stage >= 4:  # JUDGE largest fix: make gambrel break legible + east facade boarded pair proud
        for vb in (vm-1.65, vm+1.65):  # flashing strips along gambrel breaks
            s.box(U0-0.4, U1+0.4, vb-0.14, vb+0.14, 5.58, 5.78, mat="accent")
        s.box(U0-0.4, U1+0.4, vm-0.16, vm+0.16, TOTAL-0.08, TOTAL+0.1, mat="accent")  # ridge cap
        east = ((U1+0.08, V0), (U1+0.08, v_split))
        for t in (0.36, 0.64): s.win(east, t, 0.95, 4.05, 5.65)  # symmetric upper boarded, enlarged
        s.win(east, 0.5, 1.2, 0.12, 2.55, "door")
        south = ((U1, V0-0.06), (U0, V0-0.06))
        for t in (0.28, 0.5, 0.72): s.win(south, t, 1.3, 2.0, 3.05)  # 3 high south placements
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, 'Eave 3.4/gambrel ridge 7.19 (index); chimney tops exceed ridge, noted.', photo_credit='NRHP nomination Photos PDF (index evidence)')
def write_stage(stage, slug):
    return write_model(SPEC, build(stage).B.g, HERE, slug, stage=stage,
                       wall_color_from_stage=None, compact=False,
                       update_bytes=True)

def main():
    run_uv_stages(REF, NAME, HERE, ANCHOR, U0, U1, V0, V1, write_stage,
                  render_gltf_png, extra_stages=(), candidate_stage=4)

if __name__ == "__main__":
    main()
