#!/usr/bin/env python3
"""Appleton House No. 13, 2200 Cannon, Helena. Evidence (index): 2.5-story Shingle Style, principal facades south+east, granite foundation/full basement, staggerbutt shingles 2nd/3rd+gables; SW rounded bay, balcony atop corner turret; 3-sided chamfered bays east+west; square 2nd-story dormer above front porch with 3rd-story balcony; three gabled dormers below roof apex; double front doors, art-glass transom, mid-south; engaged porch tucked 9ft under house, roof overhang on two granite columns; three short brick chimneys, west double-stack straddling ridge. Photo: shingle upper, stone ground floor, sweeping roof over porch, corner turret/bay. FOOTPRINT SIMPLIFIED rectangle; bays/porch proud, flagged. South porch eave 4.35, north eave 7.1, ridge 11.3.

REBUILD FROM SCRATCH (tranche B, Lewis & Clark): new bespoke sculpting
script; old pipeline/manual/<ref>.py was read as evidence (docstring)
only, no geometry copied. Evidence below is from the county index
(models/montana/lewis_and_clark/index.yaml) synthesis/photo record.
Stages: 1 massing, 2 openings/features, 3 refinement. Running this
script writes iteration-1/2/3.png (via pipeline/render_gltf_png.py)
and candidate.gltf in this directory. It does NOT touch
models-by-gers/ or index.yaml. No generic generator, no photo textures.
Plan coords x=east, y=north (m); glTF [x, height, -y]. Local frame:
u at -21.8 deg from east, v = u rotated +90 deg. Sculpt origin =
footprint ring vertex-mean = anchor (-112.0694712, 46.6064619) (county index.yaml anchor),
never the NRHP locator point.
"""
import json, math, struct, sys
from pathlib import Path

