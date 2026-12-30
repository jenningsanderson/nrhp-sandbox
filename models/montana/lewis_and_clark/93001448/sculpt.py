#!/usr/bin/env python3
"""Bespoke rebuild from scratch: House of the Good Shepherd Historic District (93001448), Area surrounding jct. of 9th Ave. and N. Hoback St..
Written 2026-12-29 for tranche A; NOT copied from pipeline/manual/93001448.py
(old script read only as evidence docstring, plus index.yaml evidence and
nomination text/photos fetched sequentially to .cache-nrhp-text/photos).
House of Good Shepherd CONVENT only (chapel/dormitory/church separate footprints, flagged): 1.5-story brick Second Empire, mansard 2nd story interrupting windows, hipped cap projecting eaves, east central square bay, wrap porches NE/SE corners, relieving arches/rosettes, field-stone foundation, west rear addition. Photos east facade viewed.
Anchor (sculpt origin, county index.yaml anchor footprint ring vertex-mean):
lon -112.026056, lat 46.587530599999994; GERS 2272e46d-b8dc-4efd-9ae8-ed2338888052;
verified=False. Footprint pts below are metres
east/north of that anchor. Stage: 1=massing/roof, 2=+openings/features/
materials, 3=+sculptor refinement. Candidate only: models-by-gers and
index.yaml untouched (judge/coordinator promotes)."""

REF="93001448"; NAME='House of the Good Shepherd Historic District'; GERS="2272e46d-b8dc-4efd-9ae8-ed2338888052"
ANCHOR_LON=-112.026056; ANCHOR_LAT=46.587530599999994
PHI=0; OFF=(0, 0)
FOOTPRINT=[[3.37, 6.01], [-5.05, 6.01], [-5.05, -9.02], [3.37, -9.02]]
WALL=[0.52, 0.28, 0.2, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.15, 0.22, 0.28, 1]; TEXTURE="brick"
EAVE=3.6; TOTAL=7.51
HEIGHT_NOTE='Walls to mansard base 3.6, mansard to 5.9, hipped cap 7.51 (index total; Overture eave 4.82 is mansard zone).'

def massing(s):

    s.block(-5.05,3.37,-9.02,6.01,3.6,("mansard",5.9,1.15))
    s.roof(-3.9,2.22,-7.87,4.86,5.9,("hip",7.51,2.2))           # hipped cap over mansard
    s.foundation(-5.08,3.4,-9.05,6.04,0.5)                    # field-stone foundation
    s.block(3.37,4.95,-2.6,0.6,3.3,("hip",4.1,1.2))             # east central square bay
    s.porch(3.37,5.1,3.4,6.01,0.5,3.15,"E",[(4.85,3.7),(4.85,5.0),(4.85,5.8)])   # NE entry porch
    s.porch(3.37,5.1,-9.02,-6.2,0.5,3.15,"E",[(4.85,-8.7),(4.85,-7.4),(4.85,-6.5)]) # SE side porch
    s.block(-7.2,-5.05,-4.5,1.5,2.9,("flat",))                  # west rear brick addition

def openings(s):

    s.door(fE(3.37,3.4,6.01),0.5,1.15,0.5,2.8)                  # paneled entry, colored-glass border (accent)
    s.wins(fE(4.95,-2.6,0.6),[0.32,0.68],0.9,1.1,2.9,kind="arch")
    s.opening(fS(3.37,4.95,-2.6),0.5,0.85,1.1,2.9,kind="arch")
    s.opening(fN(3.37,4.95,0.6),0.5,0.85,1.1,2.9,kind="arch")
    s.wins(fE(3.37,-9.02,6.01),[0.08,0.28,0.72,0.92],0.9,1.1,2.9,kind="arch")
    s.wins(fE(3.37,-9.02,6.01),[0.12,0.3,0.5,0.7,0.88],0.8,4.0,5.45)  # mansard windows interrupt slope base
    s.wins(fN(-5.05,3.37,6.01),[0.3,0.7],0.9,1.1,2.9,kind="arch")
    s.wins(fS(-5.05,3.37,-9.02),[0.3,0.7],0.9,1.1,2.9,kind="arch")
    s.wins(fW(-5.05,-9.02,6.01),[0.15,0.85],0.85,1.1,2.8)
    s.wins(fW(-7.2,-4.5,1.5),[0.3,0.7],0.85,1.0,2.5)

