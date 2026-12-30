#!/usr/bin/env python3
"""Bespoke rebuild from scratch: Silver King Ranch (92000114), Roughly 15 mi. NE of Lincoln in Helena NF.
Written 2026-12-29 for tranche A; NOT copied from pipeline/manual/92000114.py
(old script read only as evidence docstring, plus index.yaml evidence and
nomination text/photos fetched sequentially to .cache-nrhp-text/photos).
Silver King Ranch Owen Byrnes Residence only (14 other resources omitted): 2-story peeled square-notched log cornerboards, steep hip capped small gable, central chimney, east shed porch log posts two doors pair windows, enclosed balcony above, west 1-story gabled wing. Photos east/north/SW viewed. Provisional match.
Anchor (sculpt origin, county index.yaml anchor footprint ring vertex-mean):
lon -112.56109408, lat 47.07184976; GERS 344f360a-190b-407f-a11d-aeb76b97be41;
verified=False. Footprint pts below are metres
east/north of that anchor. Stage: 1=massing/roof, 2=+openings/features/
materials, 3=+sculptor refinement. Candidate only: models-by-gers and
index.yaml untouched (judge/coordinator promotes)."""

REF="92000114"; NAME='Silver King Ranch'; GERS="344f360a-190b-407f-a11d-aeb76b97be41"
ANCHOR_LON=-112.56109408; ANCHOR_LAT=47.07184976
PHI=69.8; OFF=(3.51, -8.36)
FOOTPRINT=[[-2.34, 5.58], [-6.18, -4.85], [3.51, -8.36], [7.35, 2.06]]
WALL=[0.42, 0.3, 0.2, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.18, 0.22, 0.24, 1]; TEXTURE="clapboard"
EAVE=5.7; TOTAL=9.5
HEIGHT_NOTE="Eave 5.7, hip top 8.3, gable cap 8.9, chimney 9.5 photo proportion; ML 3.8 rejected. Text 61'9x31'8; footprint main+porch only, wing beyond fp west."

def massing(s):

    s.block(0.0,11.1,2.2,10.31,5.7,("hip",8.3,3.4))             # main log block
    s.roof(3.6,7.5,4.6,8.0,8.3,("gable_u",8.9),over=0.1)        # small gable cap
    s.block(2.2,8.6,10.31,17.6,3.1,("gable_v",5.0))             # west rear wing beyond footprint (text length)
    s.porch(0.0,11.1,0.0,2.2,0.25,3.15,"S",[(0.6,0.35),(3.6,0.35),(7.4,0.35),(10.5,0.35)],mat="wall")  # east shed porch (v<2.2)
    s.block(4.2,7.0,0.9,2.2,5.15,("gable_v",5.85))              # enclosed balcony/sitting room above porch

def openings(s):

    s.door(fS(0.0,11.1,2.2),0.14,1.0,0.25,2.45)
    s.door(fS(0.0,11.1,2.2),0.86,1.0,0.25,2.45)                 # two doors either end east
    s.wins(fS(0.0,11.1,2.2),[0.45,0.57],0.85,1.15,2.6)          # pair just off center
    s.opening(fS(4.2,7.0,0.9),0.5,1.0,3.6,5.0)                  # balcony window
    s.wins(fE(11.1,2.2,10.31),[0.3,0.65],0.9,1.15,2.6)
    s.wins(fE(11.1,2.2,10.31),[0.3,0.65],0.85,3.8,5.2)
    s.wins(fW(0.0,2.2,10.31),[0.3,0.65],0.9,1.15,2.6)
    s.wins(fW(0.0,2.2,10.31),[0.3,0.65],0.85,3.8,5.2)
    s.opening(fN(2.2,8.6,17.6),0.5,0.9,1.1,2.5)                 # wing west 2-over-2
    s.wins(fE(8.6,10.31,17.6),[0.35,0.7],0.85,1.1,2.5)
    s.door(fW(2.2,10.31,17.6),0.4,1.0,0.15,2.35)                # wing south side entrance

