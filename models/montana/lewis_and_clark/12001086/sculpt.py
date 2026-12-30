#!/usr/bin/env python3
"""Bespoke rebuild from scratch: Huseby, John H,. House (12001086), 511 E. 6th Ave..
Written 2026-12-29 for tranche A; NOT copied from pipeline/manual/12001086.py
(old script read only as evidence docstring, plus index.yaml evidence and
nomination text/photos fetched sequentially to .cache-nrhp-text/photos).
Huseby House TEXT-ONLY (Photos placeholder): 1891 Second Empire 2-story brick stone basement north facade, entry NW porch+balcony, 13-light fixed west of entry, east 3-sided bay basement-2nd under small gable, modified saltbox copper-shingle front steep/shallow rear, brackets/cornices, sparse west/east windows, south sunroom. Footprint L; NW sliver neighbour left empty.
Anchor (sculpt origin, county index.yaml anchor footprint ring vertex-mean):
lon -112.03160685714286, lat 46.58646685714286; GERS 38493b23-4cbe-466b-b57f-6ff81ed6bbc6;
verified=True. Footprint pts below are metres
east/north of that anchor. Stage: 1=massing/roof, 2=+openings/features/
materials, 3=+sculptor refinement. Candidate only: models-by-gers and
index.yaml untouched (judge/coordinator promotes)."""

REF="12001086"; NAME='Huseby, John H,. House'; GERS="38493b23-4cbe-466b-b57f-6ff81ed6bbc6"
ANCHOR_LON=-112.03160685714286; ANCHOR_LAT=46.58646685714286
PHI=0; OFF=(0, 0)
FOOTPRINT=[[-2.38, -4.52], [8.86, -4.52], [8.86, 8.31], [-5.29, 8.31], [-5.29, -1.53], [-2.38, -1.53]]
WALL=[0.5, 0.26, 0.2, 1]; ROOF=[0.45, 0.32, 0.24, 1]; ACCENT=[0.16, 0.24, 0.3, 1]; TEXTURE="brick"
EAVE=6.1; TOTAL=8.62
HEIGHT_NOTE='Eave 6.1/ridge 8.62 two stories+saltbox; ML 3.72 rejected. TEXT-ONLY, no photo.'

def massing(s):

    s.block(-2.38,8.86,-1.53,8.31,6.1,None)                     # main block (NW sliver excluded)
    # modified saltbox: steep short north slope, long shallow south slope, ridge E-W near north
    s.quad("roof",[(-2.66,8.59,6.1),(9.14,8.59,6.1),(9.14,5.6,8.62),(-2.66,5.6,8.62)])   # steep copper front
    s.quad("roof",[(9.14,-1.81,6.1),(-2.66,-1.81,6.1),(-2.66,5.6,8.62),(9.14,5.6,8.62)]) # shallow rear
    s.tri("wall",[(-2.38,-1.53,6.1),(-2.38,8.31,6.1),(-2.38,5.6,8.62)])
    s.tri("wall",[(8.86,8.31,6.1),(8.86,-1.53,6.1),(8.86,5.6,8.62)])
    s.foundation(-2.41,8.89,-1.56,8.34,0.7)                   # stone basement
    # three-sided east bay, basement to 2nd story, small gable
    s.poly_block([(4.6,8.31),(7.6,8.31),(8.3,9.5),(7.6,10.3),(4.6,10.3),(3.9,9.5)],6.1,roof_top=7.3)
    s.porch(-2.38,1.6,8.31,10.1,0.7,3.5,"N",[(-2.1,9.85),(0.2,9.85),(1.35,9.85)])  # entry porch NW
    s.block(-2.38,8.86,-4.52,-1.53,2.9,("flat",))               # south sunroom strip

