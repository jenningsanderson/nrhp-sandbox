#!/usr/bin/env python3
"""Bespoke rebuild from scratch: Broadwater, Charles A., House (08000825), 1104 Williams St..
Written 2026-12-29 for tranche A; NOT copied from pipeline/manual/08000825.py
(old script read only as evidence docstring, plus index.yaml evidence and
nomination text/photos fetched sequentially to .cache-nrhp-text/photos).
Broadwater House TEXT-ONLY (Photos placeholder): 2.5-story Shingle Style N-S faces east, steep shingle gable ends N/S, sandstone foundation, novelty siding ground + octagon shingles 2nd flared, central gable vestibule double doors, rounded sandstone bay mansard roof, facade sandstone chimney, dormers conical/gabled, circle stained windows, rear turret conical finial, rear recessed porch. Left/right=south/north inference labeled.
Anchor (sculpt origin, county index.yaml anchor footprint ring vertex-mean):
lon -112.08861240000002, lat 46.6053784; GERS 4a4a2978-94bc-4095-adf1-865b14eef1ae;
verified=False. Footprint pts below are metres
east/north of that anchor. Stage: 1=massing/roof, 2=+openings/features/
materials, 3=+sculptor refinement. Candidate only: models-by-gers and
index.yaml untouched (judge/coordinator promotes)."""

REF="08000825"; NAME='Broadwater, Charles A., House'; GERS="4a4a2978-94bc-4095-adf1-865b14eef1ae"
ANCHOR_LON=-112.08861240000002; ANCHOR_LAT=46.6053784
PHI=0; OFF=(0, 0)
FOOTPRINT=[[2.78, -5.79], [2.78, 8.69], [-4.18, 8.69], [-4.18, -5.79]]
WALL=[0.62, 0.5, 0.38, 1]; ROOF=[0.42, 0.34, 0.26, 1]; ACCENT=[0.3, 0.36, 0.4, 1]; TEXTURE="clapboard"
EAVE=6.1; TOTAL=11.1
HEIGHT_NOTE='Eave 6.1/ridge 10.0/finial 11.1 by 2.5-story proportion; ML 5.44 below eave. TEXT-ONLY no photo; footprint rectangle vs irregular plan flagged.'

def massing(s):

    s.block(-4.18,2.78,-5.79,8.69,6.1,("gable_v",10.0))         # main block, gable ends N/S
    s.foundation(-4.21,2.81,-5.82,8.72,0.65)                  # sandstone foundation/watertable
    s.block(2.78,4.35,0.2,3.0,3.4,("gable_u",4.9))              # central gable vestibule east
    # rounded sandstone bay south-east, mansard cap
    import math as _m
    bay=[(3.4+1.55*_m.cos(_m.radians(a)),-3.6+1.9*_m.sin(_m.radians(a))) for a in range(-90,271,45)]
    s.poly_block(bay,4.6,roof_top=5.9,mat="trim")
    s.dormer(1.6,6.2,(1,0),1.5,6.7,8.9,depth=1.7)               # north facade dormer (conical approx gable)
    s.dormer(-4.9,-1.0,(-1,0),1.6,6.6,8.7,depth=1.6)            # rear turret-side dormer approx
    # rear west turret, conical roof + finial
    tur=[(-5.6+1.45*_m.cos(_m.radians(a)),-3.4+1.45*_m.sin(_m.radians(a))) for a in range(0,360,45)]
    s.poly_block(tur,6.4,roof_top=9.6)
    s.porch(-6.0,-4.18,2.5,8.2,0.5,3.3,"W",[(-5.75,3.0),(-5.75,4.6),(-5.75,6.2),(-5.75,7.8)],mat="trim")  # rear recessed porch

