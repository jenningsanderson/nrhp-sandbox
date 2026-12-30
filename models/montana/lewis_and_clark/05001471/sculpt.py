#!/usr/bin/env python3
"""Donovan--Mayer House, 46 S. Howie St., Helena. Evidence (index): 1200sqft wood-frame stuccoed house, gable-front-and-wing, open porch within the ell; front-gable bay across south side; side-gable paralleled by slightly wider side gable behind (west); shed additions rear (west); tall 2-over-2 double-hung windows; east front two windows evenly spaced in south front-gable bay, decorative picket shutters on outer sides; five wooden steps to south side of porch; shallow pediment on porch roof; milled + turned spindle columns; knee wall east side of porch; round wood frame + square four-light window in porch wall; south two windows rear two-thirds. Photo: 1-story stucco, intersecting gables, porch in ell.

REBUILD FROM SCRATCH (tranche B, Lewis & Clark): new bespoke sculpting
script; old pipeline/manual/<ref>.py was read as evidence (docstring)
only, no geometry copied. Evidence below is from the county index
(models/montana/lewis_and_clark/index.yaml) synthesis/photo record.
Stages: 1 massing, 2 openings/features, 3 refinement. Running this
script writes iteration-1/2/3.png (via pipeline/render_gltf_png.py)
and candidate.gltf in this directory. It does NOT touch
models-by-gers/ or index.yaml. No generic generator, no photo textures.
Plan coords x=east, y=north (m); glTF [x, height, -y]. Local frame:
u at -7.8 deg from east, v = u rotated +90 deg. Sculpt origin =
footprint ring vertex-mean = anchor (-112.0445913, 46.5872857) (county index.yaml anchor),
never the NRHP locator point.
"""
import json, math, struct, sys
from pathlib import Path

