#!/usr/bin/env python3
"""Haight-Bridgwater House, 502 Peosta, Helena. TEXT-ONLY: Photos PDF not-yet-digitized placeholder (index). Evidence: 24ft wide x 42ft deep (7.32x12.80m), wood clapboard, asphalt hipped roof topped with gabled peak, gable-roofed kitchen extension north, enclosed entry 8.5x6ft off-center west on south facade, narrow hipped enclosed back porch in ell north end east elevation with shingled half-walls + ribbons of 1/1 fixed windows, boxed eaves, single metal stovepipe high on kitchen west slope. FOOTPRINT FLAG: polygon L/triangle merges house+garage/yard; evidence form along footprint axes, garage omitted.

REBUILD FROM SCRATCH (tranche B, Lewis & Clark): new bespoke sculpting
script; old pipeline/manual/<ref>.py was read as evidence (docstring)
only, no geometry copied. Evidence below is from the county index
(models/montana/lewis_and_clark/index.yaml) synthesis/photo record.
Stages: 1 massing, 2 openings/features, 3 refinement. Running this
script writes iteration-1/2/3.png (via pipeline/render_gltf_png.py)
and candidate.gltf in this directory. It does NOT touch
models-by-gers/ or index.yaml. No generic generator, no photo textures.
Plan coords x=east, y=north (m); glTF [x, height, -y]. Local frame:
u at 65.5 deg from east, v = u rotated +90 deg. Sculpt origin =
footprint ring vertex-mean = anchor (-112.0415897, 46.6024976) (county index.yaml anchor),
never the NRHP locator point.
"""
import json, math, struct, sys
from pathlib import Path