def openings(s):

    s.door(fN(-2.38,1.6,8.31),0.62,1.15,0.7,3.1)
    s.opening(fN(-2.38,4.6,8.31),0.18,1.5,1.2,3.2)              # 13-light fixed west of entry
    s.door(fN(-2.38,1.6,8.31),0.62,1.0,3.8,6.0)                 # upper balcony door
    s.wins(fN(-2.38,4.6,8.31),[0.18],0.9,4.1,5.9)
    s.opening(fN(4.6,7.6,10.3),0.5,1.4,1.2,3.3,kind="arch")     # bay center leaded transom approx
    s.wins(fN(4.6,7.6,10.3),[0.35,0.65],0.85,4.1,5.9)           # bay paired 1/1
    s.wins(fW(-2.38,-1.53,8.31),[0.35,0.65],0.65,2.2,3.4)       # west only two small stair windows
    s.opening(fE(8.86,-1.53,8.31),0.5,0.65,4.4,5.5)             # east one small mid-2nd
    s.wins(fS(-2.38,8.86,-4.52),[0.2,0.4,0.6,0.8],1.2,0.9,2.6)  # sunroom fenestration inferred

def refinement(s):

    s.box(-2.38,1.6,8.31,10.1,3.5,3.68,"trim")                  # balcony slab over porch
    s.band(fN(-2.38,8.86,8.31),5.85,6.1)                        # bracketed cornice band
    s.chimney(-2.0,3.4,7.6,9.2,0.7); s.chimney(8.45,3.4,7.6,9.2,0.7)  # flush E/W chimneys
    s.steps(fN(-2.38,1.6,10.1),0.62,1.9,0.7,4)


def judge_stage4(s):
    """Independent judge (did not sculpt) stage-4 largest-discrepancy fix.
    Common: wall material gets baseColorFactor=WALL4 with a light pattern
    texture (see main), so brick/bluestone/log/stone colour reads in the
    preview renderer and multiplies correctly in texture viewers; iter-3
    rendered every wall beige. Per-building overlay below."""

    for cu in (-1.8,-0.4,1.0,2.4,3.8,5.2,6.6,8.0):  # bracket row under north cornice
        s.box(cu-0.14,cu+0.14,8.31,8.58,5.5,5.88,"trim")
    s.band(fE(8.86,-1.53,8.31),5.82,6.12); s.band(fW(-2.38,-1.53,8.31),5.82,6.12)
    for cu in (-0.9,1.3,3.5,5.7,7.9): s.box(cu-0.07,cu+0.07,-4.68,-4.5,0.85,2.65,"accent")  # sunroom mullions
    s.box(-2.66,9.14,5.42,5.78,8.52,8.74,"accent")  # saltbox ridge / copper front top line

def sculptor_stage5(s):
    """Round 5 (sculptor, not judge): principal (north) facade was away /
    near-blank in render; strengthen porch+balcony+bay+13-light so the
    documented facade reads from any view. Text-only + NW-sliver footprint
    interpretation remain held/documented."""
    for cu in (-2.1,0.2,1.35):
        x,y=T(cu,9.85); s.B.column(x,y,0.7,3.5,r=0.16,mat="accent")  # porch columns
    s.box(-2.5,1.72,9.72,10.22,3.5,3.78,"trim")                 # balcony entablature
    for cu in [x*0.52-2.25 for x in range(8)]:                  # balcony balusters
        s.box(cu-0.05,cu+0.05,9.98,10.1,3.78,4.55,"trim")
    s.box(-2.5,1.72,9.95,10.13,4.5,4.68,"trim")                 # balcony rail
    s.quad("accent",[(4.6,10.42,1.1),(7.6,10.42,1.1),(7.6,10.42,3.4),(4.6,10.42,3.4)])  # bay glazing N lower
    s.quad("accent",[(4.6,10.42,4.0),(7.6,10.42,4.0),(7.6,10.42,6.0),(4.6,10.42,6.0)])  # bay glazing N upper
    s.quad("accent",[(3.82,9.5,1.1),(4.6,10.42,1.1),(4.6,10.42,3.4),(3.82,9.5,3.4)])      # bay angled W
    s.quad("accent",[(7.6,10.42,1.1),(8.38,9.5,1.1),(8.38,9.5,3.4),(7.6,10.42,3.4)])      # bay angled E
    for cu in (5.35,6.1,6.85): s.box(cu-0.06,cu+0.06,10.36,10.5,1.1,6.0,"trim")  # bay mullions
    s.box(4.45,7.75,10.28,10.55,3.55,3.9,"trim")                # bay belt / segmental arch band
    for cu in (-1.65,-1.15,-0.65,-0.15):                        # 13-light fixed window grid
        s.box(cu-0.05,cu+0.05,8.36,8.5,1.2,3.2,"trim")
    s.box(-1.95,0.15,8.36,8.5,2.12,2.28,"trim")
    for cu in (-1.8,-0.4,1.0,2.4,3.8,5.2,6.6,8.0):              # brackets, larger
        s.box(cu-0.19,cu+0.19,8.31,8.66,5.42,5.92,"accent")
    for h in (6.7,7.35,8.0):                                    # copper-shingle courses, steep front
        v=8.59-(h-6.1)*(2.99/2.52); s.box(-2.7,9.18,v-0.1,v+0.1,h-0.07,h+0.07,"accent")

