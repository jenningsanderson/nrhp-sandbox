#!/usr/bin/env python3
"""Lincoln Lodge, Stemple Pass Rd., Lincoln. Evidence (index): two-story gable-roofed log building on concrete foundation, 32x80ft (9.75x24.4m), large peeled unhewn pine/tamarack logs, overlapping full saddle notches; south one 4/4 + seven 6/6 double-hung windows both floors; east gable three 6/6 each floor, wood-shingle gable above eaves, overhanging roof on five large wooden brackets, metal fire escape center; north identical fenestration + small lean-to. Photo: 8 bays, door right of center, steep metal gable ridge parallel to facade. FOOTPRINT FLAG: polygon merges lodge+west addition+north structures (anchor unverified); model lodge only aligned to south+east edges.

REBUILD FROM SCRATCH (tranche B, Lewis & Clark): new bespoke sculpting
script; old pipeline/manual/<ref>.py was read as evidence (docstring)
only, no geometry copied. Evidence below is from the county index
(models/montana/lewis_and_clark/index.yaml) synthesis/photo record.
Stages: 1 massing, 2 openings/features, 3 refinement. Running this
script writes iteration-1/2/3.png (via pipeline/render_gltf_png.py)
and candidate.gltf in this directory. It does NOT touch
models-by-gers/ or index.yaml. No generic generator, no photo textures.
Plan coords x=east, y=north (m); glTF [x, height, -y]. Local frame:
u at 7.4 deg from east, v = u rotated +90 deg. Sculpt origin =
footprint ring vertex-mean = anchor (-112.6817498, 46.9562633) (county index.yaml anchor),
never the NRHP locator point.
"""
import json, math, struct, sys
from pathlib import Path

