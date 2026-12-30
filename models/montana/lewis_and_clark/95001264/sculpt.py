#!/usr/bin/env python3
"""Appleton House No. 9, 1999 Euclid Ave., Helena. Evidence (index): 2.5-story Queen Anne, brick first floor, staggered-butt shingles upper; steep gable across central core, lower cross gable rear; primary facade two-story octagonal bay to conical peak, second-floor balcony enframed by bay (later glass-enclosed); wooden porch lattice/bentwood arched openings wraps northwest corner, central pediment scrollwork; east low-relief gabled masses + narrow stair bay; west bay octagonal base/square above; south rear cross-gable, exterior chimney. Photo: central octagonal bay, three arched porch openings, conical cap. Footprint plain rectangle; bay/porch proud.

REBUILD FROM SCRATCH (tranche B, Lewis & Clark): new bespoke sculpting
script; old pipeline/manual/<ref>.py was read as evidence (docstring)
only, no geometry copied. Evidence below is from the county index
(models/montana/lewis_and_clark/index.yaml) synthesis/photo record.
Stages: 1 massing, 2 openings/features, 3 refinement. Running this
script writes iteration-1/2/3.png (via pipeline/render_gltf_png.py)
and candidate.gltf in this directory. It does NOT touch
models-by-gers/ or index.yaml. No generic generator, no photo textures.
Plan coords x=east, y=north (m); glTF [x, height, -y]. Local frame:
u at -20.3 deg from east, v = u rotated +90 deg. Sculpt origin =
footprint ring vertex-mean = anchor (-112.0652587, 46.6056141) (county index.yaml anchor),
never the NRHP locator point.
"""
import json, math, struct, sys
from pathlib import Path

