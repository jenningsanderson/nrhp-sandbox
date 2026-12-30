#!/usr/bin/env python3
"""Gilpatrick--Root House, 604 Dearborn Ave., Helena. Evidence (index): 1.5-story brick on rubble stone foundation, stuccoed Cotswold Cottage remodel; front-gable portion north, side-gabled south bay; single-story shed-roofed porch in ell shelters entrance; west kitchen bay hipped roofline; wide boxed eaves; ribbon of three double-hung windows first story north bay; diamond-light sidelights flank paneled entry; gabled dormer in roof slope. Photo: front gable right, side gable left, single upper gable window, multi-pane group below, porch in ell left.

REBUILD FROM SCRATCH (tranche B, Lewis & Clark): new bespoke sculpting
script; old pipeline/manual/<ref>.py was read as evidence (docstring)
only, no geometry copied. Evidence below is from the county index
(models/montana/lewis_and_clark/index.yaml) synthesis/photo record.
Stages: 1 massing, 2 openings/features, 3 refinement. Running this
script writes iteration-1/2/3.png (via pipeline/render_gltf_png.py)
and candidate.gltf in this directory. It does NOT touch
models-by-gers/ or index.yaml. No generic generator, no photo textures.
Plan coords x=east, y=north (m); glTF [x, height, -y]. Local frame:
u at 1 deg from east, v = u rotated +90 deg. Sculpt origin =
footprint ring vertex-mean = anchor (-112.0431053, 46.5930549) (county index.yaml anchor),
never the NRHP locator point.
"""
import json, math, struct, sys
from pathlib import Path