REF = "14000080"; NAME = "Haight-Bridgwater House"; GERS = "8f990fb3-1e94-41f3-8054-5dd0283e3ccc"
ANG = 65.5; EAVE = 3.15; TOTAL = 5.55
WALL = [0.8, 0.78, 0.7, 1]; ROOF = [0.32, 0.3, 0.29, 1]; ACCENT = [0.17, 0.21, 0.23, 1]; TEXTURE = "clapboard"
ANCHOR = (-112.0415897, 46.6024976)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, run_uv_stages
import footprints
FOOTPRINTS=[
 {'gersId':'8f990fb3-1e94-41f3-8054-5dd0283e3ccc','version':2,
  'outline':[[-112.0415055,46.6025535],[-112.0416013,46.6025833],[-112.0416862,46.6024542],[-112.0416325,46.6024375],[-112.0416195,46.6024572],[-112.0415775,46.6024441],[-112.0415055,46.6025535]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
import render_gltf_png

def footprint_pts():
    return footprint_from_wkb("01030000000100000007000000aa46af06a8025cc0904b1c79204d474026be7f98a9025cc0d14e1773214d4740736c98fcaa025cc03e2b1f381d4d4740d97c5c1baa025cc0273108ac1c4d47400ed8d5e4a9025cc0b09e49511d4d4740f7afac34a9025cc0869565e31c4d4740aa46af06a8025cc0904b1c79204d4740", -112.0415897142857, 46.60249761428572)  # embedded footprint+anchor (county index)

PTS = footprint_pts()
T, _th = uv_transform(ANG); _U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
_loc = [(p[0] * _U[0] + p[1] * _U[1], p[0] * _V[0] + p[1] * _V[1]) for p in PTS]
U0, U1 = min(p[0] for p in _loc), max(p[0] for p in _loc)
V0, V1 = min(p[1] for p in _loc), max(p[1] for p in _loc)


def build(stage):
    s = UVSculptor(PTS, T, _th); u0 = U0; u1 = u0 + 12.8; v0 = V0; v1 = v0 + 7.32  # u NNE depth, v WNW width
    s.walls(u0, u1, v0, v1, 0, EAVE)
    s.roof_hip(u0, u1, v0, v1, EAVE, 4.9, inset=2.3, over=0.42)
    s.roof_gable(u0+2.6, u1-1.6, v0+2.15, v1-2.15, 4.25, TOTAL, axis="u", over=0.15)  # gabled peak
    s.walls(u1, U1, v0+1.8, v1, 0, EAVE-0.15, sides="NES")  # kitchen extension north
    s.roof_gable(u1-0.4, U1, v0+1.8, v1, EAVE-0.15, 5.0, axis="u", over=0.35)
    if stage >= 2:
        # enclosed entry off-center west on south facade (u=u0 face)
        s.walls(u0-1.83, u0, v1-2.6, v1, 0, 2.65, sides="SW")
        s.roof_shed_u(u0-1.83, u0, v1-2.6, v1, 2.65, 3.1)
        s.win(((u0-1.83, v1), (u0-1.83, v1-2.6)), 0.5, 1.05, 0.25, 2.35, "door")
        s.win(((u0-1.83, v1), (u0-1.83, v1-2.6)), 0.14, 0.62, 0.95, 2.2)
        s.win(((u0-1.83, v1), (u0-1.83, v1-2.6)), 0.86, 0.62, 0.95, 2.2)
        south = ((u0, v1), (u0, v0))
        s.win(south, 0.82, 0.92, 0.85, 2.55)  # SE tall 1/1
        east = ((u0, v0), (u1, v0)); west = ((u1, v1), (u0, v1))
        for t in (0.3, 0.62): s.win(east, t, 0.92, 0.85, 2.55)
        for t in (0.32, 0.66): s.win(west, t, 0.92, 0.85, 2.55)
        s.win(west, 0.88, 0.62, 1.45, 2.35)  # small bath window
        # enclosed back porch in ell, north end of east elevation
        s.walls(u1-2.6, u1+0.6, v0-1.45, v0, 0, 1.05, sides="NSE")  # shingled half-walls
        s.walls(u1-2.6, u1+0.6, v0-1.45, v0, 1.05, 2.55, sides="NSE")
        s.roof_hip(u1-2.6, u1+0.6, v0-1.45, v0, 2.55, 3.35, inset=0.75, over=0.3)
        porch_e = ((u1-2.6, v0-1.45), (u1+0.6, v0-1.45))
        for t in (0.22, 0.5, 0.78): s.win(porch_e, t, 0.82, 1.2, 2.4)  # ribbon 1/1 fixed
        s.win(((u1-2.6, v0), (u1-2.6, v0-1.45)), 0.5, 0.95, 0.25, 2.3, "door")
        s.steps(((u1-2.6, v0), (u1-2.6, v0-1.45)), 0.5, w=1.5, top=0.42, n=2)
        north = ((U1, v1), (U1, v0+1.8))
        s.win(north, 0.68, 0.92, 0.85, 2.5)   # kitchen window off-center west
        s.win(north, 0.5, 0.62, 3.55, 4.25)   # louvered vent near peak
    if stage >= 3:
        s.band(u0, u1, v0, v1, EAVE-0.3, EAVE, mat="trim", off=0.1)  # boxed eaves
        s.band(u0, u1, v0, v1, 0, 0.42, mat="trim", off=0.05)
        east = ((u0, v0), (u1, v0)); west = ((u1, v1), (u0, v1))
        for seg, sgn in [(east, -1), (west, 1)]:  # shingle awnings at 45deg over windows
            for t in (0.3, 0.62) if sgn < 0 else (0.32, 0.66):
                u = seg[0][0] + (seg[1][0]-seg[0][0])*t; v = seg[0][1]
                s.roof_shed_v(u-0.62, u+0.62, min(v, v+sgn*0.62), max(v, v+sgn*0.62),
                              2.62 if sgn > 0 else 3.18, 3.18 if sgn > 0 else 2.62, over=0.03)
        s.cyl(u1+1.15, v1-0.85, 0.1, 4.15, 5.6, mat="accent", seg=8)  # stovepipe, kitchen west slope
        s.rail(((u0-1.83, v1-2.6), (u0-1.83, v1)), 0.0, 0.02, n=1)
    if stage >= 4:  # JUDGE largest fix: enclosed entry + back-porch ribbon windows (text-only)
        s.win(((u0-1.83, v1), (u0-1.83, v1-2.6)), 0.5, 1.1, 0.25, 2.4, "door")
        for seg in [((u0-1.83, v1-2.6), (u0, v1-2.6)), ((u0, v1), (u0-1.83, v1))]:
            s.win(seg, 0.5, 0.85, 0.95, 2.25)  # entry side pair
        porch_e = ((u1-2.6, v0-1.53), (u1+0.6, v0-1.53))
        for t in (0.22, 0.5, 0.78): s.win(porch_e, t, 0.88, 1.15, 2.45)  # ribbon, proud
        s.win(((u1+0.6, v0-1.45), (u1+0.6, v0)), 0.5, 0.8, 1.2, 2.4)
        south = ((u0-0.06, v1), (u0-0.06, v0))
        s.win(south, 0.82, 0.95, 0.85, 2.6)  # SE tall 1/1 proud
        s.band(u0, u1, v0, v1, 1.02, 1.14, mat="trim", off=0.06)  # porch half-wall cap line
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, 'Eave 3.15/gabled peak 5.55 one-story form; Overture ML 4.41m not used as eave, flagged.', photo_credit='NRHP nomination Photos PDF (index evidence)')
def write_stage(stage, slug):
    return write_model(SPEC, build(stage).B.g, HERE, slug, stage=stage,
                       wall_color_from_stage=None, compact=False,
                       update_bytes=True)

def main():
    run_uv_stages(REF, NAME, HERE, ANCHOR, U0, U1, V0, V1, write_stage,
                  render_gltf_png, extra_stages=(), candidate_stage=4)

if __name__ == "__main__":
    main()