def refinement(s):

    for t in (0.08,0.28,0.72,0.92):                             # rosettes above window heads
        s.opening(fE(3.37,-9.02,6.01),t,0.34,3.05,3.39,kind="disc",mat="trim")
    s.band(fE(3.37,-9.02,6.01),3.35,3.6); s.band(fN(-5.05,3.37,6.01),3.35,3.6); s.band(fS(-5.05,3.37,-9.02),3.35,3.6)
    s.steps(fE(5.1,3.4,6.01),0.5,1.8,0.5,3)
    s.steps(fE(5.1,-9.02,-6.2),0.5,1.8,0.5,3)
    s.chimney(-1.0,-5.5,6.6,8.1,0.65)


def judge_stage4(s):
    """Independent judge (did not sculpt) stage-4 largest-discrepancy fix.
    Common: wall material gets baseColorFactor=WALL4 with a light pattern
    texture (see main), so brick/bluestone/log/stone colour reads in the
    preview renderer and multiplies correctly in texture viewers; iter-3
    rendered every wall beige. Per-building overlay below."""

    # cornice frame separating mansard from hipped cap (merged steep slab in iter-3)
    s.box(-4.05,2.37,-8.02,-7.72,5.72,6.05,"trim"); s.box(-4.05,2.37,4.71,5.01,5.72,6.05,"trim")
    s.box(-4.05,-3.75,-7.87,4.86,5.72,6.05,"trim"); s.box(2.07,2.37,-7.87,4.86,5.72,6.05,"trim")
    s.band(fW(-5.05,-9.02,6.01),3.35,3.6)
    for cv in (-7.82,-4.81,1.81,4.81): s.box(3.37,3.58,cv-0.14,cv+0.14,2.92,3.38,"trim")  # relieving-arch keystones E

def sculptor_stage5(s):
    """Round 5 (sculptor, not judge): mansard/hipped-cap merged slab +
    invisible rosettes (judge largest discrepancy, residual after stage 4).
    District incompleteness + unverified anchor cannot be fixed inside this
    footprint and remain held/documented in README."""
    for cv in (-7.22,-4.51,-1.5,1.51,4.22):                     # dormers interrupting E mansard
        s.dormer(3.55,cv,(1,0),1.05,3.85,5.75,depth=1.25)
    for cv in (-7.82,-4.81,1.81,4.81):                          # rosettes, now accent + larger
        s.opening(fE(3.37,-9.02,6.01),(cv+9.02)/15.03,0.46,3.02,3.48,kind="disc",mat="accent")
        s.opening(fE(3.37,-9.02,6.01),(cv+9.02)/15.03,1.05,1.05,3.05,kind="arch",mat="accent")
    s.band(fE(3.37,-9.02,6.01),0.0,0.55,mat="accent",off=0.10)  # field-stone foundation E
    s.band(fN(-5.05,3.37,6.01),0.0,0.55,mat="accent",off=0.10)
    s.band(fS(-5.05,3.37,-9.02),0.0,0.55,mat="accent",off=0.10)
    for cv in (3.7,5.0,5.8,-8.7,-7.4,-6.5):                     # porch columns read
        x,y=T(4.85,cv); s.B.column(x,y,0.5,3.15,r=0.15,mat="accent")
    s.box(3.3,5.35,3.3,6.1,3.05,3.32,"trim"); s.box(3.3,5.35,-9.1,-6.1,3.05,3.32,"trim")  # porch entablatures
    s.box(3.3,5.05,-2.75,0.75,3.95,4.22,"trim")                 # east bay cap frame