REF = "95001264"; NAME = "Appleton House No. 9"; GERS = "8408b94a-c28c-47ba-ae8c-987bad422fa6"
ANG = -20.3; EAVE = 6.0; TOTAL = 9.2
WALL = [0.62, 0.38, 0.28, 1]; ROOF = [0.28, 0.24, 0.22, 1]; ACCENT = [0.17, 0.21, 0.25, 1]; TEXTURE = "brick"
ANCHOR = (-112.0652587, 46.6056141)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, run_uv_stages
import footprints
FOOTPRINTS=[
 {'gersId':'8408b94a-c28c-47ba-ae8c-987bad422fa6','version':2,
  'outline':[[-112.0653365,46.6055739],[-112.0652136,46.6055424],[-112.0651419,46.6056743],[-112.0652648,46.6057058],[-112.0653365,46.6055739]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
import render_gltf_png

def footprint_pts():
    return footprint_from_wkb("010300000001000000050000000caf24792e045cc0d5e70f72834d474049d0a9752c045cc0b12bd269824d47405b86ee482b045cc08b4347bc864d47401e65694c2d045cc0afff84c4874d47400caf24792e045cc0d5e70f72834d4740", -112.06525866, 46.60561406)  # embedded footprint+anchor (county index)

PTS = footprint_pts()
T, _th = uv_transform(ANG); _U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
_loc = [(p[0] * _U[0] + p[1] * _U[1], p[0] * _V[0] + p[1] * _V[1]) for p in PTS]
U0, U1 = min(p[0] for p in _loc), max(p[0] for p in _loc)
V0, V1 = min(p[1] for p in _loc), max(p[1] for p in _loc)


def build(stage):
    s = UVSculptor(PTS, T, _th); vf = V1  # north front on Euclid
    s.walls(U0, U1, V0, vf, 0, EAVE)
    _gable = "trim" if stage >= 5 else "wall"  # stage 5: gables are shingle (pale), not brick
    s.roof_gable(U0, U1, V0+2.2, vf, EAVE, TOTAL, axis="u", over=0.45, gable=_gable)
    s.roof_gable(-1.6, 3.6, V0, V0+5.4, EAVE-0.55, 8.2, axis="v", over=0.35, gable=_gable)  # rear cross gable
    cu = 1.0  # central octagonal bay
    pts = [(cu-1.75, vf-0.2), (cu-1.75, vf+0.8), (cu-0.9, vf+1.65),
           (cu+0.9, vf+1.65), (cu+1.75, vf+0.8), (cu+1.75, vf-0.2)]
    s.prism(pts, 0, 7.45)
    s.cone(cu, vf+0.55, 2.05, 7.45, 9.65, mat="roof", seg=8)  # conical peak above roof slope
    s.walls(U1, U1+0.85, 0.6, 3.4, 0, 6.6, sides="NSE")   # east stair bay
    s.roof_gable(U1, U1+0.85, 0.6, 3.4, 6.6, 7.7, axis="v", over=0.2, gable=_gable)
    wpts = [(U0, 0.4), (U0-0.95, 1.25), (U0-0.95, 3.15), (U0, 4.0)]  # west bay
    s.prism(wpts, 0, 3.25); s.walls(U0-0.8, U0, 1.05, 3.35, 3.25, 6.35, sides="NSW")
    if stage >= 2:
        s.box(U0-0.55, U1+0.55, vf, vf+1.75, 0, 0.48, mat="trim")       # porch deck front
        s.box(U0-1.75, U0, 3.6, vf+1.75, 0, 0.48, mat="trim")           # wrap NW corner
        s.roof_shed_v(U0-0.7, U1+0.7, vf-0.3, vf+1.95, 3.75, 3.28)
        s.roof_shed_u(U0-1.95, U0+0.3, 3.6, vf+1.95, 3.28, 3.75)
        for px in (U0-0.35, -1.55, 3.55, U1+0.35):
            s.column(px, vf+1.6, 0.48, 3.28, 0.11)
        for py in (4.2, 6.6):
            s.column(U0-1.6, py, 0.48, 3.28, 0.11)
        porch_front = ((U0-0.55, vf+1.75), (U1+0.55, vf+1.75))
        for t in (0.2, 0.5, 0.8):  # three broad bentwood arches (openings)
            s.win(porch_front, t, 2.15, 0.55, 3.2, "arch", mat="accent")
        bay_front = ((cu-0.9, vf+1.65), (cu+0.9, vf+1.65))
        s.win(bay_front, 0.5, 1.45, 0.85, 3.05)       # parlor bay window
        s.win(bay_front, 0.5, 1.45, 3.95, 6.55)       # glass-enclosed balcony
        front = ((U0, vf), (U1, vf))
        s.win(front, 0.14, 1.1, 0.6, 2.95, "door")
        for t in (0.14, 0.88): s.win(front, t, 0.92, 3.95, 5.75)
        east = ((U1, V0), (U1, vf)); west = ((U0, vf), (U0, V0))
        for seg in (east, west):
            for t in (0.22, 0.48, 0.78):
                s.win(seg, t, 0.9, 0.9, 2.85); s.win(seg, t, 0.9, 3.95, 5.75)
        s.win(((U1+0.85, 0.6), (U1+0.85, 3.4)), 0.5, 0.85, 3.7, 6.1, "arch")  # stair bay
        rear = ((U1, V0), (U0, V0))
        for t in (0.3, 0.68): s.win(rear, t, 0.9, 0.9, 2.85); s.win(rear, t, 0.9, 3.95, 5.6)
        s.win(rear, 0.5, 1.05, 0.45, 2.8, "door")
        s.steps(rear, 0.5, w=1.8, top=0.45, n=3)
    if stage >= 3:
        s.band(U0, U1, V0, vf, 3.18, 3.42, mat="trim", off=0.07)  # brick/shingle storey divide (two-tone band removed: painter slash)
        s.band(U0-0.7, U1+0.7, vf-0.3, vf+1.95, 3.02, 3.3, mat="trim", off=0.06)  # lattice frieze
        s.pyramid(cu, vf+1.95, 1.35, 0.5, 3.28, 4.35)  # central porch pediment
        s.rail(((U0-0.55, vf+1.75), (-1.55, vf+1.75)), 0.48, 1.35)
        s.rail(((3.55, vf+1.75), (U1+0.55, vf+1.75)), 0.48, 1.35)
        s.chimney(-2.35, V0-0.35, 0, 8.85, 0.85)  # exterior rear chimney, offset west
        s.dormer(-2.6, V0+0.4, "S", 6.15, w=1.0, h=1.25, depth=1.1)
        s.brackets(((U0, vf), (U1, vf)), EAVE, n=9)
    if stage == 4:  # JUDGE largest fix: upper-storey staggered shingle courses over brick first floor
        for h in [3.5 + 0.42*i for i in range(6)]:
            s.band(U0, U1, V0, vf, h, h+0.2, mat="roof", off=0.055)
        front = ((U0, vf+0.1), (U1, vf+0.1))  # upper front windows proud of shingle courses
        for t in (0.14, 0.88): s.win(front, t, 0.95, 3.95, 5.8)
        bay_front = ((cu-0.9, vf+1.73), (cu+0.9, vf+1.73))
        s.win(bay_front, 0.5, 1.5, 3.95, 6.6)
        for seg in [((U1+0.1, V0), (U1+0.1, vf)), ((U0-0.1, vf), (U0-0.1, V0))]:
            for t in (0.22, 0.48, 0.78): s.win(seg, t, 0.92, 3.95, 5.8)
    if stage >= 5:  # FIX LOOP stage 5 (JUDGE held: upper storey still brick-toned)
        # Two-material storeys within writer's 4 materials: wall=brick texture
        # (1st floor), trim=cream/pale staggered-butt shingle cladding solid
        # over the whole upper storey (photo: pale shingles vs red-orange
        # brick), roof=dark shingle roof + thin course lines, accent=glass.
        s.band(U0, U1, V0, vf, 3.42, 6.02, mat="trim", off=0.09)
        pts5 = [(cu-1.84, vf-0.2), (cu-1.84, vf+0.86), (cu-0.95, vf+1.74),
                (cu+0.95, vf+1.74), (cu+1.84, vf+0.86), (cu+1.84, vf-0.2)]
        s.prism(pts5, 3.42, 7.45, mat="trim")  # octagonal bay upper, pale shingle
        s.walls(U0-0.89, U0+0.02, 0.98, 3.42, 3.25, 6.35, mat="trim", sides="NSW")  # west bay square upper
        s.walls(U1-0.02, U1+0.94, 0.53, 3.47, 3.42, 6.6, mat="trim", sides="NSE")  # east stair bay upper
        for h in [3.62 + 0.43*i for i in range(6)]:  # staggered course lines, thin
            s.band(U0, U1, V0, vf, h, h+0.045, mat="roof", off=0.105)
        # Upper windows re-placed proud of the shingle cladding, once only
        front = ((U0, vf+0.16), (U1, vf+0.16))
        for t in (0.14, 0.88): s.win(front, t, 0.95, 3.95, 5.8)
        s.win(((cu-0.95, vf+1.82), (cu+0.95, vf+1.82)), 0.5, 1.5, 3.95, 6.6)  # enclosed balcony
        for seg in [((U1+0.16, V0), (U1+0.16, vf)), ((U0-0.16, vf), (U0-0.16, V0)),
                    ((U1, V0-0.16), (U0, V0-0.16))]:
            for t in (0.22, 0.48, 0.78) if seg[0][1] != seg[1][1] else (0.3, 0.68):
                s.win(seg, t, 0.92, 3.95, 5.8)
        s.win(((U1+1.0, 0.6), (U1+1.0, 3.4)), 0.5, 0.85, 3.7, 6.1, "arch")  # stair bay
    if stage >= 6:  # ROUND 6: wall baseColorFactor=brick (write_stage) + 1st-floor S/E/W windows proud
        for seg in [((U1+0.1, V0), (U1+0.1, vf)), ((U0-0.1, vf), (U0-0.1, V0))]:
            for t in (0.22, 0.48, 0.78): s.win(seg, t, 0.95, 0.9, 2.85)
        rear6 = ((U1, V0-0.1), (U0, V0-0.1))
        for t in (0.3, 0.68): s.win(rear6, t, 0.95, 0.9, 2.85)
        s.band(U0, U1, V0, vf, 0.0, 0.5, mat="trim", off=0.08)  # foundation band
    if stage >= 7:  # ROUND 7 (sculptor, not judge): round-6 octagonal bay +
        # conical peak did not read, roof a dominant dark slab, oversize pale
        # gable triangle, cross-gable/bay hierarchy muddled.
        # bay: corner boards, belt, glazing on front + angled faces, both floors
        for cu2 in (cu-1.82, cu+1.82):
            s.box(cu2-0.14, cu2+0.14, vf+0.62, vf+0.98, 0, 7.45, mat="trim")
        pts7 = [(cu-1.92, vf-0.2), (cu-1.92, vf+0.92), (cu-1.0, vf+1.84),
                (cu+1.0, vf+1.84), (cu+1.92, vf+0.92), (cu+1.92, vf-0.2)]
        s.prism(pts7, 3.28, 3.56, mat="trim")                   # bay belt course
        s.win(((cu-1.0, vf+1.9), (cu+1.0, vf+1.9)), 0.5, 1.55, 0.8, 3.1)
        s.win(((cu-1.0, vf+1.9), (cu+1.0, vf+1.9)), 0.5, 1.55, 3.9, 6.7)
        for seg in [((cu-1.92, vf+0.92), (cu-1.0, vf+1.84)),
                    ((cu+1.0, vf+1.84), (cu+1.92, vf+0.92))]:
            s.win(seg, 0.5, 0.8, 0.9, 3.0); s.win(seg, 0.5, 0.8, 4.0, 6.6)
        # conical peak: eave ring, mid band, finial - hierarchy over roof
        s.cyl(cu, vf+0.55, 2.20, 7.32, 7.58, mat="trim", seg=8)
        s.cyl(cu, vf+0.55, 1.42, 8.38, 8.60, mat="accent", seg=8)
        s.column(cu, vf+0.55, 9.55, 10.15, 0.09, mat="accent")
        # pale gable triangles: shingle courses narrowing to ridge, E + W
        gvc = (V0+2.2+vf)/2
        for i, h in enumerate([6.35 + 0.45*j for j in range(6)]):
            hw = max(0.5, 5.69*(9.2-h)/3.2)
            m = "roof" if i % 2 == 0 else "accent"
            s.box(U1-0.02, U1+0.20, gvc-hw, gvc+hw, h, h+0.10, mat=m)
            s.box(U0-0.20, U0+0.02, gvc-hw, gvc+hw, h, h+0.10, mat=m)
        # main roof north-slope shingle courses + ridge cap (break dark slab)
        for h in (6.55, 7.15, 7.75, 8.35, 8.9):
            v = (vf+0.45) - (h-6.0)*((vf+0.45-gvc)/3.2)
            s.B.roof_quad("accent", (T(U0-0.45, v-0.14), h-0.05), (T(U1+0.45, v-0.14), h-0.05),
                          (T(U1+0.45, v+0.14), h+0.08), (T(U0-0.45, v+0.14), h+0.08))
        s.box(U0-0.5, U1+0.5, gvc-0.16, gvc+0.16, 9.12, 9.34, mat="trim")
        # cross-gable separation: ridge + eave trim, lower than main ridge
        s.box(0.84, 1.16, V0-0.4, V0+5.75, 8.12, 8.34, mat="trim")
        s.box(-1.95, 3.95, V0-0.42, V0-0.14, 5.38, 5.62, mat="trim")
        # porch arches + pediment proud on principal facade
        for t in (0.2, 0.5, 0.8):
            s.win(((U0-0.55, vf+1.92), (U1+0.55, vf+1.92)), t, 2.2, 0.55, 3.2, "arch", mat="accent")
        s.pyramid(cu, vf+2.02, 1.48, 0.56, 3.26, 4.42, mat="trim")
    if stage >= 8:  # ROUND 8 (judge r7: main roof dominant dark slab,
        # cross-gable vs bay hierarchy muddled, windows shard-like, gable
        # courses partial). Lighter roof (write_stage), bay/cone enlarged
        # solid glazing, cross-gable trimmed lower, sash windows proud.
        # bay + cone hierarchy: solid glazing, mullions, rings, finial
        s.win(((cu-1.05, vf+2.02), (cu+1.05, vf+2.02)), 0.5, 1.80, 0.72, 3.18)
        s.win(((cu-1.05, vf+2.02), (cu+1.05, vf+2.02)), 0.5, 1.80, 3.82, 6.85)
        for du in (-0.60, 0.0, 0.60):
            s.box(cu+du-0.07, cu+du+0.07, vf+1.96, vf+2.14, 0.72, 6.85, mat="trim")
        s.box(cu-1.02, cu+1.02, vf+1.96, vf+2.14, 3.18, 3.82, mat="trim")
        for seg in [((cu-2.02, vf+0.95), (cu-1.05, vf+2.02)),
                    ((cu+1.05, vf+2.02), (cu+2.02, vf+0.95))]:
            s.win(seg, 0.5, 0.95, 0.82, 3.10); s.win(seg, 0.5, 0.95, 3.92, 6.75)
        for cu2 in (cu-1.95, cu+1.95):
            s.box(cu2-0.17, cu2+0.17, vf+0.58, vf+1.02, 0, 7.55, mat="trim")
        s.cyl(cu, vf+0.55, 2.34, 7.28, 7.66, mat="trim", seg=8)   # cone eave ring
        s.cyl(cu, vf+0.55, 1.58, 8.30, 8.58, mat="trim", seg=8)
        s.cyl(cu, vf+0.55, 0.72, 9.18, 9.42, mat="accent", seg=8)
        s.column(cu, vf+0.55, 9.55, 10.35, 0.11, mat="accent")
        # main roof: courses both slopes + ridge/eave trim
        gvc = (V0+2.2+vf)/2
        for h in (6.45, 7.05, 7.65, 8.25, 8.80):
            for sgn in (1, -1):
                v = gvc + sgn*(vf+0.45-gvc)*(9.2-h)/3.2
                s.B.roof_quad("trim", (T(U0-0.50, v-0.13), h-0.04), (T(U1+0.50, v-0.13), h-0.04),
                              (T(U1+0.50, v+0.13), h+0.09), (T(U0-0.50, v+0.13), h+0.09))
        s.box(U0-0.55, U1+0.55, gvc-0.20, gvc+0.20, 9.10, 9.40, mat="trim")
        s.box(U0-0.55, U1+0.55, vf+0.28, vf+0.58, 5.88, 6.20, mat="trim")
        # gable triangles E/W: full narrowing courses + barge trim
        for i, h in enumerate([6.25 + 0.42*j for j in range(7)]):
            hw = max(0.45, 5.69*(9.2-h)/3.2)
            m = "accent" if i % 2 == 0 else "trim"
            s.box(U1-0.02, U1+0.26, gvc-hw, gvc+hw, h, h+0.12, mat=m)
            s.box(U0-0.26, U0+0.02, gvc-hw, gvc+hw, h, h+0.12, mat=m)
        # cross gable (rear, lower): ridge, bargeboards, eave, gable sash
        s.box(0.80, 1.20, V0-0.55, V0+5.90, 8.08, 8.38, mat="trim")
        s.box(-2.05, 4.05, V0-0.58, V0-0.26, 5.32, 5.68, mat="trim")
        s.win((( -1.6, V0-0.30), (3.6, V0-0.30)), 0.5, 1.15, 5.85, 7.55)
        for h in (6.05, 6.55, 7.05, 7.55):
            hw = max(0.4, 2.6*(8.2-h)/2.75)
            s.box(1.0-hw, 1.0+hw, V0-0.34, V0-0.10, h, h+0.10, mat="accent")
        # sash windows solid/proud all faces (kill shard read)
        for seg in [((U1+0.30, V0), (U1+0.30, vf)), ((U0-0.30, vf), (U0-0.30, V0))]:
            for t in (0.22, 0.48, 0.78):
                s.win(seg, t, 1.10, 0.82, 2.95); s.win(seg, t, 1.10, 3.88, 5.90)
        rear8 = ((U1, V0-0.30), (U0, V0-0.30))
        for t in (0.24, 0.76):
            s.win(rear8, t, 1.10, 0.82, 2.95); s.win(rear8, t, 1.10, 3.88, 5.80)
        front8 = ((U0, vf+0.30), (U1, vf+0.30))
        for t in (0.12, 0.90): s.win(front8, t, 1.10, 3.88, 5.90)
        s.win(front8, 0.12, 1.25, 0.52, 3.05, "door")
        # porch: arches solid accent + trim surrounds, pediment, columns
        for t in (0.2, 0.5, 0.8):
            s.win(((U0-0.55, vf+2.08), (U1+0.55, vf+2.08)), t, 2.35, 0.48, 3.28, "arch", mat="accent")
        s.pyramid(cu, vf+2.14, 1.62, 0.62, 3.24, 4.58, mat="trim")
        s.box(U0-0.75, U1+0.75, vf+1.82, vf+2.14, 3.20, 3.52, mat="trim")
        for px in (U0-0.35, -1.55, 3.55, U1+0.35):
            s.column(px, vf+1.92, 0.42, 3.30, 0.17, mat="trim")
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, 'Eave 6.0/ridge 9.2 from Design No.521 story heights+photo; Overture ML 5.09m near eave, flagged.', photo_credit='NRHP nomination Photos PDF (index evidence)')
def write_stage(stage, slug):
    # stage 8: lighter weathered shingle roof (glass is accent, unaffected)
    spec = ModelSpec(REF, NAME, GERS, WALL, [0.47, 0.42, 0.37, 1], ACCENT,
                     TEXTURE, EAVE, TOTAL, SPEC.height_note,
                     photo_credit=SPEC.photo_credit) if stage >= 8 else SPEC
    return write_model(spec, build(stage).B.g, HERE, slug, stage=stage,
                       wall_color_from_stage=6, compact=False,
                       update_bytes=True)

def main():
    if sys.argv[1:] == ["8"]:  # round-8 only; preserve earlier iterations
        print("candidate", write_stage(8, "candidate")); return
    run_uv_stages(REF, NAME, HERE, ANCHOR, U0, U1, V0, V1, write_stage,
                  render_gltf_png, extra_stages=(5,7,8), candidate_stage=8)

if __name__ == "__main__":
    main()