def openings(s):

    s.door(fE(4.35,0.2,3.0),0.5,1.5,0.65,3.0,double=True)       # double paneled doors vestibule
    s.wins(fE(2.78,-5.79,8.69),[0.68,0.85],0.9,1.3,3.3)
    s.wins(fE(2.78,-5.79,8.69),[0.3,0.55,0.8],0.85,4.2,5.8)
    for t in (0.42,0.5,0.58):                                   # 3 circle stained windows central facade
        s.opening(fE(2.78,-5.79,8.69),t,0.42,3.55,3.97,kind="disc")
    s.opening(fE(4.95,-5.5,-1.7),0.5,1.5,1.3,3.6,kind="arch")   # bay bowed fixed approx
    s.opening(fS(-4.18,2.78,-5.79),0.5,1.6,1.2,3.2)             # south picture window
    s.opening(fS(-4.18,2.78,-5.79),0.5,0.8,6.9,8.5)             # south gable casement
    s.opening(fN(-4.18,2.78,8.69),0.5,0.8,6.9,8.5)
    s.wins(fW(-4.18,-5.79,8.69),[0.25,0.5,0.75],0.85,4.2,5.8)
    s.opening(fW(-7.05,-4.85,-1.95),0.5,0.75,3.6,5.2)           # turret 2-light fixed

def refinement(s):

    s.chimney(3.35,-0.9,0,8.6,0.95,mat="trim")                  # freestanding facade sandstone chimney south of vestibule
    s.chimney(-0.7,8.95,0,8.8,0.9,mat="trim")                   # north-elevation chimney
    s.band(fE(2.78,-5.79,8.69),3.3,3.6)                         # wide belt course
    s.band(fE(2.78,-5.79,8.69),5.85,6.1)                        # corniced eaves band
    s.box(-5.75,-5.45,-3.55,-3.25,9.6,11.1,"accent")            # turret finial to total height
    s.steps(fE(4.35,0.2,3.0),0.5,2.0,0.65,4)                    # granite-riser steps


def judge_stage4(s):
    """Independent judge (did not sculpt) stage-4 largest-discrepancy fix.
    Common: wall material gets baseColorFactor=WALL4 with a light pattern
    texture (see main), so brick/bluestone/log/stone colour reads in the
    preview renderer and multiplies correctly in texture viewers; iter-3
    rendered every wall beige. Per-building overlay below."""

    for h in (3.95,4.75,5.55): s.box(2.78,2.94,-5.79,8.69,h,h+0.14,"accent")  # octagon-shingle courses E upper
    s.box(2.78,3.0,-5.79,8.69,3.28,3.55,"trim")  # flared belt course
    for t in (0.42,0.5,0.58): s.opening(fE(2.78,-5.79,8.69),t,0.62,3.45,4.07,kind="disc",mat="trim")  # circle-window rings (above belt)
    s.box(-5.92,-5.28,-3.72,-3.08,9.35,9.72,"trim")  # turret finial collar

def sculptor_stage6(s):
    """Round 6: principal east facade detail proud (vestibule pediment,
    circle windows, sandstone bay/chimney bands, slimmer finial collar);
    east view verified via opposite-view panel in iteration-6.
    FOOTPRINT IMPOSSIBLE in current Overture: latest 2026-12-16.0 rechecked
    2026-12-29, same GERS 4a4a2978 rectangle 101 m2 7.2x14.7 m, no split/
    wider candidate within 19 m; text turret/bay/porch/vestibule cannot fit
    rectangle without falsifying form. Needs OSM/Overture footprint split."""
    s.box(2.78,4.5,0.05,3.15,3.35,3.62,"trim")                  # vestibule pediment band
    for t in (0.42,0.5,0.58): s.opening(fE(3.02,-5.79,8.69),t,0.55,3.5,4.02,kind="disc",mat="accent")
    for h in (1.2,2.6,4.0): s.box(3.55,5.05,-5.35,-1.85,h,h+0.18,"trim")  # sandstone bay bands
    for h in (2.2,4.6,7.0): s.box(2.82,3.88,-1.43,-0.37,h,h+0.2,"accent") # chimney bands
    s.box(-5.82,-5.38,-3.62,-3.18,9.55,9.9,"trim")              # finial collar (slims spike read)
    s.opening(fS(-4.18,2.78,-5.95),0.5,1.7,1.15,3.25)           # south picture, proud