def refinement(s):

    s.chimney(5.55,6.3,8.6,9.5,0.75,mat="trim")                  # central chimney above gable peak
    for (cu,cv) in [(0.05,2.25),(11.05,2.25),(0.05,10.26),(11.05,10.26)]:  # cornerboards
        s.box(cu-0.14,cu+0.14,cv-0.14,cv+0.14,0,5.7,"trim")
    s.band(fS(0.0,11.1,2.2),3.05,3.25,mat="trim")
    s.steps(fS(0.0,11.1,0.0),0.14,1.6,0.25,2)


def judge_stage4(s):
    """Independent judge (did not sculpt) stage-4 largest-discrepancy fix.
    Common: wall material gets baseColorFactor=WALL4 with a light pattern
    texture (see main), so brick/bluestone/log/stone colour reads in the
    preview renderer and multiplies correctly in texture viewers; iter-3
    rendered every wall beige. Per-building overlay below."""

    for h in (0.75,1.55,2.35,3.55,4.35,5.15):  # log courses E (south in uv) + sides
        s.box(0.0,11.1,2.02,2.2,h,h+0.13,"accent")
        s.box(-0.18,0.0,2.2,10.31,h,h+0.13,"accent"); s.box(11.1,11.28,2.2,10.31,h,h+0.13,"accent")
    for cu,cv in [(0.05,2.25),(11.05,2.25),(0.05,10.26),(11.05,10.26)]:
        s.box(cu-0.17,cu+0.17,cv-0.17,cv+0.17,0,5.7,"accent")  # cornerboards
    s.box(5.12,5.98,5.87,6.73,8.55,9.62,"accent")  # central chimney emphasis

def sculptor_stage5(s):
    """Round 5 was skipped (footprint-held); kept as no-op so stage numbering
    matches the other Lewis & Clark dirs. Round 6 does the work."""
    pass

def sculptor_stage6(s):
    """Round 6 (sculptor, not judge): footprintFit 2.0 provisional match, west
    wing beyond footprint, 14 other resources omitted (dims for some exist in
    text but no surveyed offsets in evidence; not fabricated at guessed
    positions). Make the residence itself legible: log chinking, corner
    notching, porch/balcony, wing separation."""
    # light chinking lines between dark log courses, all main-block faces
    for h in (0.35,1.15,1.95,2.75,3.15,3.95,4.75,5.35):
        s.box(0.0,11.1,1.98,2.2,h,h+0.11,"trim")
        s.box(-0.22,0.0,2.2,10.31,h,h+0.11,"trim"); s.box(11.1,11.32,2.2,10.31,h,h+0.11,"trim")
        s.box(0.0,11.1,10.31,10.53,h,h+0.11,"trim")
    for h in (0.55,1.35,2.15,2.85):  # wing log courses + chinking
        s.box(2.0,2.2,10.31,17.6,h,h+0.12,"accent"); s.box(8.6,8.8,10.31,17.6,h,h+0.12,"accent")
        s.box(2.2,8.6,17.6,17.82,h,h+0.12,"trim")
    # square-notched corner blocks, alternating projection
    for (cu,cv) in [(0,2.2),(11.1,2.2),(0,10.31),(11.1,10.31)]:
        for i,h in enumerate([x*0.8 for x in range(7)]):
            d=0.34 if i%2==0 else 0.24
            s.box(cu-d,cu+d,cv-d,cv+d,h,h+0.42,"accent" if i%2==0 else "trim")
    # east porch: thick log posts, beam, deck edge, doors/windows framed
    for cu in (0.6,3.6,7.4,10.5):
        x,y=T(cu,0.35); s.B.column(x,y,0.25,3.15,r=0.20,mat="wall")
    s.box(-0.2,11.3,-0.05,0.55,2.95,3.28,"wall"); s.box(-0.2,11.3,-0.25,0.1,0.0,0.32,"trim")
    s.door(fS(0.0,11.1,2.2),0.14,1.15,0.25,2.55); s.door(fS(0.0,11.1,2.2),0.86,1.15,0.25,2.55)
    s.wins(fS(0.0,11.1,2.2),[0.45,0.57],1.0,1.1,2.7)
    # enclosed balcony above porch: trim frame, railing, gable trim
    s.box(4.0,7.2,0.75,1.0,3.35,5.25,"trim"); s.opening(fS(4.2,7.0,0.82),0.5,1.25,3.6,5.05)
    s.box(3.9,7.3,0.55,0.85,5.15,5.42,"accent")
    for cu in [4.3+x*0.45 for x in range(6)]: s.box(cu-0.05,cu+0.05,0.45,0.65,3.3,4.1,"trim")
    s.box(4.05,7.15,0.42,0.68,4.02,4.22,"trim")
    # side windows both stories, framed; eave band; gable-cap trim; chimney cap
    s.wins(fE(11.1,2.2,10.31),[0.3,0.65],1.05,1.1,2.7); s.wins(fE(11.1,2.2,10.31),[0.3,0.65],1.0,3.75,5.3)
    s.wins(fW(0.0,2.2,10.31),[0.3,0.65],1.05,1.1,2.7); s.wins(fW(0.0,2.2,10.31),[0.3,0.65],1.0,3.75,5.3)
    s.band(fS(0.0,11.1,2.2),5.42,5.78,mat="trim",off=0.12)
    s.band(fE(11.1,2.2,10.31),5.42,5.78,mat="trim",off=0.12)
    s.band(fW(0.0,2.2,10.31),5.42,5.78,mat="trim",off=0.12)
    s.box(3.45,7.65,4.45,8.15,8.78,9.02,"trim")
    s.box(5.02,6.08,5.77,6.83,9.45,9.78,"trim")
    # main/wing junction separation + wing eave/door/windows
    s.box(1.95,8.85,10.05,10.55,0.0,3.25,"accent")
    s.band(fE(8.6,10.31,17.6),2.85,3.15,mat="trim",off=0.12)
    s.band(fW(2.2,10.31,17.6),2.85,3.15,mat="trim",off=0.12)
    s.wins(fE(8.6,10.31,17.6),[0.35,0.7],1.0,1.05,2.6); s.door(fW(2.2,10.31,17.6),0.4,1.1,0.15,2.45)