REF = "82000593"; NAME = "Appleton House No. 13"; GERS = "4be19ac7-b0fa-476a-8d40-9d6b9a27ad06"
ANG = -21.8; EAVE = 7.1; TOTAL = 11.3
WALL = [0.42, 0.34, 0.26, 1]; ROOF = [0.25, 0.22, 0.2, 1]; ACCENT = [0.16, 0.2, 0.24, 1]; TEXTURE = "clapboard"
ANCHOR = (-112.0694712, 46.6064619)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, run_uv_stages
import footprints
FOOTPRINTS=[
 {'gersId':'4be19ac7-b0fa-476a-8d40-9d6b9a27ad06','version':2,
  'outline':[[-112.069544,46.6064357],[-112.0694204,46.6064015],[-112.069362,46.6065013],[-112.0694856,46.6065355],[-112.069544,46.6064357]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
import render_gltf_png

def footprint_pts():
    return footprint_from_wkb("010300000001000000050000008368ad6873045cc03d505daf9f4d474037eb426271045cc0675f79909e4d47407365506d70045cc0a13da8d5a14d4740bfe2ba7372045cc0772e8cf4a24d47408368ad6873045cc03d505daf9f4d4740", -112.0694712, 46.606461939999996)  # embedded footprint+anchor (county index)

PTS = footprint_pts()
T, _th = uv_transform(ANG); _U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
_loc = [(p[0] * _U[0] + p[1] * _U[1], p[0] * _V[0] + p[1] * _V[1]) for p in PTS]
U0, U1 = min(p[0] for p in _loc), max(p[0] for p in _loc)
V0, V1 = min(p[1] for p in _loc), max(p[1] for p in _loc)


def build(stage):
    s = UVSculptor(PTS, T, _th, gable_panel_step=1.4, shed_v_step=0.9); vf = V0  # south front
    s.walls(U0, U1, V0, V1, 0, EAVE)
    s.band(U0, U1, V0, V1, 0, 2.7, mat="trim", off=0.04)  # granite/stone ground floor
    s.cyl(U0+0.55, vf+0.55, 1.75, 0, 7.7, mat="wall", seg=14)  # SW rounded bay/turret
    for cx, sgn in [(U1, 1), (U0, -1)]:  # chamfered east/west bays
        pts = [(cx, 0.2), (cx+sgn*1.05, 1.1), (cx+sgn*1.05, 3.1), (cx, 4.0)]
        s.prism(pts, 0, 6.4)
    s.roof_gable(U0, U1, V0+1.6, V1, EAVE, TOTAL, axis="u", over=0.45)
    if stage >= 5:  # stage-5 roof rework: sweeping slope meets main eave (pitch change at 2nd/3rd beltline), not 8.6 m burying dormers
        s.roof_shed_v(U0-0.4, U1+0.4, vf-1.5, V0+1.6, 4.35, 7.35)
    else:
        s.roof_shed_v(U0-0.4, U1+0.4, vf-1.5, V0+2.4, 4.35, 8.6)  # sweeping south slope over porch
    if stage >= 2:
        front = ((U0, vf), (U1, vf))
        s.win(front, 0.52, 1.7, 0.55, 3.15, "door")
        s.win(front, 0.52, 1.7, 3.3, 3.95)  # art-glass transom
        s.win(front, 0.82, 2.0, 0.8, 3.2)   # plate glass + transom
        s.win(front, 0.82, 2.0, 3.35, 3.95)
        for cu in (0.2, 4.6): s.column(cu, vf-1.25, 0, 4.35, 0.24, mat="trim")  # granite
        s.box(U0, U1, vf-1.5, vf+0.4, 0, 0.5, mat="trim")  # porch deck
        s.steps(front, 0.52, w=2.2, top=0.55, n=3)
        for t in (0.25, 0.52, 0.8):
            s.win(front, t, 0.95, 4.6, 6.7)
        east = ((U1, V0), (U1, V1)); west = ((U0, V1), (U0, V0))
        for seg in (east, west):
            for t in (0.3, 0.55, 0.82):
                s.win(seg, t, 0.9, 1.0, 3.1); s.win(seg, t, 0.9, 4.4, 6.6)
        if stage < 5:  # stage 5 replaces (not duplicates) all dormers below
            s.dormer(1.1, vf+0.9, "S", 5.1, w=1.7, h=1.9, depth=1.5)  # square porch dormer
            for cu in (-2.2, 1.1, 4.4):  # three gabled dormers below apex, south slope
                s.dormer(cu, 2.1, "S", 8.15, w=1.05, h=1.55, depth=1.25)
        rear = ((U1, V1), (U0, V1))
        for t in (0.3, 0.62): s.win(rear, t, 0.9, 4.4, 6.6)
        s.win(rear, 0.46, 1.1, 0.55, 3.0, "door")
    if stage >= 3:
        # stage 7: smaller, roof-toned balcony deck (round-6: oversize pale UFO disc)
        s.cyl(U0+0.55, vf+0.55, 1.62 if stage >= 7 else 1.85, 7.7, 7.88,
              mat="roof" if stage >= 7 else "trim", seg=14)  # turret balcony deck
        s.rail(((U0-1.2, vf-1.15), (U0+2.3, vf-1.15)), 7.88, 8.8, n=11)
        if stage < 5:
            s.box(0.05, 2.15, vf-0.15, vf+0.95, 7.0, 7.18, mat="trim")  # dormer balcony
            s.rail(((0.05, vf-0.15), (2.15, vf-0.15)), 7.18, 8.05)
        s.band(U0, U1, V0, V1, 3.55, 3.78, mat="trim", off=0.07)  # beltlines
        s.band(U0, U1, V0, V1, 6.85, 7.08, mat="trim", off=0.07)
        if stage < 5:
            s.chimney(U0+1.0, 4.4, 9.2, 11.75, 0.85); s.chimney(U0+1.95, 4.4, 9.2, 11.75, 0.85)
            s.chimney(3.4, 4.4, 9.6, 11.9, 0.8); s.chimney(5.3, 5.6, 8.4, 10.9, 0.75)
        s.roof_shed_v(2.6, 5.4, V1, V1+1.5, 3.6, 3.0)  # rear north porch
        for cu in (2.8, 5.2): s.column(cu, V1+1.35, 0, 3.0, 0.1)
    if stage == 4:  # JUDGE largest fix: 3 gabled dormers were buried north of ridge; re-place proud on south slope
        for cu in (-2.2, 1.1, 4.4):
            s.dormer(cu, -1.7, "S", 7.35, w=1.25, h=1.8, depth=1.5)
        s.dormer(1.1, -3.1, "S", 5.0, w=1.9, h=2.0, depth=1.6)  # square porch dormer, proud
        for t in (0.25, 0.52, 0.8):  # south 2nd-story windows under sweeping roof, proud of wall
            s.win(((U0, vf-0.06), (U1, vf-0.06)), t, 0.95, 4.6, 6.7)
    if stage >= 5:  # FIX LOOP stage 5 (JUDGE held: dormers buried, chimneys oversized/tall)
        # Three gabled dormers just below apex: front face downslope with sill at
        # main-roof surface (roof h~8.8 at v=-1.35), cheeks running upslope to
        # near ridge (v~2.0); tall 4'1"x6' windows fully proud of the slope.
        for cu in (-2.2, 1.1, 4.4):
            s.dormer(cu, -1.35, "S", 8.45, w=1.15, h=1.7, depth=2.7)
        # Square 2nd-story porch dormer projecting through sweeping slope,
        # sill at shed-roof surface at its front face, balcony atop it.
        s.dormer(1.1, -4.7, "S", 5.6, w=1.7, h=1.65, depth=2.0)
        s.box(0.15, 2.05, -4.8, -3.9, 7.25, 7.4, mat="trim")  # balcony atop square dormer
        s.rail(((0.15, -4.8), (2.05, -4.8)), 7.4, 8.2)
        # Three SHORT brick chimneys: west double-stack straddling ridge
        # (v~2.0), two single stacks; brick tops only ~0.25 m over local roof,
        # thin cylindrical metal extensions above (nomination wording).
        for cu, cv, top in [(U0+1.0, 2.0, 11.55), (U0+1.62, 2.0, 11.55),
                            (3.4, 2.0, 11.55), (5.3, 3.8, 10.55)]:
            s.box(cu-0.27, cu+0.27, cv-0.27, cv+0.27, top-1.5, top, mat="roof")
            s.box(cu-0.33, cu+0.33, cv-0.33, cv+0.33, top-0.1, top, mat="trim")
            s.column(cu, cv, top, top+0.42, 0.085, mat="accent")
        for t in (0.25, 0.52, 0.8):  # south 2nd-story windows proud, once only
            s.win(((U0, vf-0.06), (U1, vf-0.06)), t, 0.95, 4.6, 6.7)
    if stage >= 6:  # ROUND 6: wall baseColorFactor (write_stage) + visible E/W/turret openings proud
        for seg in [((U1+0.1, V0), (U1+0.1, V1)), ((U0-0.1, V1), (U0-0.1, V0))]:
            for t in (0.3, 0.55, 0.82):
                s.win(seg, t, 0.95, 1.0, 3.1); s.win(seg, t, 0.95, 4.4, 6.6)
        s.win(((U0-1.25, vf-0.6), (U0+0.4, vf-1.35)), 0.5, 0.9, 1.2, 3.2)  # turret bay window
        s.win(((U0-1.25, vf-0.6), (U0+0.4, vf-1.35)), 0.5, 0.9, 4.6, 6.6)
        s.band(U0, U1, V0, V1, 2.62, 2.85, mat="trim", off=0.09)  # stone ground-floor cap
    if stage >= 7:  # ROUND 7 (sculptor, not judge): round-6 S/E facades blank
        # brown, doors/art-glass/granite columns unread, turret windows weak,
        # balcony disc oversize/UFO (deck shrunk/darkened above).
        for h in [3.95 + 0.45*i for i in range(7)]:  # staggerbutt shingle courses
            s.band(U0, U1, V0, V1, h, h+0.07, mat="trim", off=0.12)
        front7 = ((U0, vf-0.16), (U1, vf-0.16))
        s.win(front7, 0.52, 1.85, 0.5, 3.2, "door")            # double doors proud
        s.win(front7, 0.52, 1.85, 3.28, 3.98)                  # art-glass transom
        s.win(front7, 0.82, 2.1, 0.75, 3.95)                   # plate glass + transom
        s.win(front7, 0.25, 1.05, 4.55, 6.75); s.win(front7, 0.8, 1.05, 4.55, 6.75)
        for cu in (0.2, 4.6):  # granite porch columns as square piers + capitals
            s.box(cu-0.30, cu+0.30, vf-1.55, vf-0.95, 0, 4.35, mat="trim")
            s.box(cu-0.42, cu+0.42, vf-1.62, vf-0.88, 3.95, 4.35, mat="accent")
        s.box(U0, U1, vf-1.58, vf-1.12, 4.02, 4.42, mat="trim")  # porch beam
        east7 = ((U1+0.2, V0), (U1+0.2, V1))
        for t in (0.3, 0.55, 0.82):
            s.win(east7, t, 1.05, 0.95, 3.15); s.win(east7, t, 1.05, 4.35, 6.65)
        for seg in [((U0-1.35, vf-0.35), (U0+0.55, vf-1.45)),   # turret S/SW/W
                    ((U0-1.45, vf+0.55), (U0-1.35, vf-0.35)),
                    ((U0+0.55, vf-1.45), (U0+1.75, vf-0.55))]:
            s.win(seg, 0.5, 0.95, 1.15, 3.25); s.win(seg, 0.5, 0.95, 4.55, 6.65)
        s.rail(((U0-1.05, vf-1.0), (U0+2.15, vf-1.0)), 7.88, 8.72, n=10)
    if stage >= 8:  # ROUND 8 (judge r7: strengthen principal-facade
        # door/transom/plate-glass read + porch beam/columns at map scale;
        # facades largely blank brown, porch hierarchy weak)
        # Principal facade: solid glass panels proud, trim stiles/mullions
        front8 = ((U0, vf-0.30), (U1, vf-0.30))
        s.win(front8, 0.52, 2.05, 0.42, 3.28, "door")
        s.win(front8, 0.52, 2.05, 3.34, 4.10)                  # art-glass transom
        s.win(front8, 0.82, 2.35, 0.68, 4.10)                  # plate glass + transom
        s.win(front8, 0.18, 1.25, 0.85, 3.35)
        for t in (0.25, 0.52, 0.80):
            s.win(front8, t, 1.20, 4.50, 6.85)
        # trim surrounds: door frame, transom diamonds, plate mullions
        dc = U0 + 0.52*(U1-U0); pc = U0 + 0.82*(U1-U0)
        for cu in (dc-1.12, dc, dc+1.12):
            s.box(cu-0.09, cu+0.09, vf-0.46, vf-0.28, 0.35, 4.18, mat="trim")
        s.box(dc-1.20, dc+1.20, vf-0.46, vf-0.28, 4.02, 4.24, mat="trim")
        s.box(dc-1.20, dc+1.20, vf-0.46, vf-0.28, 3.22, 3.40, mat="trim")
        for cu in (pc-0.78, pc, pc+0.78):
            s.box(cu-0.08, cu+0.08, vf-0.46, vf-0.28, 0.62, 4.16, mat="trim")
        s.box(pc-1.28, pc+1.28, vf-0.46, vf-0.28, 3.28, 3.46, mat="trim")
        s.box(pc-1.28, pc+1.28, vf-0.46, vf-0.28, 0.55, 0.78, mat="trim")
        # porch hierarchy: deep beam + fascia, granite piers enlarged,
        # capitals/bases, deck edge + steps, sweeping-roof eave trim
        s.box(U0-0.25, U1+0.25, vf-1.85, vf-1.05, 3.92, 4.55, mat="trim")
        s.box(U0-0.25, U1+0.25, vf-1.95, vf-1.75, 4.42, 4.72, mat="accent")
        for cu in (0.2, 4.6):
            s.box(cu-0.42, cu+0.42, vf-1.78, vf-0.88, 0, 4.05, mat="trim")
            s.box(cu-0.56, cu+0.56, vf-1.92, vf-0.74, 3.78, 4.18, mat="accent")
            s.box(cu-0.56, cu+0.56, vf-1.92, vf-0.74, 0, 0.42, mat="accent")
        s.box(U0-0.3, U1+0.3, vf-1.95, vf+0.45, 0, 0.42, mat="trim")
        s.steps(((U0, vf-0.4), (U1, vf-0.4)), 0.52, w=2.8, top=0.45, n=3)
        # facades: stone ground floor solid, shingle courses, corner boards,
        # sash windows proud E/W/turret both floors
        s.band(U0, U1, V0, V1, 0, 2.72, mat="trim", off=0.16)
        for h in [3.85 + 0.45*i for i in range(8)]:
            s.band(U0, U1, V0, V1, h, h+0.09, mat="trim", off=0.17)
        s.band(U0, U1, V0, V1, 2.72, 3.02, mat="accent", off=0.18)
        s.band(U0, U1, V0, V1, 6.82, 7.14, mat="trim", off=0.18)
        for seg in [((U1+0.34, V0), (U1+0.34, V1)), ((U0-0.34, V1), (U0-0.34, V0))]:
            for t in (0.24, 0.50, 0.78):
                s.win(seg, t, 1.20, 0.90, 3.25); s.win(seg, t, 1.20, 4.40, 6.75)
        for seg in [((U0-1.55, vf-0.45), (U0+0.55, vf-1.65)),
                    ((U0-1.68, vf+0.55), (U0-1.55, vf-0.45)),
                    ((U0+0.55, vf-1.65), (U0+1.95, vf-0.65))]:
            s.win(seg, 0.5, 1.10, 1.05, 3.35); s.win(seg, 0.5, 1.10, 4.50, 6.75)
        # roof: ridge cap + eave fascia (lighter roof colour in write_stage)
        s.box(U0-0.5, U1+0.5, 1.82, 2.18, TOTAL-0.08, TOTAL+0.16, mat="trim")
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, 'Porch eave 4.35/north eave 7.1/ridge 11.3 by stories+photo; Overture 6.02m is neither, flagged.', photo_credit='NRHP nomination Photos PDF (index evidence)')
def write_stage(stage, slug):
    # stage 8: lighter weathered shingle roof (glass is accent, unaffected)
    spec = ModelSpec(REF, NAME, GERS, WALL, [0.44, 0.39, 0.34, 1], ACCENT,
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