def sculptor_stage6(s):
    """Round 6: visible S/W elevations per text (west solid brick except one
    small 2nd-story 1/1; stone basement; south sunroom) made legible proud;
    principal north facade verified via opposite-view panel in iteration-6.
    Latest Overture 2026-12-16.0 rechecked: same GERS L footprint 174 m2,
    NW sliver still merged, no split candidate."""
    s.opening(fW(-2.55,-1.53,8.31),0.5,0.65,4.4,5.5)          # west small 2nd 1/1, proud
    s.band(fW(-2.38,-1.53,8.31),0.0,0.72,mat="trim",off=0.09)  # stone basement W
    s.band(fS(-2.38,8.86,-4.52),0.0,0.72,mat="trim",off=0.09)  # stone basement S
    s.box(-2.5,8.98,-4.64,-4.4,2.78,3.02,"trim")               # sunroom cornice
    s.opening(fE(9.03,-1.53,8.31),0.5,0.7,4.35,5.55)           # east small mid-2nd, proud
    for cu in (-0.9,1.3,3.5,5.7,7.9): s.box(cu-0.55,cu+0.55,-4.66,-4.48,2.6,2.78,"trim")  # sunroom lintels

def sculptor_stage7(s):
    """Round 7 (sculptor, not judge): round-6 judge = copper-shingle front
    indistinguishable from brown roof, brackets near-invisible, brick/roof
    merge at map distance; footprint NW-arm interpretation + text-only held
    items unchanged (no split candidate evidenced)."""
    # copper front: segmented patina-accent shingle courses over steep slope
    for i in range(6):
        h0=6.18+i*0.42; v0=8.59-(h0-6.1)*(2.99/2.52); h1=h0+0.34
        v1=8.59-(h1-6.1)*(2.99/2.52)
        for a,b in [(-2.66,0.6),(0.75,4.0),(4.15,6.2),(6.35,9.14)]:
            s.quad("accent",[(a,v0+0.10,h0),(b,v0+0.10,h0),(b,v1+0.10,h1),(a,v1+0.10,h1)])
    s.box(-2.7,9.18,5.38,5.82,8.55,8.80,"trim")                 # ridge cap
    # rear shallow slope coursing so roof separates from brick behind too
    for i,h in enumerate([6.6,7.15,7.7,8.25]):
        v=-1.81+(h-6.1)*(7.41/2.52)
        s.box(-2.66,9.14,v-0.10,v+0.10,h,h+0.11,"accent")
    # brackets: large trim corbels with accent shadow block, N + E/W returns
    for cu in (-1.8,-0.4,1.0,2.4,3.8,5.2,6.6,8.0):
        s.box(cu-0.24,cu+0.24,8.28,8.78,5.28,5.95,"trim")
        s.box(cu-0.13,cu+0.13,8.62,8.86,5.05,5.42,"accent")
    for cv in (0.2,2.2,4.2,6.2):
        s.box(8.82,9.24,cv-0.24,cv+0.24,5.32,5.98,"trim")
        s.box(-2.80,-2.38,cv-0.24,cv+0.24,5.32,5.98,"trim")
    # eave fascia + gable barge trim: brick/roof boundary line all round
    s.box(-2.72,9.20,8.38,8.66,5.88,6.18,"trim")
    s.box(-2.72,9.20,-1.92,-1.64,5.88,6.18,"trim")
    s.quad("trim",[(-2.52,-1.66,6.05),(-2.52,5.6,8.72),(-2.30,5.6,8.72),(-2.30,-1.66,6.05)])
    s.quad("trim",[(9.00,8.44,6.05),(9.00,5.6,8.72),(8.78,5.6,8.72),(8.78,8.44,6.05)])