def sculptor_stage6(s):
    """Round 6 (sculptor, not judge): rejudge = mansard+hip still merge tall;
    convent-only district + unverified anchor remain (no dims/offsets for
    chapel/dormitory/church in evidence, not fabricated). Separate the three
    horizontal zones with protruding shelves so 1.5-story reads."""
    # wide projecting eave at mansard base (wall top) all around
    s.box(-5.45,3.77,-9.42,-8.95,3.42,3.78,"trim"); s.box(-5.45,3.77,5.65,6.41,3.42,3.78,"trim")
    s.box(-5.45,-4.98,-9.42,6.41,3.42,3.78,"trim"); s.box(3.30,3.77,-9.42,6.41,3.42,3.78,"trim")
    # deep cornice shelf between mansard and hipped cap, protruding past both slopes
    s.box(-4.35,2.67,-8.32,-7.55,5.68,6.12,"trim"); s.box(-4.35,2.67,4.45,5.31,5.68,6.12,"trim")
    s.box(-4.35,-3.58,-8.32,5.31,5.68,6.12,"trim"); s.box(1.90,2.67,-8.32,5.31,5.68,6.12,"trim")
    s.box(-4.35,2.67,-8.32,-7.55,5.42,5.70,"accent"); s.box(1.90,2.67,-8.32,5.31,5.42,5.70,"accent")
    # dentil/modillion row under cap cornice, east + south
    for cv in [x*0.75-8.6 for x in range(20)]: s.box(2.35,2.72,cv-0.14,cv+0.14,5.35,5.72,"trim")
    for cu in [x*0.75-4.0 for x in range(9)]: s.box(cu-0.14,cu+0.14,-8.35,-7.98,5.35,5.72,"trim")
    # mansard dormers: bigger cheeks/caps/windows interrupting slope, E + S + N
    for cv in (-7.22,-4.51,-1.5,1.51,4.22):
        s.dormer(3.72,cv,(1,0),1.3,3.78,5.85,depth=1.45)
        s.box(3.55,4.35,cv-0.78,cv+0.78,5.55,5.82,"trim")
    for cu in (-3.4,-0.8,1.6):
        s.dormer(cu,-9.15,(0,-1),1.15,3.78,5.8,depth=1.35)
        s.dormer(cu,6.18,(0,1),1.15,3.78,5.8,depth=1.35)
    # relieving arches/rosettes/keystones enlarged, east + south
    for cv in (-7.82,-4.81,1.81,4.81):
        s.opening(fE(3.37,-9.02,6.01),(cv+9.02)/15.03,1.2,1.0,3.1,kind="arch",mat="accent")
        s.opening(fE(3.37,-9.02,6.01),(cv+9.02)/15.03,0.55,3.05,3.60,kind="disc",mat="trim")
    s.wins(fS(-5.05,3.37,-9.02),[0.3,0.7],1.05,1.0,3.0,kind="arch")
    # field-stone foundation, all sides, with joint strips
    for f in (fE(3.37,-9.02,6.01),fW(-5.05,-9.02,6.01),fN(-5.05,3.37,6.01),fS(-5.05,3.37,-9.02)):
        s.band(f,0.0,0.62,mat="accent",off=0.14)
    for cv in [x*1.1-8.5 for x in range(14)]: s.box(3.42,3.60,cv-0.07,cv+0.07,0.02,0.60,"trim")
    # east bay + porches: caps, columns, balustrades strengthened
    s.box(3.25,5.2,-2.9,0.9,3.25,3.55,"trim")
    s.roof(3.37,4.95,-2.6,0.6,3.55,("hip",4.35,1.2))
    for cv in (3.7,5.0,5.8,-8.7,-7.4,-6.5):
        x,y=T(4.95,cv); s.B.column(x,y,0.5,3.2,r=0.19,mat="trim")
    s.box(3.25,5.45,3.25,6.15,3.12,3.45,"trim"); s.box(3.25,5.45,-9.15,-6.15,3.12,3.45,"trim")
    s.box(5.05,5.25,3.4,6.0,0.95,1.35,"trim"); s.box(5.05,5.25,-9.0,-6.3,0.95,1.35,"trim")
    # west rear addition separated: junction band + own eave
    s.box(-5.35,-4.85,-4.7,1.7,2.75,3.05,"trim"); s.band(fW(-7.2,-4.5,1.5),0.0,0.55,mat="accent",off=0.12)