def sculptor_stage7(s):
    """Round 7 (sculptor, not judge): round-6 judge = east doors/window pair
    obscured under porch roof, enclosed balcony a pale slab, wing roof
    hip-like not clearly gabled, chimney/gable cap obscured. Footprint
    (provisional, wing beyond, residence-only complex) unchanged."""
    # balcony: log wall panel over the pale trim slab, dark window, courses
    s.box(4.12,7.08,0.58,0.80,3.38,5.18,"wall")
    for h in (3.85,4.45,5.0): s.box(4.12,7.08,0.50,0.62,h,h+0.10,"trim")
    s.opening(fS(4.2,7.0,0.58),0.5,1.3,3.65,5.05)
    s.box(4.02,7.18,0.52,0.72,5.18,5.40,"accent")
    # east doors + paired windows re-placed proud of wall, under porch
    s.door(fS(0.0,11.1,2.02),0.14,1.2,0.25,2.6); s.door(fS(0.0,11.1,2.02),0.86,1.2,0.25,2.6)
    s.wins(fS(0.0,11.1,2.02),[0.45,0.57],1.05,1.05,2.75)
    for cu in (1.55,9.55): s.box(cu-0.72,cu+0.72,1.90,2.04,2.62,2.82,"trim")  # door lintels
    # wing: explicit gable end + ridge + barge, so it cannot read as hip
    s.tri("wall",[(2.2,17.72,3.05),(8.6,17.72,3.05),(5.4,17.72,5.02)])
    s.opening(fN(2.2,8.6,17.72),0.5,0.95,1.05,2.55)
    s.box(5.28,5.52,10.2,17.85,4.92,5.14,"accent")              # wing ridge cap
    s.quad("trim",[(2.05,17.78,3.0),(5.4,17.78,5.08),(5.4,17.92,5.08),(2.05,17.92,3.0)])
    s.quad("trim",[(8.75,17.78,3.0),(5.4,17.78,5.08),(5.4,17.92,5.08),(8.75,17.92,3.0)])
    # gable cap ends + ridge, chimney taller/wider with cap
    s.tri("trim",[(3.6,4.55,8.28),(3.6,8.05,8.28),(3.6,6.3,8.92)])
    s.tri("trim",[(7.5,8.05,8.28),(7.5,4.55,8.28),(7.5,6.3,8.92)])
    s.box(3.45,7.65,6.16,6.44,8.84,9.02,"accent")
    s.box(5.02,6.08,5.77,6.83,8.5,9.85,"accent"); s.box(4.92,6.18,5.67,6.93,9.72,9.92,"trim")