REF = "86002931"; NAME = "Lincoln Lodge"; GERS = "5f33efd3-2101-4526-b5cb-82cb93c249a6"
ANG = 7.4; EAVE = 5.8; TOTAL = 9.9
WALL = [0.33, 0.23, 0.15, 1]; ROOF = [0.4, 0.42, 0.44, 1]; ACCENT = [0.14, 0.16, 0.18, 1]; TEXTURE = "clapboard"
ANCHOR = (-112.6817498, 46.9562633)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, run_uv_stages
import footprints
FOOTPRINTS=[
 {'gersId':'5f33efd3-2101-4526-b5cb-82cb93c249a6','version':2,
  'outline':[[-112.6814254,46.9561998],[-112.6814474,46.9563114],[-112.6817914,46.9562804],[-112.6818064,46.9563588],[-112.6819024,46.9563502],[-112.6818864,46.9562686],[-112.6820424,46.9562546],[-112.6820214,46.9561463],[-112.6814254,46.9561998]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
import render_gltf_png

def footprint_pts():
    return footprint_from_wkb("010300000001000000090000007aea47799c2b5cc08bb84ac1647a47406e3c8ed59c2b5cc05fe57569687a47406b6c6578a22b5cc024e76965677a4740068d4fb7a22b5cc0f39e14f7697a474017c4f649a42b5cc0f442f0ae697a474094e5da06a42b5cc08a986d02677a4740109f2a95a62b5cc025d3fc8c667a4740040b163da62b5cc080588000637a47407aea47799c2b5cc08bb84ac1647a4740", -112.68174984444444, 46.95626332222222)  # embedded footprint+anchor (county index)

PTS = footprint_pts()
T, _th = uv_transform(ANG); _U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
_loc = [(p[0] * _U[0] + p[1] * _U[1], p[0] * _V[0] + p[1] * _V[1]) for p in PTS]
U0, U1 = min(p[0] for p in _loc), max(p[0] for p in _loc)
V0, V1 = min(p[1] for p in _loc), max(p[1] for p in _loc)


def build(stage):
    s = UVSculptor(PTS, T, _th); u1 = U1; u0 = u1 - 24.4; v0 = V0; v1 = v0 + 9.75
    s.walls(u0, u1, v0, v1, 0, EAVE)
    s.band(u0, u1, v0, v1, 0, 0.55, mat="trim", off=0.05)
    s.roof_gable(u0, u1, v0, v1, EAVE, TOTAL, axis="u", over=0.65)
    if stage >= 2:
        south = ((u0, v0), (u1, v0)); north = ((u1, v1), (u0, v1))
        for i in range(8):
            t = (i + 0.5) / 8
            if i != 4: s.win(south, t, 0.95, 1.05, 2.65)
            s.win(south, t, 0.95, 3.75, 5.35)
            s.win(north, t, 0.95, 1.05, 2.65); s.win(north, t, 0.95, 3.75, 5.35)
        s.win(south, 4.5/8, 1.1, 0.1, 2.45, "door")
        east = ((u1, v0), (u1, v1))
        for t in (0.22, 0.5, 0.78):
            s.win(east, t, 0.95, 1.05, 2.65); s.win(east, t, 0.95, 3.75, 5.35)
        s.win(east, 0.5, 0.85, 6.7, 8.1)  # upper gable 6/6
        west = ((u0, v1), (u0, v0))
        for t in (0.3, 0.7): s.win(west, t, 0.9, 3.75, 5.35)
        s.walls(u0+10.2, u0+14.2, v1, v1+1.7, 0, 2.5, sides="NEW")  # north lean-to
        s.roof_shed_v(u0+10.2, u0+14.2, v1, v1+1.7, 3.15, 2.5)
    if stage >= 3:
        for h in [0.95 + 0.48*i for i in range(10)]:  # log courses
            s.band(u0, u1, v0, v1, h, h+0.09, mat="accent", off=0.035)
        for cu, cv in [(u0,v0),(u0,v1),(u1,v0),(u1,v1)]:  # saddle-notch corner blocks
            for h in (0.8, 2.2, 3.6, 5.0):
                s.box(cu-0.34, cu+0.34, cv-0.34, cv+0.34, h, h+0.42, mat="wall")
        s.brackets(((u1+0.55, v0+0.7), (u1+0.55, v1-0.7)), EAVE+0.55, n=5)
        s.box(u1, u1+1.15, (v0+v1)/2-1.5, (v0+v1)/2+1.5, 3.45, 3.6, mat="accent")
        s.rail(((u1+1.15, (v0+v1)/2-1.5), (u1+1.15, (v0+v1)/2+1.5)), 3.6, 4.55, n=7)
        for i in range(6):  # fire-escape stair treads down east face
            s.box(u1+0.15+i*0.16, u1+1.05+i*0.16, (v0+v1)/2+1.5, (v0+v1)/2+2.25,
                  3.3-i*0.55, 3.42-i*0.55, mat="accent")
        s.cyl(u0+6.0, v0+2.2, 0.11, 7.6, 9.35, mat="accent", seg=8)  # stovepipe
    if stage >= 4:  # JUDGE largest fix: log reading - proud log courses + gable shingle band (footprint merge unfixable here)
        for h in [0.72 + 0.48*i for i in range(11)]:
            s.band(u0, u1, v0, v1, h, h+0.13, mat="accent", off=0.07)
        s.band(u1-0.7, u1, v0, v1, 5.85, 6.25, mat="roof", off=0.06)  # east gable shingle zone
        for t in (0.22, 0.5, 0.78):  # east windows proud of log bands
            s.win(((u1+0.08, v0), (u1+0.08, v1)), t, 0.95, 1.05, 2.65)
            s.win(((u1+0.08, v0), (u1+0.08, v1)), t, 0.95, 3.75, 5.35)
    if stage >= 6:  # ROUND 6: wall baseColorFactor (write_stage) + south/east windows proud of log bands.
        # FOOTPRINT IMPOSSIBLE in current Overture: latest 2026-12-16.0 rechecked 2026-12-29,
        # same GERS 5f33efd3 merged 632 m2 46.8x23.3 m (lodge+ca.1960 addition/garage), no split
        # candidate; lodge-only 32x80 ft form kept, needs footprint split before promotion.
        south6 = ((u0, v0-0.1), (u1, v0-0.1))
        for i in range(8):
            t = (i + 0.5) / 8
            if i != 4: s.win(south6, t, 0.95, 1.05, 2.65)
            s.win(south6, t, 0.95, 3.75, 5.35)
        s.win(south6, 4.5/8, 1.1, 0.1, 2.45, "door")
    if stage >= 7:  # ROUND 7 (sculptor, not judge): round-6 identity weak -
        # flat dark walls, cream slab windows, log courses/saddle notches/
        # gable shingles/brackets barely legible. Footprint merge unchanged.
        for h in [0.72 + 0.48*i for i in range(11)]:  # light chinking lines
            s.band(u0, u1, v0, v1, h+0.20, h+0.30, mat="trim", off=0.13)
        for i in range(8):  # dark glazing panels over cream slab windows, S+N
            cu = u0 + (i+0.5)*24.4/8
            for h0, h1 in [(1.05, 2.65), (3.75, 5.35)]:
                if i != 4 or h0 > 3: s.box(cu-0.42, cu+0.42, v0-0.24, v0-0.15, h0, h1, mat="accent")
                s.box(cu-0.42, cu+0.42, v1+0.15, v1+0.24, h0, h1, mat="accent")
            s.box(cu-0.05, cu+0.05, v0-0.27, v0-0.18, 1.05, 5.35, mat="trim")  # sash bar
        for t in (0.22, 0.5, 0.78):  # east glazing panels
            cv = v0 + t*9.75
            for h0, h1 in [(1.05, 2.65), (3.75, 5.35)]:
                s.box(u1+0.14, u1+0.23, cv-0.42, cv+0.42, h0, h1, mat="accent")
        for cu, cv in [(u0, v0), (u0, v1), (u1, v0), (u1, v1)]:  # saddle notches
            for i, h in enumerate([0.55 + 0.68*j for j in range(8)]):
                d = 0.46 if i % 2 == 0 else 0.34
                s.box(cu-d, cu+d, cv-d, cv+d, h, h+0.36,
                      mat="trim" if i % 2 == 0 else "accent")
        vc = (v0+v1)/2  # east gable wood-shingle courses, narrowing to ridge
        for i, h in enumerate([6.0 + 0.42*j for j in range(9)]):
            hw = max(0.4, 4.875*(9.9-h)/4.1)
            s.box(u1-0.02, u1+0.20, vc-hw, vc+hw, h, h+0.10,
                  mat="trim" if i % 2 == 0 else "accent")
        for cv in [v0+1.1+1.9*j for j in range(5)]:  # five large eave brackets E
            s.box(u1+0.05, u1+0.85, cv-0.17, cv+0.17, 5.55, 6.35, mat="trim")
            s.box(u1+0.55, u1+0.95, cv-0.12, cv+0.12, 5.15, 5.75, mat="accent")
        s.box(u1, u1+1.3, vc-1.6, vc+1.6, 3.42, 3.62, mat="accent")  # fire escape
        s.rail(((u1+1.3, vc-1.6), (u1+1.3, vc+1.6)), 3.62, 4.6, n=8)
        for cu in [u0+2.0+2.75*j for j in range(9)]:  # metal roof seams, S slope
            s.B.roof_quad("accent", (T(cu-0.07, v0-0.62), 5.72), (T(cu+0.07, v0-0.62), 5.72),
                          (T(cu+0.07, vc), 9.96), (T(cu-0.07, vc), 9.96))
        s.box(u0-0.7, u1+0.7, vc-0.16, vc+0.16, 9.82, 10.02, mat="trim")  # ridge
    if stage >= 8:  # ROUND 8: chinking toned down; footprint decomposition
        # log-brown overlay covers centre of bright chink lines, thin line left
        for h in [0.72 + 0.48*i for i in range(11)]:
            s.band(u0, u1, v0, v1, h+0.225, h+0.275, mat="wall", off=0.145)
        # lodge-only decomposition: corner markers + west junction band where
        # ca.1960 addition/garage merge into the GERS polygon (unmodelled)
        for cu, cv in [(u0,v0),(u0,v1),(u1,v0),(u1,v1)]:
            s.box(cu-0.30, cu+0.30, cv-0.30, cv+0.30, 0.0, 0.85, mat="trim")
        s.box(u0-0.18, u0+0.18, v0, v1, 0.0, EAVE, mat="accent")  # west junction
        s.band(u0, u1, v0, v1, 0.0, 0.30, mat="accent", off=0.10)  # lodge plinth line
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, 'Eave 5.8/ridge 9.9 by 2 stories+steep roof; Overture ML 3.16m rejected, flagged.', photo_credit='NRHP nomination Photos PDF (index evidence)')
def write_stage(stage, slug):
    return write_model(SPEC, build(stage).B.g, HERE, slug, stage=stage,
                       wall_color_from_stage=6, compact=False,
                       update_bytes=True,
                       extras={"held": True, "stage": stage,
                               "overtureBuildingId": GERS,
                               "sculptOriginLonLat": list(ANCHOR),
                               "stage8": "chinking toned down (log-brown overlay, thin line left); lodge footprint decomposition corner markers + west junction band + plinth line; merged GERS evidence kept; two-panel iteration-8; held pending judge",
                               "footprintDecomposition": {"lodge": "24.4x9.75m text dims aligned S/E edges of merged polygon", "mergedRemainder": "ca.1960 addition/garage in 628-632m2 GERS 5f33efd3, unmodelled", "evidence": "latest Overture 2026-12-16.0 rechecked round 6: same merged polygon 46.8x23.3m, no split candidate; anchor verified=False"}},
                       extras_mode="setdefault_update")

def main():
    run_uv_stages(REF, NAME, HERE, ANCHOR, U0, U1, V0, V1, write_stage,
                  render_gltf_png, extra_stages=(8,), candidate_stage=8)

if __name__ == "__main__":
    main()
