#!/usr/bin/env python3
"""Cathedral of Saint Helena, 530 N. Ewing St. Evidence (index): tawny Bedford Indiana limestone, steeply pitched red-tile roof, cruciform plan, twin transepts, semi-circular apse, two tiers tall wide windows aisle+clerestory, matched spires 250ft, life-size statuary west front; twin front towers dark spires+crosses, transept gable, low side aisles, ~5 tall arched nave windows. Heights: clerestory eave 20.45, nave ridge ~27.5 photo ratio, spires 76.2 (250ft Section 7; earlier note 230ft/70.1m conflict flagged).

REBUILD FROM SCRATCH (tranche B, Lewis & Clark): new bespoke sculpting
script; old pipeline/manual/<ref>.py was read as evidence (docstring)
only, no geometry copied. Evidence below is from the county index
(models/montana/lewis_and_clark/index.yaml) synthesis/photo record.
Stages: 1 massing, 2 openings/features, 3 refinement. Running this
script writes iteration-1/2/3.png (via pipeline/render_gltf_png.py)
and candidate.gltf in this directory. It does NOT touch
models-by-gers/ or index.yaml. No generic generator, no photo textures.
Plan coords x=east, y=north (m); glTF [x, height, -y]. Local frame:
u at -29.4 deg from east, v = u rotated +90 deg. Sculpt origin =
footprint ring vertex-mean = anchor (-112.0336073, 46.5901208) (county index.yaml anchor),
never the NRHP locator point.
"""
import json, math, struct, sys
from pathlib import Path