def sculptor_stage8(s):
    """Round 8 (sculptor, not judge): round-7 judge = east doors/pair
    still obscured under porch, balcony/chimney/gable-cap muddled at
    peak; provisional footprint, wing beyond, residence-only unchanged."""
    # pale trim backing frames so doors/pair read in porch shadow
    for cu in (1.55,9.55):
        s.box(cu-0.85,cu+0.85,1.84,2.00,0.15,2.95,"trim")
        s.door(fS(0.0,11.1,1.84),cu/11.1,1.25,0.25,2.65)
    s.box(4.35,6.75,1.84,2.00,0.95,2.90,"trim")
    s.wins(fS(0.0,11.1,1.84),[0.45,0.57],1.08,1.05,2.78)
    s.box(-0.25,11.35,-0.10,0.60,3.28,3.52,"trim")  # porch beam face, lifted read
    # balcony: trim window frame + side cheeks, separated from hip slope
    s.box(4.95,6.15,0.42,0.60,3.55,5.15,"trim")
    s.opening(fS(4.2,7.0,0.42),0.5,1.05,3.70,5.00)
    for cu in (4.12,7.08): s.box(cu-0.14,cu+0.14,0.45,2.25,3.35,5.35,"trim")
    # gable cap + chimney: ridge/end trim, taller capped stack clear of cap
    s.box(3.40,7.70,6.08,6.52,8.90,9.12,"trim")
    s.box(5.08,6.02,5.83,6.77,8.60,10.05,"accent")
    s.box(4.90,6.20,5.65,6.95,9.92,10.18,"trim")
    # decomposition junction: main|porch line + main|wing line
    s.box(-0.15,11.25,2.08,2.34,0.0,0.55,"trim")
    s.box(1.95,8.85,10.08,10.54,0.0,0.55,"trim")

WALL4=WALL

import argparse, math, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
REPO=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import FaceSculptor, face_transform, face_e, face_w, face_n, face_s, ModelSpec, cli_main
import footprints
FOOTPRINTS=[
 {'gersId':'344f360a-190b-407f-a11d-aeb76b97be41','version':4,
  'outline':[[-112.5611249,47.0719002],[-112.5611756,47.0718059],[-112.5610478,47.0717741],[-112.5609972,47.0718684],[-112.5611249,47.0719002]]},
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
    if stage>=5: sculptor_stage5(s)
    if stage>=6: sculptor_stage6(s)
    if stage>=7: sculptor_stage7(s)
    if stage>=8: sculptor_stage8(s)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, HEIGHT_NOTE, photo_credit='NRHP nomination Photos PDF')
def main():
    cli_main(SPEC, build, HERE, choices=[1,2,3,4,5,6,7,8], description=__doc__,
             texture_from_stage=4, wall_color_from_stage=4,
             wall_color=WALL4, extras_factory=lambda stage: {"held":True,"stage":stage,"overtureBuildingId":GERS,"sculptOriginLonLat":[ANCHOR_LON,ANCHOR_LAT],"complexPartial":True,"stage8":"east doors/paired windows on pale trim backing frames proud under porch, porch beam face; balcony trim window frame+side cheeks; gable-cap ridge trim + taller capped chimney clear of cap; decomposition junction plinths main|porch, main|wing; two-panel iteration-8; held pending judge","footprintDecomposition":{"footprint":"13.5x13.9m provisional low-confidence, main block+porch only","westWing":"beyond footprint per text length 61ft9in total","complex":"Owen Byrnes Residence only, 14 other contributing resources unmodelled, no surveyed offsets in evidence"}}, compact=False, catch_value_error=True, final_stage=8)
if __name__=="__main__": main()