def sculptor_stage7(s):
    """Round 7 (sculptor, not judge): round-6 judge = walls/roof/shingle/
    sandstone all one brown, circle windows + bay glazing barely read, east
    principal facade largely blank; footprint-impossible + text-only held
    items unchanged (rectangle cannot fit text form)."""
    # east facade: siding courses ground, shingle courses upper, belt divide
    for h in (1.05,1.75,2.45,3.05): s.box(2.80,2.98,-5.79,8.69,h,h+0.11,"trim")
    for h in (4.15,4.85,5.5): s.box(2.80,2.98,-5.79,8.69,h,h+0.13,"accent")
    s.box(2.78,3.04,-5.79,8.69,3.30,3.62,"trim")
    s.wins(fE(3.0,-5.79,8.69),[0.12,0.68,0.85],1.05,1.25,3.15)
    s.wins(fE(3.0,-5.79,8.69),[0.14,0.3,0.72,0.88],1.0,4.15,5.85)
    # circle stained windows: larger accent discs, trim rings, proud
    for t in (0.42,0.5,0.58):
        s.opening(fE(3.06,-5.79,8.69),t,0.78,3.38,4.16,kind="disc",mat="trim")
        s.opening(fE(3.14,-5.79,8.69),t,0.60,3.47,4.07,kind="disc",mat="accent")
    # vestibule: pediment triangle, double door + transom proud, corner trim
    s.tri("trim",[(4.48,0.05,3.55),(4.48,3.15,3.55),(4.48,1.6,4.95)])
    s.door(fE(4.52,0.2,3.0),0.5,1.65,0.6,3.05,double=True)
    for cv in (0.2,3.0): s.box(4.18,4.52,cv-0.16,cv+0.16,0.6,3.55,"trim")
    # sandstone bay glazing: accent arch panels E + angled faces, trim bands
    s.opening(fE(5.02,-5.5,-1.7),0.5,1.7,1.2,3.75,kind="arch")
    s.quad("accent",[(4.55,-5.42,1.2),(5.02,-4.55,1.2),(5.02,-4.55,3.6),(4.55,-5.42,3.6)])
    s.quad("accent",[(5.02,-2.65,1.2),(4.55,-1.78,1.2),(4.55,-1.78,3.6),(5.02,-2.65,3.6)])
    # roof shingle coursing east slope + ridge, gable casements proud
    for i,h in enumerate([6.7,7.5,8.3,9.1]):
        u=2.95-(h-6.1)*(3.48/3.9)
        s.box(u-0.10,u+0.10,-6.05,8.95,h,h+0.12,"accent")
    s.box(-0.86,-0.54,-6.05,8.95,9.92,10.14,"trim")
    s.opening(fS(-4.18,2.78,-5.98),0.5,0.95,6.85,8.55)
    s.opening(fN(-4.18,2.78,8.88),0.5,0.95,6.85,8.55)
    s.wins(fW(-4.36,-5.79,8.69),[0.25,0.5,0.75],1.0,4.15,5.85)