REF = "80004270"; NAME = "Cathedral of Saint Helena"; GERS = "81c86880-c260-408f-b350-f28b7233e6cc"
ANG = -29.4; EAVE = 20.45; TOTAL = 76.2
WALL = [0.76, 0.68, 0.52, 1]; ROOF = [0.55, 0.22, 0.16, 1]; ACCENT = [0.2, 0.28, 0.45, 1]; TEXTURE = "ashlar"
ANCHOR = (-112.0336073, 46.5901208)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, run_uv_stages
import footprints
FOOTPRINTS=[
 {'gersId':'81c86880-c260-408f-b350-f28b7233e6cc','version':5,
  'outline':[[-112.0337682,46.5903217],[-112.0338956,46.5903692],[-112.0339384,46.5903148],[-112.0340147,46.5902224],[-112.0340615,46.5901657],[-112.0339418,46.5901192],[-112.0339247,46.5901426],[-112.033683,46.5900482],[-112.0337315,46.5899895],[-112.0336666,46.5899644],[-112.0335418,46.5899154],[-112.0335105,46.5899353],[-112.033451,46.5899093],[-112.0334097,46.5898907],[-112.0333386,46.5899823],[-112.0333497,46.5899892],[-112.0332994,46.5900558],[-112.0332796,46.5900471],[-112.0332018,46.5901406],[-112.0332941,46.5901754],[-112.0333058,46.5902015],[-112.0334919,46.5902716],[-112.0335369,46.5902169],[-112.0337773,46.5903103],[-112.0337682,46.5903217]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
import render_gltf_png

def footprint_pts():
    return footprint_from_wkb("0103000000010000001900000044a9184229025cc03fcf55a98f4b47409c5e73582b025cc06848cb37914b47400785f70b2c025cc0222c746f8f4b47405405fe4b2d025cc0eeae58688c4b4740602349102e025cc0485cb68c8a4b4740e93d3a1a2c025cc0ef5ea406894b4740b44181d22b025cc0fb7cefca894b474098dbbddc27025cc026080db3864b474015562aa828025cc0e0bda3c6844b4740ec7df49727025cc0f2e615f4834b47402283818c25025cc011340b59824b4740a664390925025cc0c320faff824b47402fc1a90f24025cc09a8ddf25824b4740a137706223025cc0765bd889814b4740712c393822025cc004dc3d8a844b474036b5c76622025cc0217f1fc4844b47407e7ece9321025cc056e8cdf2864b4740ef67c24021025cc0c1ccd2a9864b4740c64a71fa1f025cc05a8528ba894b474096a9937d21025cc0adf314de8a4b47401871a6ae21025cc06b4606b98b4b474094cb35bb24025cc0f9e010058e4b4740642df47725025cc0f485353a8c4b474038b6436829025cc0f87eb4498f4b474044a9184229025cc03fcf55a98f4b4740", -112.033607292, 46.590120832000004)  # embedded footprint+anchor (county index)

PTS = footprint_pts()
T, _th = uv_transform(ANG); _U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
_loc = [(p[0] * _U[0] + p[1] * _U[1], p[0] * _V[0] + p[1] * _V[1]) for p in PTS]
U0, U1 = min(p[0] for p in _loc), max(p[0] for p in _loc)
V0, V1 = min(p[1] for p in _loc), max(p[1] for p in _loc)


def build(stage):
    s = UVSculptor(PTS, T, _th); vc = 0.9  # nave centreline in v
    # twin west towers
    for v0, v1 in [(6.2, 13.1), (-12.7, -5.5)]:
        s.walls(U0, -22.2, v0, v1, 0, 38.0)
        s.walls(U0+0.35, -22.55, v0+0.35, v1-0.35, 38.0, 48.0)  # belfry stage
        s.cone(-27.45, (v0+v1)/2, 5.3, 48.0, 74.2, mat="roof", seg=8)  # octagonal spire
    s.walls(U0, -22.2, -5.5, 6.2, 0, 29.0, sides="NSW")  # west front block
    s.roof_gable(U0, -20.5, -5.5, 6.2, 29.0, 35.5, axis="u", over=0.3)
    s.walls(-22.2, 14.0, vc-5.1, vc+5.1, 0, EAVE, sides="NS")  # clerestory nave
    s.roof_gable(-22.2, 14.0, vc-5.1, vc+5.1, EAVE, 27.5, axis="u", over=0.35)
    for v0, v1 in [(-9.84, vc-5.1), (vc+5.1, 11.9)]:  # side aisles
        s.walls(-22.2, 0.0, v0, v1, 0, 9.5, sides="NS")
        s.roof_shed_v(-22.2, 0.0, v0, v1, 9.5 if v0 < vc else 12.5, 12.5 if v0 < vc else 9.5)
    s.walls(-1.0, 15.0, V0+0.4, V1-0.4, 0, EAVE, sides="NSEW")  # transept block
    s.roof_gable(-1.0, 15.0, V0+0.4, V1-0.4, EAVE, 27.5, axis="v", over=0.35)
    apse = [(14.0, vc-5.5), (20.5, vc-5.0), (23.8, vc-1.8), (23.8, vc+3.6), (20.5, vc+6.8), (14.0, vc+6.5)]
    s.prism(apse, 0, 16.0)
    s.cone(17.6, vc+0.5, 6.4, 16.0, 24.5, mat="roof", seg=10)  # apse conical roof approx
    for v0, v1 in [(-14.7, -6.0), (8.0, 17.1)]:  # side chapels flanking apse
        s.walls(16.0, 25.7, v0, v1, 0, 10.0, sides="NSE")
        s.roof_hip(16.0, 25.7, v0, v1, 10.0, 14.5, inset=3.2)
    if stage >= 2:
        west = ((U0, -5.5), (U0, 6.2))
        s.win(west, 0.5, 5.6, 17.5, 23.1, "disc")  # rose window
        for t in (0.22, 0.5, 0.78):
            s.win(west, t, 2.1, 0.2, 8.6, "gothic")  # three portals
        for v0, v1 in [(6.2, 13.1), (-12.7, -5.5)]:  # paired lancet belfries, west faces
            seg = ((U0+0.35, v0+0.35), (U0+0.35, v1-0.35))
            for t in (0.32, 0.68): s.win(seg, t, 1.5, 39.5, 46.8, "gothic")
            seg2 = ((U0, v0), (U0, v1))
            for t in (0.32, 0.68): s.win(seg2, t, 1.6, 12.0, 24.0, "gothic")
        for seg, h0, h1 in [(((-22.2, vc-5.1), (0.0, vc-5.1)), 12.8, 19.6),
                            (((0.0, vc+5.1), (-22.2, vc+5.1)), 12.8, 19.6),
                            (((-22.2, -9.84), (0.0, -9.84)), 1.8, 8.6),
                            (((0.0, 11.9), (-22.2, 11.9)), 1.8, 8.6)]:  # two tiers, 5 bays
            for i in range(5): s.win(seg, (i+0.5)/5, 2.3, h0, h1, "gothic")
        for seg in [((15.0, V0+0.4), (-1.0, V0+0.4)), ((-1.0, V1-0.4), (15.0, V1-0.4))]:
            s.win(seg, 0.5, 6.4, 4.0, 17.5, "gothic")   # transept great window
            s.win(seg, 0.5, 3.0, 18.6, 21.6, "disc")    # small rose
            s.win(seg, 0.5, 2.2, 0.2, 3.8, "gothic")    # transept portal
        for seg in [(apse[1], apse[2]), (apse[2], apse[3]), (apse[3], apse[4])]:
            s.win(seg, 0.5, 1.9, 3.0, 13.5, "gothic")
    if stage >= 3:
        for v0, v1 in [(6.2, 13.1), (-12.7, -5.5)]:  # pinnacles + crosses
            for cu, cv in [(U0+0.5, v0+0.5), (U0+0.5, v1-0.5), (-22.7, v0+0.5), (-22.7, v1-0.5)]:
                s.cyl(cu, cv, 0.55, 46.0, 50.5, mat="wall", seg=8)
                s.cone(cu, cv, 0.72, 50.5, 54.5, mat="roof", seg=8)
            cu, cv = -27.45, (v0+v1)/2
            s.box(cu-0.14, cu+0.14, cv-0.14, cv+0.14, 74.2, TOTAL, mat="trim")
            s.box(cu-0.85, cu+0.85, cv-0.14, cv+0.14, TOTAL-1.15, TOTAL-0.85, mat="trim")
        for i in range(6):  # aisle buttresses between bays
            u = -22.2 + i * 4.44
            s.box(u-0.55, u+0.55, -11.0, -9.7, 0, 10.5, mat="wall")
            s.box(u-0.55, u+0.55, 11.75, 13.05, 0, 10.5, mat="wall")
        west = ((U0, -5.5), (U0, 6.2))
        for t in (0.1, 0.36, 0.64, 0.9):  # statuary niches, simplified figures
            u = U0; v = -5.5 + 11.7 * t
            s.box(u-0.45, u, v-0.42, v+0.42, 9.2, 13.4, mat="trim")
            s.cyl(u-0.22, v, 0.3, 13.4, 14.15, mat="trim", seg=8)
        for k in range(6):  # rose spokes
            a = math.radians(k * 30)
            s.box(U0-0.18, U0, vc-2.75*math.sin(a)-0.16, vc-2.75*math.sin(a)+0.16,
                  20.3+2.75*math.cos(a)-0.16, 20.3+2.75*math.cos(a)+0.16, mat="trim")
        s.band(U0, -22.2, -12.7, 13.1, 37.4, 38.15, mat="trim", off=0.1)
    if stage >= 4:  # JUDGE largest fix: two-tier nave windows proud + tower side lancets + west gablet
        for seg, h0, h1 in [(((-22.2, vc-5.18), (0.0, vc-5.18)), 12.6, 19.9),
                            (((0.0, vc+5.18), (-22.2, vc+5.18)), 12.6, 19.9),
                            (((-22.2, -9.92), (0.0, -9.92)), 1.6, 8.8),
                            (((0.0, 11.98), (-22.2, 11.98)), 1.6, 8.8)]:
            for i in range(5): s.win(seg, (i+0.5)/5, 2.6, h0, h1, "gothic")
        for v0, v1 in [(6.2, 13.1), (-12.7, -5.5)]:  # tower flank lancets
            seg = ((U0, v0), (-22.2, v0)) if v0 > 0 else ((U0, v1), (-22.2, v1))
            for t in (0.35, 0.7): s.win(seg, t, 1.7, 14.0, 30.0, "gothic")
        s.pyramid(U0+0.4, vc, 1.2, 3.2, 29.0, 37.5)  # west-front gablet over rose
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, 'Clerestory eave 20.45 (Overture/index), nave ridge 27.5 photo ratio, spire total 76.2=250ft Section 7; 230ft conflict flagged.', photo_credit='NRHP nomination Photos PDF (index evidence)')
def write_stage(stage, slug):
    return write_model(SPEC, build(stage).B.g, HERE, slug, stage=stage,
                       wall_color_from_stage=None, compact=False,
                       update_bytes=True)

def main():
    run_uv_stages(REF, NAME, HERE, ANCHOR, U0, U1, V0, V1, write_stage,
                  render_gltf_png, extra_stages=(), candidate_stage=4)

if __name__ == "__main__":
    main()