def sculptor_stage7(s):
    """Round 7 (sculptor, not judge): judge = mansard+hip merge tall,
    dormer caps float as slabs, west addition blank, foundation navy.
    Stage-7 accent = stone grey (foundation); glass overlays use roof mat
    via opening mat override where supported, else accent stone is covered
    by larger roof-mat boxes. District: convent only; chapel/dormitory/
    church have no local anchor candidates (nearest registry anchor 66 m
    NE is another NRHP record, not evidence) -- not fabricated."""
    # Cap rebuilt smaller/higher-inset with projecting trim eave shelf so
    # wall / mansard / cap read as three zones (1.5-story).
    s.box(-4.55,2.87,-8.52,-7.35,5.86,6.30,"trim")
    s.box(-4.55,2.87,4.25,5.51,5.86,6.30,"trim")
    s.box(-4.55,-3.38,-8.52,5.51,5.86,6.30,"trim")
    s.box(1.70,2.87,-8.52,5.51,5.86,6.30,"trim")
    s.roof(-3.55,1.87,-7.52,4.51,6.28,("hip",7.51,2.4),over=0.18)
    s.box(-5.65,3.97,-9.62,-8.75,3.30,3.72,"trim")               # mansard-base eave shelf
    s.box(-5.65,3.97,5.45,6.61,3.30,3.72,"trim")
    s.box(-5.65,-4.78,-9.62,6.61,3.30,3.72,"trim")
    s.box(3.10,3.97,-9.62,6.61,3.30,3.72,"trim")
    # Dormers seated: wall cheeks + roof gable caps covering trim slabs,
    # glass fronts in roof mat.
    for cv in (-7.22,-4.51,-1.5,1.51,4.22):
        s.box(3.30,4.55,cv-0.72,cv+0.72,3.78,5.55,"wall")
        s.roof(3.30,4.55,cv-0.72,cv+0.72,5.55,("gable_u",6.05),over=0.12)
        s.box(4.48,4.66,cv-0.34,cv+0.34,4.05,5.35,"roof")
        s.box(4.48,4.68,cv-0.44,cv+0.44,5.32,5.52,"trim")
    for cu in (-3.4,-0.8,1.6):
        s.box(cu-0.62,cu+0.62,-9.55,-8.55,3.78,5.50,"wall")
        s.roof(cu-0.62,cu+0.62,-9.55,-8.55,5.50,("gable_v",5.98),over=0.12)
        s.box(cu-0.30,cu+0.30,-9.68,-9.50,4.05,5.30,"roof")
        s.box(cu-0.62,cu+0.62,5.55,6.55,3.78,5.50,"wall")
        s.roof(cu-0.62,cu+0.62,5.55,6.55,5.50,("gable_v",5.98),over=0.12)
        s.box(cu-0.30,cu+0.30,6.50,6.68,4.05,5.30,"roof")
    # West rear addition: fenestration, door, flat roof parapet, junction
    s.wins(fW(-7.2,-4.5,1.5),[0.22,0.50,0.78],1.05,0.95,2.65,mat="roof")
    s.door(fW(-7.2,-4.5,1.5),0.50,1.10,0.05,2.50)
    s.wins(fS(-7.2,-5.05,-4.5),[0.5],1.0,0.95,2.65,mat="roof")
    s.wins(fN(-7.2,-5.05,1.5),[0.5],1.0,0.95,2.65,mat="roof")
    s.box(-7.45,-4.80,-4.75,1.75,2.88,3.22,"trim")
    s.box(-7.30,-4.95,-4.60,1.60,3.20,3.38,"roof")
    s.box(-5.45,-4.70,-4.80,1.80,0.0,3.30,"trim")
    # Field-stone foundation (accent=stone grey stage 7) + trim joints
    for f in (fE(3.37,-9.02,6.01),fW(-5.05,-9.02,6.01),fN(-5.05,3.37,6.01),fS(-5.05,3.37,-9.02)):
        s.band(f,0.0,0.70,mat="accent",off=0.20)
    s.band(fW(-7.2,-4.5,1.5),0.0,0.62,mat="accent",off=0.18)
    for cv in [x*1.1-8.5 for x in range(14)]:
        s.box(3.48,3.68,cv-0.08,cv+0.08,0.03,0.68,"trim")
    for cu in [x*1.1-4.6 for x in range(8)]:
        s.box(cu-0.08,cu+0.08,-9.18,-8.98,0.03,0.68,"trim")
    # East facade glass re-glazed roof-mat, arches/rosettes in trim
    for cv in (-7.82,-4.81,1.81,4.81):
        s.opening(fE(3.37,-9.02,6.01),(cv+9.02)/15.03,1.05,1.02,3.02,kind="arch",mat="roof")
        s.opening(fE(3.37,-9.02,6.01),(cv+9.02)/15.03,0.52,3.08,3.60,kind="disc",mat="trim")
    s.wins(fE(4.95,-2.6,0.6),[0.32,0.68],1.0,1.05,2.95,kind="arch",mat="roof")
    s.wins(fS(-5.05,3.37,-9.02),[0.3,0.7],1.05,1.0,3.0,kind="arch",mat="roof")
    s.wins(fN(-5.05,3.37,6.01),[0.3,0.7],1.05,1.0,3.0,kind="arch",mat="roof")
    # Porches/bay: trim columns, entablatures, balustrades, bay hip cap
    for cv in (3.7,5.0,5.8,-8.7,-7.4,-6.5):
        x,y=T(5.02,cv); s.B.column(x,y,0.5,3.25,r=0.21,mat="trim")
    s.box(3.20,5.55,3.18,6.22,3.18,3.55,"trim")
    s.box(3.20,5.55,-9.22,-6.08,3.18,3.55,"trim")
    s.box(5.12,5.34,3.35,6.05,0.92,1.38,"trim")
    s.box(5.12,5.34,-9.05,-6.25,0.92,1.38,"trim")
    s.roof(3.37,4.95,-2.6,0.6,3.62,("hip",4.42,1.2),over=0.14)