def sculptor_stage8(s):
    """Round 8 (sculptor, not judge): round-7 judge = wall/roof near-
    identical browns, one brown mass, circle windows/bay glazing do not
    read, opposite facade near-blank; footprint-impossible rectangle +
    text-only unchanged. Stage-8 palette separates in main(): pale
    shingle wall, dark roof, teal stained-glass accent, pale sandstone
    trim (bay/chimneys/foundation)."""
    for t in (0.42,0.5,0.58):  # circle stained windows, teal discs proud
        s.opening(fE(3.22,-5.79,8.69),t,0.86,3.34,4.20,kind="disc",mat="trim")
        s.opening(fE(3.30,-5.79,8.69),t,0.68,3.43,4.11,kind="disc",mat="accent")
    s.opening(fE(5.10,-5.5,-1.7),0.5,1.8,1.15,3.80,kind="arch",mat="accent")  # bay glazing
    # opposite (west/rear) facade: ground windows + porch detail, not blank
    s.wins(fW(-4.36,-5.79,8.69),[0.18,0.42,0.68,0.88],1.0,1.25,3.15,mat="accent")
    s.band(fW(-4.18,-5.79,8.69),3.30,3.62,mat="trim",off=0.10)
    s.band(fW(-4.18,-5.79,8.69),0.0,0.70,mat="trim",off=0.10)  # sandstone foundation W
    for cv in (3.0,4.6,6.2,7.8):  # rear porch columns proud
        x,y=T(-5.85,cv); s.B.column(x,y,0.5,3.3,r=0.15,mat="trim")
    s.box(-6.05,-4.05,2.35,8.35,3.28,3.55,"trim")  # rear porch entablature
    # decomposition plinths: rectangle main vs text projections outside it
    s.box(2.70,4.45,0.05,3.15,0.0,0.55,"trim")     # vestibule plinth E
    s.box(-7.15,-4.05,-5.0,-1.8,0.0,0.55,"trim")   # turret plinth W

WALL4=[0.45,0.36,0.28,1]

import argparse, math, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
REPO=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import FaceSculptor, face_transform, face_e, face_w, face_n, face_s, ModelSpec, cli_main
import footprints
FOOTPRINTS=[
 {'gersId':'4a4a2978-94bc-4095-adf1-865b14eef1ae','version':2,
  'outline':[[-112.088576,46.605326],[-112.088576,46.605457],[-112.088667,46.605457],[-112.088667,46.605326],[-112.088576,46.605326]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, plain_texture
import build_nrhp_models as bm

# faces: (a_uv, b_uv, outward_uv)
fE, fW, fN, fS = face_e, face_w, face_n, face_s
T, P3 = face_transform(PHI, OFF)


def build(stage):
    s=FaceSculptor(stage, FOOTPRINT, PHI, OFF)
    massing(s)
    if stage>=2: openings(s)
    if stage>=3: refinement(s)
    if stage>=4: judge_stage4(s)
    if stage>=6: sculptor_stage6(s)
    if stage>=7: sculptor_stage7(s)
    if stage>=8: sculptor_stage8(s)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, HEIGHT_NOTE, photo_credit='NRHP nomination Photos PDF')
def main():
    spec8 = ModelSpec(REF, NAME, GERS, [0.72,0.58,0.42,1], [0.28,0.24,0.20,1], [0.20,0.32,0.38,1], TEXTURE, EAVE, TOTAL, HEIGHT_NOTE, photo_credit='NRHP nomination Photos PDF')
    cli_main(spec8 if "--stage" in sys.argv and sys.argv[sys.argv.index("--stage")+1]=="8" else SPEC, build, HERE, choices=[1,2,3,4,6,7,8], description=__doc__,
             texture_from_stage=4, wall_color_from_stage=4,
             wall_color=[0.72,0.58,0.42,1] if "--stage" in sys.argv and sys.argv[sys.argv.index("--stage")+1]=="8" else WALL4, extras_factory=lambda stage: {"held":True,"stage":stage,"overtureBuildingId":GERS,"sculptOriginLonLat":[ANCHOR_LON,ANCHOR_LAT],"textOnly":True,"footprintImpossible":True,"stage8":"palette separated stage8 (pale shingle wall/dark roof/teal stained glass/pale sandstone trim); circle windows + bay glazing teal proud; west/rear facade fenestrated + porch columns/entablature; decomposition plinths vestibule/turret; two-panel iteration-8; held pending judge","footprintDecomposition":{"overtureRectangle":"101m2 7.0x14.5m main block only, anchor verified=False","projectionsOutsideRectangle":"east vestibule, SE rounded bay, west turret + rear porch per Section 7 text","evidence":"latest Overture 2026-12-16.0 rechecked round 6: same rectangle, nearest other footprint 19.4m, no split/wider candidate; form not shrunk to fit"}}, compact=False, catch_value_error=True, final_stage=8)
if __name__=="__main__": main()
