#!/usr/bin/env python3
"""Porter Flats Apartments, 335 N. Ewing St., Helena. Evidence (index): three-story common red brick veneer, coursed stone foundation, full daylight basement; hipped roof with gables projecting over two matched octagonal bays; central entry recessed between bays, wooden balconies 2nd/3rd levels; paired bay-front windows, segmental arches with drip moldings, heavy sills; wide eaves with brackets; three windows per floor each side, 1-over-1; rear tin-sided addition, back porch shed roof on chamfered columns; ribbed metal roof, original chimneys gone, vent pipes remain. Photo: straight-on front, octagonal bays + stacked balconies. HEIGHT OVERRIDE: Overture ML 5.32m conflicts 3 stories+basement; eave 10.3/ridge 12.3.

REBUILD FROM SCRATCH (tranche B, Lewis & Clark): new bespoke sculpting
script; old pipeline/manual/<ref>.py was read as evidence (docstring)
only, no geometry copied. Evidence below is from the county index
(models/montana/lewis_and_clark/index.yaml) synthesis/photo record.
Stages: 1 massing, 2 openings/features, 3 refinement. Running this
script writes iteration-1/2/3.png (via pipeline/render_gltf_png.py)
and candidate.gltf in this directory. It does NOT touch
models-by-gers/ or index.yaml. No generic generator, no photo textures.
Plan coords x=east, y=north (m); glTF [x, height, -y]. Local frame:
u at -27.7 deg from east, v = u rotated +90 deg. Sculpt origin =
footprint ring vertex-mean = anchor (-112.0344806, 46.5875554) (county index.yaml anchor),
never the NRHP locator point.
"""
import json, math, struct, sys
from pathlib import Path