def sculptor_stage8(s):
    """Round 8 (sculptor, not judge): round-7 judge = copper reads dark
    blue-grey/solar-panel, NW-arm merged-neighbour interpretation
    unverified, text-only. Warm copper overlay in roof material over the
    stage-7 accent courses (accent gaps stay as shadow lines); NW-arm
    decomposition boundary made explicit, arm still left empty -- no
    neighbour fabricated, interpretation evidence kept."""
    for i in range(6):  # warm copper shingle panels, steep north slope
        h0=6.20+i*0.42; v0=8.59-(h0-6.1)*(2.99/2.52); h1=h0+0.30
        v1=8.59-(h1-6.1)*(2.99/2.52)
        for a,b in [(-2.60,0.55),(0.82,3.95),(4.22,6.15),(6.42,9.08)]:
            s.quad("roof",[(a,v0+0.17,h0),(b,v0+0.17,h0),(b,v1+0.17,h1),(a,v1+0.17,h1)])
    s.box(-2.72,9.20,5.36,5.84,8.58,8.84,"roof")  # warm ridge cap over trim
    # decomposition boundary: main block west edge / NW arm left empty
    s.box(-2.62,-2.14,-1.53,8.31,0.0,0.78,"trim")   # main-block plinth W
    s.box(-2.52,-2.24,8.31,10.30,0.0,6.10,"trim")   # porch/bay junction pier
    s.band(fS(-2.38,8.86,-4.52),2.62,2.86,mat="trim",off=0.10)  # sunroom head band

WALL4=WALL

import argparse, math, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
REPO=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import FaceSculptor, face_transform, face_e, face_w, face_n, face_s, ModelSpec, cli_main
import footprints
FOOTPRINTS=[
 {'gersId':'38493b23-4cbe-466b-b57f-6ff81ed6bbc6','version':2,
  'outline':[[-112.031638,46.586426],[-112.031491,46.586426],[-112.031491,46.586542],[-112.031676,46.586542],[-112.031676,46.586453],[-112.031638,46.586453],[-112.031638,46.586426]]},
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
             wall_color=WALL4, extras_factory=lambda stage: {"held":True,"stage":stage,"overtureBuildingId":GERS,"sculptOriginLonLat":[ANCHOR_LON,ANCHOR_LAT],"textOnly":True,"stage8":"warm copper roof-material shingle panels over blue-grey accent courses; NW-arm decomposition boundary plinth/pier, arm left empty (merged-neighbour interpretation unverified, evidence kept); two-panel iteration-8; held pending judge","footprintDecomposition":{"mainBlock":"x[-2.38,8.86] y[-1.53,8.31]","bayPorch":"proud north y[8.31,10.3]","sunroom":"south strip y[-4.52,-1.53]","nwArm":"x[-5.29,-2.38] y[-1.53,8.31] left empty, merged-neighbour interpretation, no split candidate in latest Overture 2026-12-16.0"}}, compact=False, catch_value_error=True, final_stage=8)
if __name__=="__main__": main()