def sculptor_stage8(s):
    """Round 8 (sculptor, not judge): round-7 judge = hipped cap
    overscaled flat dark slab, dormers chunky, east fenestration
    sparse/X-glazed, 1.5-story read weak; convent-only district +
    unverified anchor unchanged."""
    # smaller, steeper hipped cap inset over stage-7 cap + trim eave shelf
    s.box(-3.85,2.20,-7.75,4.75,6.42,6.72,"trim")
    s.roof(-3.20,1.55,-7.10,4.10,6.68,("hip",7.85,2.6),over=0.12)
    s.box(-1.15,-0.50,-4.60,1.60,7.78,7.98,"trim")  # cap ridge
    # dormers slimmed: narrow glass + trim frame over chunky fronts
    for cv in (-7.22,-4.51,-1.5,1.51,4.22):
        s.box(4.52,4.72,cv-0.42,cv+0.42,3.95,5.45,"trim")
        s.box(4.60,4.78,cv-0.30,cv+0.30,4.10,5.30,"roof")
        s.box(4.62,4.80,cv-0.05,cv+0.05,4.10,5.30,"trim")  # sash bar
    # east fenestration regular: rect glass + sash bars over X-glazed arches
    for cv in (-7.82,-4.81,1.81,4.81):
        s.box(3.42,3.62,cv-0.42,cv+0.42,1.05,2.95,"roof")
        s.box(3.50,3.66,cv-0.05,cv+0.05,1.05,2.95,"trim")
        s.box(3.50,3.66,cv-0.42,cv+0.42,1.95,2.08,"trim")
    for cv in (-6.3,-3.15,0.0,3.15):  # brick pilasters between bays
        s.box(3.37,3.60,cv-0.16,cv+0.16,0.55,3.35,"wall")
    # decomposition plinths: convent rectangle vs bay/porches/addition
    s.box(3.30,5.05,-2.70,0.70,0.0,0.55,"trim")    # east bay plinth
    s.box(-7.30,-4.95,-4.60,1.60,0.0,0.55,"trim")  # west addition plinth

WALL4=WALL

import argparse, math, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
REPO=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import FaceSculptor, face_transform, face_e, face_w, face_n, face_s, ModelSpec, cli_main
import footprints
FOOTPRINTS=[
 {'gersId':'2272e46d-b8dc-4efd-9ae8-ed2338888052','version':2,
  'outline':[[-112.026012,46.587585],[-112.026122,46.587585],[-112.026122,46.587449],[-112.026012,46.587449],[-112.026012,46.587585]]},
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
    spec = ModelSpec(REF, NAME, GERS, WALL, ROOF, [0.55,0.50,0.44,1], TEXTURE, EAVE, TOTAL, HEIGHT_NOTE, photo_credit='NRHP nomination Photos PDF') if "--stage" in sys.argv and sys.argv[sys.argv.index("--stage")+1] in ("7","8") else SPEC
    cli_main(spec, build, HERE, choices=[1,2,3,4,5,6,7,8], description=__doc__,
             texture_from_stage=4, wall_color_from_stage=4,
             wall_color=WALL4, extras_factory=lambda stage: {"held":True,"stage":stage,"overtureBuildingId":GERS,"sculptOriginLonLat":[ANCHOR_LON,ANCHOR_LAT],"districtPartial":True,"stage8":"hipped cap rebuilt smaller/steeper inset (hip to 7.85 over trim shelf, ridge cap); dormers slimmed with narrow glass+sash bars; east fenestration regular rect glass+sash bars over X-glazed arches, brick pilasters; decomposition plinths bay/west addition; two-panel iteration-8; held pending judge","footprintDecomposition":{"convent":"8.42x15.03m rectangle, anchor verified=False","projections":"east bay + NE/SE porches proud east, west rear addition","district":"convent only of 4 primary buildings; chapel/dormitory/church unmodelled, no candidate anchors in local registry"}}, compact=False, catch_value_error=True, final_stage=8)
if __name__=="__main__": main()