REF = "92001761"; NAME = "Porter Flats Apartments"; GERS = "4a76ff1a-51a6-43da-aa6a-9f4aabcab71f"
ANG = -27.7; EAVE = 10.3; TOTAL = 12.3
WALL = [0.55, 0.25, 0.18, 1]; ROOF = [0.35, 0.36, 0.38, 1]; ACCENT = [0.12, 0.14, 0.18, 1]; TEXTURE = "brick"
ANCHOR = (-112.0344806, 46.5875554)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, run_uv_stages
import footprints
FOOTPRINTS=[
 {'gersId':'4a76ff1a-51a6-43da-aa6a-9f4aabcab71f','version':2,
  'outline':[[-112.0343922,46.5875797],[-112.0345624,46.5876416],[-112.0346418,46.5875368],[-112.0344962,46.5874823],[-112.034453,46.5875379],[-112.0344261,46.58753],[-112.0343922,46.5875797]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
import render_gltf_png

def footprint_pts():
    return footprint_from_wkb("01030000000100000007000000338f577b33025cc091a5c5cf354b4740f66a364536025cc072e206d7374b4740c6843d9237025cc02799e667344b474086b58c2f35025cc04bbdb89e324b4740f10f5b7a34025cc08cd42071344b47403f68870934025cc09eb5db2e344b4740338f577b33025cc091a5c5cf354b4740", -112.03448055714286, 46.58755542857143)  # embedded footprint+anchor (county index)

PTS = footprint_pts()
T, _th = uv_transform(ANG); _U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
_loc = [(p[0] * _U[0] + p[1] * _U[1], p[0] * _V[0] + p[1] * _V[1]) for p in PTS]
U0, U1 = min(p[0] for p in _loc), max(p[0] for p in _loc)
V0, V1 = min(p[1] for p in _loc), max(p[1] for p in _loc)


def build(stage):
    s = UVSculptor(PTS, T, _th); vf = V1; u_mid = 2.75
    # stage 1 massing: main block, wing in footprint notch, octagonal bays
    s.walls(U0, u_mid, V0, vf, 0, EAVE)
    s.walls(u_mid, U1, -0.65, vf, 0, EAVE - 0.6, sides="NES")
    s.band(U0, u_mid, V0, vf, 0, 1.55, mat="trim", off=0.05)  # stone basement
    bays = [-7.6, 0.2]
    for cu in bays:
        pts = [(cu-1.55, vf-0.2), (cu-1.55, vf+0.75), (cu-0.8, vf+1.45),
               (cu+0.8, vf+1.45), (cu+1.55, vf+0.75), (cu+1.55, vf-0.2)]
        s.prism(pts, 0, EAVE)
        s.roof_gable(cu-1.7, cu+1.7, vf-0.4, vf+1.6, EAVE, TOTAL-0.25, axis="v", over=0.15)
    s.roof_hip(U0, u_mid, V0, vf, EAVE, TOTAL, inset=3.4)
    s.roof_hip(u_mid, U1, -0.65, vf, EAVE-0.6, TOTAL-1.1, inset=1.1)
    if stage >= 2:
        front = ((U0, vf), (u_mid, vf))
        for cu in bays:  # paired arched windows, 3 floors, on bay fronts
            seg = ((cu-0.8, vf+1.45), (cu+0.8, vf+1.45))
            for h0, h1 in [(2.1,4.5),(5.3,7.7),(8.35,10.0)]:
                s.win(seg, 0.28, 0.72, h0, h1, "arch"); s.win(seg, 0.72, 0.72, h0, h1, "arch")
            for h0, h1 in [(2.1,4.5),(5.3,7.7)]:  # basement + angled-face lights
                s.win(((cu-1.55, vf+0.75),(cu-0.8, vf+1.45)), 0.5, 0.6, h0, h1, "arch")
        s.win(front, 0.5, 1.5, 1.55, 4.3, "door")  # recessed central entry
        s.steps(front, 0.5, w=2.4, top=1.55, n=6)
        for lvl in (5.05, 8.15):  # stacked wooden balconies between bays
            s.box(-5.6, -1.8, vf, vf+1.35, lvl-0.16, lvl, mat="roof")
            for cu in (-5.45, -1.95): s.column(cu, vf+1.2, lvl, lvl+2.9, 0.09)
            s.win(front, 0.5, 1.2, lvl+0.15, lvl+2.6, "door")
        for seg in [((U0, V0),(U0, vf)), ((u_mid, V0),(u_mid, -0.65))]:  # 3/floor sides
            for h0, h1 in [(2.1,4.5),(5.3,7.7),(8.35,10.0)]:
                for t in (0.22, 0.5, 0.78): s.win(seg, t, 0.85, h0, h1, "arch")
        rear = ((u_mid, V0), (U0, V0))
        for t in (0.3, 0.55, 0.8): s.win(rear, t, 0.9, 5.3, 7.7)
        s.win(rear, 0.42, 1.0, 8.35, 10.0, "door")  # fire-escape door, stairs removed
        s.roof_shed_v(-8.6, -5.4, V0-1.7, V0, 3.1, 3.9)  # back porch
        for cu in (-8.4, -5.6): s.column(cu, V0-1.55, 0, 3.1, 0.1)
    if stage >= 3:
        for lvl in (5.05, 8.15):
            s.rail(((-5.6, vf+1.35), (-1.8, vf+1.35)), lvl, lvl+0.95)
        s.brackets(((U0, vf), (u_mid, vf)), EAVE, n=13)
        s.brackets(((U0, V0), (U0, vf)), EAVE, n=11)
        front = ((U0, vf), (u_mid, vf))
        for t in (0.16, 0.84): s.win(front, t, 0.8, 0.35, 1.35, "arch")  # basement
        for cu in (-8.5, -4.0, 0.8): s.cyl(cu, -1.0, 0.09, 10.55, TOTAL+0.45, mat="accent", seg=8)
        s.band(U0, u_mid, V0, vf, 4.85, 5.08, mat="trim", off=0.07)
    if stage >= 4:  # JUDGE largest fix: wing/rear fenestration (3/floor rhythm, segmental-arch approx)
        wing_e = ((U1, vf), (U1, -0.65)); wing_s = ((u_mid, -0.65), (U1, -0.65))
        for seg in (wing_e, wing_s):
            for h0, h1 in [(2.1,4.5),(5.3,7.7),(8.35,9.7)]:
                for t in (0.3, 0.7): s.win(seg, t, 0.85, h0, h1, "arch")
        rear = ((u_mid, V0), (U0, V0))
        for t in (0.18, 0.68): s.win(rear, t, 0.9, 2.1, 4.5, "arch")
        for t in (0.42, 0.58): s.win(((U0, vf), (u_mid, vf)), t, 0.55, 1.9, 4.2)  # entry sidelights
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, 'Eave 10.3/ridge 12.3 from 3 stories+daylight basement (index); Overture ML 5.32m rejected, flagged.', photo_credit='NRHP nomination Photos PDF (index evidence)')
def write_stage(stage, slug):
    return write_model(SPEC, build(stage).B.g, HERE, slug, stage=stage,
                       wall_color_from_stage=None, compact=False,
                       update_bytes=True)

def main():
    run_uv_stages(REF, NAME, HERE, ANCHOR, U0, U1, V0, V1, write_stage,
                  render_gltf_png, extra_stages=(), candidate_stage=4)

if __name__ == "__main__":
    main()