REF = "05000883"; NAME = "Gilpatrick--Root House"; GERS = "801b8780-26bf-4451-88e1-3887dd6d0ac0"
ANG = 1; EAVE = 3.55; TOTAL = 7.36
WALL = [0.8, 0.74, 0.62, 1]; ROOF = [0.24, 0.22, 0.21, 1]; ACCENT = [0.15, 0.19, 0.22, 1]; TEXTURE = "stucco"
ANCHOR = (-112.0431053, 46.5930549)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, run_uv_stages
import footprints
FOOTPRINTS=[
 {'gersId':'801b8780-26bf-4451-88e1-3887dd6d0ac0','version':2,
  'outline':[[-112.0430006,46.5931002],[-112.0432403,46.5930972],[-112.0432394,46.5930621],[-112.0432205,46.5930623],[-112.0432188,46.5930005],[-112.043014,46.593003],[-112.0430148,46.5930343],[-112.0429988,46.5930345],[-112.0430006,46.5931002]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
import render_gltf_png

def footprint_pts():
    return footprint_from_wkb("0103000000010000000900000056ad9685c0025cc0232015b5ea4b4740a197f672c4025cc0b2acea9bea4b47408439306fc4025cc0a0ff7975e94b47401381ea1fc4025cc0ca7e2777e94b4740a224c918c4025cc07e01bd70e74b47404ad1cabdc0025cc007b7b585e74b47409dcf25c1c0025cc000f4458ce84b47401bf1097ec0025cc02a73f38de84b474056ad9685c0025cc0232015b5ea4b4740", -112.0431053111111, 46.59305492222222)  # embedded footprint+anchor (county index)

PTS = footprint_pts()
T, _th = uv_transform(ANG); _U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
_loc = [(p[0] * _U[0] + p[1] * _U[1], p[0] * _V[0] + p[1] * _V[1]) for p in PTS]
U0, U1 = min(p[0] for p in _loc), max(p[0] for p in _loc)
V0, V1 = min(p[1] for p in _loc), max(p[1] for p in _loc)


def build(stage):
    s = UVSculptor(PTS, T, _th)
    s.walls(U0+1.45, U1, 0.2, V1, 0, EAVE)                 # north front-gable mass
    s.walls(-8.8, 6.92, V0, 0.2, 0, EAVE, sides="SEW")    # south side-gabled mass
    s.walls(U0, U0+1.45, -2.6, 2.6, 0, 2.95, sides="NSW") # west kitchen bay
    s.roof_gable(U0+1.45, U1, 0.2, V1, EAVE, TOTAL, axis="u", over=0.55)   # wide boxed eaves
    s.roof_gable(-8.8, 6.92, V0, 0.2, EAVE, 6.65, axis="v", over=0.55)
    s.roof_hip(U0, U0+1.45, -2.6, 2.6, 2.95, 4.35, inset=0.65, over=0.35)
    if stage >= 2:
        east_n = ((U1, 0.2), (U1, V1))
        for t in (0.28, 0.5, 0.72): s.win(east_n, t, 0.88, 0.85, 2.75)  # ribbon of three
        s.win(east_n, 0.5, 0.85, 4.35, 5.75)  # single upper gable window
        # shed porch in SE ell
        s.roof_shed_u(6.92, U1+0.2, V0+0.4, -2.35, 3.3, 2.72)
        s.walls(U1-0.12, U1, V0+0.4, -2.35, 0, 0.85, sides="E")  # half-wall
        for cv in (V0+0.65, -2.6): s.column(U1-0.18, cv, 0.85, 2.72, 0.09)
        entry = ((6.92, -2.35), (6.92, V0+0.4))
        s.win(entry, 0.5, 1.1, 0.3, 2.55, "door")
        s.win(entry, 0.18, 0.42, 0.7, 2.55); s.win(entry, 0.82, 0.42, 0.7, 2.55)  # diamond sidelights
        s.steps(((U1, V0+0.4), (U1, -2.35)), 0.5, w=1.7, top=0.3, n=2)
        south = ((6.92, V0), (-8.8, V0))
        for t in (0.25, 0.52, 0.78): s.win(south, t, 0.92, 0.85, 2.75)
        north = ((U1, V1), (U0+1.45, V1))
        for t in (0.3, 0.65): s.win(north, t, 0.92, 0.85, 2.75)
        s.dormer(-1.5, V1-0.15, "N", 4.35, w=1.15, h=1.45, depth=1.35)  # north dormer
        s.win(((U0, 2.6), (U0, -2.6)), 0.5, 0.95, 0.85, 2.55)
    if stage >= 3:
        s.band(U0+1.45, U1, 0.2, V1, EAVE-0.34, EAVE, mat="trim", off=0.12)  # boxed eaves
        s.band(-8.8, 6.92, V0, 0.2, EAVE-0.34, EAVE, mat="trim", off=0.12)
        s.band(U0, U1, V0, V1, 0, 0.45, mat="trim", off=0.05)
        s.chimney(-4.2, 2.55, 5.6, 7.9, 0.78)
        s.walls(1.8, 4.6, V0-1.25, V0, 0, 2.6, sides="SEW")  # breakfast nook
        s.roof_hip(1.8, 4.6, V0-1.25, V0, 2.6, 3.55, inset=0.8, over=0.25)
        s.win(((4.6, V0-1.25), (1.8, V0-1.25)), 0.5, 1.5, 0.8, 2.35)
        s.roof_shed_v(-7.6, -5.2, -0.2, 1.5, 2.95, 2.55)  # back porch approx
    if stage >= 4:  # JUDGE largest fix: front ribbon triple + diamond lights + porch half-wall legibility
        east_n = ((U1+0.08, 0.2), (U1+0.08, V1))
        for t in (0.28, 0.5, 0.72):
            s.win(east_n, t, 0.95, 0.8, 2.8)
            s.win(east_n, t, 0.42, 1.95, 2.55, "disc")  # diamond-light approx in upper sash
        s.win(east_n, 0.5, 0.9, 4.3, 5.8)
        s.walls(U1-0.14, U1+0.02, V0+0.4, -2.35, 0, 0.92, sides="E")  # solid porch half-wall
        s.dormer(-1.5, V0+0.2, "S", 4.15, w=1.2, h=1.5, depth=1.4)  # south dormer in steep slope
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, 'Eave 3.55 photo proportion/ridge 7.36; Overture ML 4.93m between, flagged. Chimney to ~7.9.', photo_credit='NRHP nomination Photos PDF (index evidence)')
def write_stage(stage, slug):
    return write_model(SPEC, build(stage).B.g, HERE, slug, stage=stage,
                       wall_color_from_stage=None, compact=False,
                       update_bytes=True)

def main():
    run_uv_stages(REF, NAME, HERE, ANCHOR, U0, U1, V0, V1, write_stage,
                  render_gltf_png, extra_stages=(), candidate_stage=4)

if __name__ == "__main__":
    main()