REF = "05001471"; NAME = "Donovan--Mayer House"; GERS = "67ac2a1f-fca9-4085-b434-2cb5f50ad0e1"
ANG = -7.8; EAVE = 3.05; TOTAL = 5.35
WALL = [0.82, 0.76, 0.64, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.16, 0.2, 0.22, 1]; TEXTURE = "stucco"
ANCHOR = (-112.0445913, 46.5872857)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, run_uv_stages
import footprints
FOOTPRINTS=[
 {'gersId':'67ac2a1f-fca9-4085-b434-2cb5f50ad0e1','version':2,
  'outline':[[-112.0445703,46.5873156],[-112.0446982,46.5873276],[-112.044717,46.5872337],[-112.0445128,46.5872144],[-112.0444972,46.5872928],[-112.0445734,46.5873],[-112.0445703,46.5873156]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
import render_gltf_png

def footprint_pts():
    return footprint_from_wkb("01030000000100000007000000de37633dda025cc01e3757282d4b47402accd655dc025cc0e304018d2d4b4740d124b1a4dc025cc0f64d50792a4b47403810374cd9025cc0c1de69d7294b4740deb0c80ad9025cc0909614692c4b474061d1634ada025cc06c787aa52c4b4740de37633dda025cc01e3757282d4b4740", -112.04459131428573, 46.58728567142857)  # embedded footprint+anchor (county index)

PTS = footprint_pts()
T, _th = uv_transform(ANG); _U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
_loc = [(p[0] * _U[0] + p[1] * _U[1], p[0] * _V[0] + p[1] * _V[1]) for p in PTS]
U0, U1 = min(p[0] for p in _loc), max(p[0] for p in _loc)
V0, V1 = min(p[1] for p in _loc), max(p[1] for p in _loc)


def build(stage):
    s = UVSculptor(PTS, T, _th)
    s.walls(U0, U1, V0, -0.8, 0, EAVE)                    # south front-gable mass
    s.walls(U0, 1.14, -0.8, V1, 0, EAVE, sides="NW")     # north side-gable wing
    s.walls(1.14, U1, -0.8, 1.75, 0, 2.9, sides="NE")    # lower wing to porch ell
    s.roof_gable(U0, U1, V0, -0.8, EAVE, TOTAL, axis="u", over=0.4)
    s.roof_gable(U0, 1.14, -0.8, V1, EAVE, 4.95, axis="u", over=0.35)
    s.roof_gable(U0-0.1, -4.6, -0.8, V1+0.25, EAVE+0.12, 5.15, axis="u", over=0.3)  # wider parallel rear gable
    s.roof_shed_v(1.14, U1, -0.8, 1.75, 3.55, 2.9)
    if stage >= 2:
        east = ((U1, V0), (U1, -0.8))
        for t in (0.3, 0.7): s.win(east, t, 0.92, 0.75, 2.65)
        s.win(east, 0.5, 0.8, 3.55, 4.45)  # gable light
        # open porch in the ell (footprint notch)
        s.roof_shed_v(1.14, U1+0.25, 1.75, V1+0.2, 3.25, 2.72)
        s.column(U1-0.15, V1-0.15, 0.75, 2.72, 0.09)   # turned spindle NE
        s.column(1.45, V1-0.15, 0.75, 2.85, 0.11)      # milled column at steps
        s.walls(U1-0.12, U1, 1.75, V1, 0, 0.78, sides="E")  # knee wall
        s.box(1.14, U1, 1.75, V1, 0, 0.32, mat="trim")
        s.steps(((1.14, V1), (U1, V1)), 0.18, w=1.7, top=0.62, n=5)
        porch_wall = ((1.14, 1.75), (U1, 1.75))
        s.win(porch_wall, 0.34, 1.05, 0.35, 2.45, "door")
        s.win(porch_wall, 0.68, 0.85, 0.9, 2.35)
        s.win(((1.14, V1), (1.14, 1.75)), 0.5, 0.78, 1.35, 2.15, "disc")  # round 4-light
        south = ((U1, V0), (U0, V0))
        for t in (0.55, 0.8): s.win(south, t, 0.9, 0.75, 2.65)
        north = ((1.14, V1), (U0, V1))
        for t in (0.35, 0.7): s.win(north, t, 0.9, 0.75, 2.65)
        s.walls(U0-0.9, U0, -5.6, 2.6, 0, 2.45, sides="NSW")  # rear shed additions
        s.roof_shed_u(U0-0.9, U0, -5.6, 2.6, 2.45, 3.05)
    if stage >= 3:
        east = ((U1, V0), (U1, -0.8))
        for t, dv in [(0.3, -0.72), (0.7, 0.72)]:  # picket shutters, outer sides only
            v = V0 + ( -0.8 - V0) * t + dv
            s.box(U1, U1+0.09, v-0.26, v+0.26, 0.75, 2.65, mat="trim")
        s.pyramid(4.1, V1+0.28, 1.15, 0.42, 2.72, 3.42)  # shallow porch pediment
        s.chimney(0.4, -0.8, 4.4, 5.95, 0.62)
        s.band(U0, U1, V0, V1, 0, 0.42, mat="trim", off=0.05)
        s.win(((U0-0.9, 2.6), (U0-0.9, -5.6)), 0.3, 0.8, 0.9, 2.1)
        s.win(((U0-0.9, 2.6), (U0-0.9, -5.6)), 0.72, 0.95, 0.25, 2.25, "door")
    if stage >= 4:  # JUDGE largest fix: tall 2/2 fenestration density on south/north + porch knee wall
        south = ((U1, V0-0.06), (U0, V0-0.06))
        for t in (0.18, 0.38): s.win(south, t, 0.9, 0.75, 2.65)
        north = ((1.14, V1+0.06), (U0, V1+0.06))
        s.win(north, 0.52, 0.9, 0.75, 2.65)
        s.walls(1.14, U1, V1-0.12, V1, 0, 0.78, sides="N")  # porch knee wall, north edge
        east = ((U1+0.06, V0), (U1+0.06, -0.8))
        for t in (0.3, 0.7): s.win(east, t, 0.92, 0.75, 2.65)  # front pair proud of shutters
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, 'Eave 3.05/ridge 5.35 one-story form (index materials); Overture ML 5.02m between eave/ridge, flagged.', photo_credit='NRHP nomination Photos PDF (index evidence)')
def write_stage(stage, slug):
    return write_model(SPEC, build(stage).B.g, HERE, slug, stage=stage,
                       wall_color_from_stage=None, compact=False,
                       update_bytes=True)

def main():
    run_uv_stages(REF, NAME, HERE, ANCHOR, U0, U1, V0, V1, write_stage,
                  render_gltf_png, extra_stages=(), candidate_stage=4)

if __name__ == "__main__":
    main()
