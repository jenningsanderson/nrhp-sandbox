#!/usr/bin/env python3
"""Bespoke rebuild from scratch: Hauser Mansion (79001404), 720 Madison Ave..
Written 2026-12-29 for tranche A; NOT copied from pipeline/manual/79001404.py
(old script read only as evidence docstring, plus index.yaml evidence and
nomination text/photos fetched sequentially to .cache-nrhp-text/photos).
Hauser Mansion: 2-story red brick, steep gable+hip wood-shingle roof attic, raised dressed-granite basement, east entry porch between square SE turret and NE parlor projection, north porch to dining bay, parlor triple, 2nd-floor paired arched, gable group of four, dormers, ornate chimney pots. Single 1977 photo trees obscure; carriage house separate omitted.
Anchor (sculpt origin, county index.yaml anchor footprint ring vertex-mean):
lon -112.04480313809525, lat 46.595174295238095; GERS 2edb67ba-7167-49d5-b21a-ebe6c2cd312f;
verified=True. Footprint pts below are metres
east/north of that anchor. Stage: 1=massing/roof, 2=+openings/features/
materials, 3=+sculptor refinement. Candidate only: models-by-gers and
index.yaml untouched (judge/coordinator promotes)."""

REF="79001404"; NAME='Hauser Mansion'; GERS="2edb67ba-7167-49d5-b21a-ebe6c2cd312f"
ANCHOR_LON=-112.04480313809525; ANCHOR_LAT=46.595174295238095
PHI=0; OFF=(0, 0)
FOOTPRINT=[[-11.21, 3.9], [-11.17, -0.74], [-11.14, -3.45], [-6.59, -3.4], [-6.55, -8.23], [1.14, -8.17], [1.14, -8.89], [7.1, -8.83], [8.75, -9.8], [12.28, -7.05], [12.25, -2.85], [13.66, -2.84], [13.58, 7.98], [5.57, 7.92], [5.56, 9.41], [-1.65, 9.35], [-1.63, 6.98], [-4.82, 6.95], [-4.79, 3.96], [-10.29, 3.91]]
WALL=[0.5, 0.24, 0.18, 1]; ROOF=[0.34, 0.3, 0.26, 1]; ACCENT=[0.2, 0.3, 0.34, 1]; TEXTURE="brick"
EAVE=8.4; TOTAL=13.0
HEIGHT_NOTE='Eave 8.4 (raised granite basement+2 stories), ridge 13.0, turret cap 12.6; no Overture height, inferred labeled.'

def massing(s):

    s.block(-6.6,5.6,-8.2,7.0,8.4,("hip",13.0,4.2))             # main block
    s.block(5.6,13.6,-2.85,7.98,8.4,("gable_u",12.2))           # NE parlor projection, gable to east
    s.block(7.1,13.66,-9.8,-2.85,9.2,("pyramid",12.6))          # square SE turret, steep cap
    s.block(-11.2,-6.6,-3.45,3.95,6.8,("gable_u",9.6))          # west rear wing
    s.foundation(-6.6,13.66,-9.8,7.98,1.5)                  # raised granite basement zone
    s.porch(11.4,13.66,-2.85,1.2,1.5,4.6,"E",[(13.35,-2.4),(13.35,-0.8),(13.35,0.8)])  # entry porch between turret/parlor
    s.porch(5.6,11.0,7.98,9.41,1.5,4.6,"N",[(6.2,9.15),(8.2,9.15),(10.4,9.15)])        # north porch
    s.dormer(0.0,-5.4,(0,-1),1.6,9.3,11.2,depth=1.7)
    s.dormer(-2.0,5.2,(0,1),1.6,9.3,11.2,depth=1.7)

def openings(s):

    s.door(fE(11.4,-2.85,1.2),0.5,1.7,1.5,4.1,double=True)      # paired oak doors + stained transom
    s.wins(fE(13.6,-2.85,7.98),[0.55,0.68,0.81],0.95,1.9,4.6)   # parlor triple, center wider approx
    s.opening(fE(13.6,-2.85,7.98),0.68,1.25,1.9,4.6)
    s.wins(fE(13.6,-2.85,7.98),[0.6,0.76],0.85,5.6,7.9,kind="arch")  # 2nd-floor paired arched
    s.wins(fE(13.66,-9.8,-2.85),[0.35,0.65],0.9,2.0,4.5)
    s.wins(fE(13.66,-9.8,-2.85),[0.35,0.65],0.85,5.6,7.9,kind="arch")
    s.wins(fE(13.6,-2.85,7.98),[0.6,0.68,0.76],0.6,9.4,11.0)    # gable group (tall center pair+flank approx)
    s.wins(fS(-6.6,7.1,-8.2),[0.2,0.45,0.7],0.95,2.0,4.5)
    s.wins(fS(-6.6,7.1,-8.2),[0.2,0.45,0.7],0.9,5.6,7.9,kind="arch")
    s.wins(fN(-6.6,5.6,7.0),[0.25,0.55,0.85],0.95,2.0,4.5)
    s.wins(fN(-6.6,5.6,7.0),[0.25,0.55,0.85],0.9,5.6,7.9,kind="arch")
    s.wins(fW(-11.2,-3.45,3.95),[0.3,0.7],0.9,2.0,4.4)
    s.wins(fE(13.6,-2.85,7.98),[0.55,0.68,0.81],0.8,0.35,1.35)  # basement triple

def refinement(s):

    s.steps(fE(13.66,-2.85,1.2),0.5,2.4,1.5,6)                  # nine steps (6 modeled flights)
    s.chimney(-2.0,-1.0,11.8,14.0,0.95); s.chimney(3.5,3.0,11.8,13.9,0.85)
    s.band(fE(13.6,-2.85,7.98),8.1,8.4); s.band(fE(13.66,-9.8,-2.85),8.9,9.2)
    s.band(fS(-6.6,7.1,-8.2),1.5,1.75)
    s.opening(fS(7.1,13.66,-9.8),0.5,0.9,5.6,7.9,kind="arch")   # turret south arched


def judge_stage4(s):
    """Independent judge (did not sculpt) stage-4 largest-discrepancy fix.
    Common: wall material gets baseColorFactor=WALL4 with a light pattern
    texture (see main), so brick/bluestone/log/stone colour reads in the
    preview renderer and multiplies correctly in texture viewers; iter-3
    rendered every wall beige. Per-building overlay below."""

    # turret eave frame + SE quoins so square turret reads (plain block in iter-3)
    s.box(6.95,13.81,-9.95,-9.65,8.88,9.25,"trim"); s.box(6.95,13.81,-3.0,-2.7,8.88,9.25,"trim")
    s.box(6.95,7.25,-9.8,-2.85,8.88,9.25,"trim"); s.box(13.51,13.81,-9.8,-2.85,8.88,9.25,"trim")
    s.box(13.38,13.72,-9.94,-9.6,1.5,8.9,"trim")
    for cu,cv in [(-2.0,-1.0),(3.5,3.0)]:
        x,y=T(cu,cv); s.B.column(x,y,13.95,14.55,r=0.17,mat="trim")  # ornate chimney pots
    for cv in (-2.4,-0.8,0.8):
        x,y=T(13.35,cv); s.B.column(x,y,1.5,4.6,r=0.14,mat="accent")  # entry porch columns
    s.band(fS(-6.6,13.66,-9.8),1.32,1.56,mat="accent",off=0.09)  # raised granite basement line

def sculptor_stage5(s):
    """Round 5 (sculptor, not judge): verdict return = turret cap /
    entry-porch strengthening + roof-plane separation."""
    s.box(6.85,13.91,-10.05,-9.55,9.05,9.45,"trim")             # turret cap eave frame
    s.box(6.85,13.91,-3.1,-2.6,9.05,9.45,"trim")
    s.box(13.41,13.91,-9.8,-2.85,9.05,9.45,"trim")
    x,y=T(10.38,-6.32); s.B.column(x,y,12.45,13.35,r=0.16,mat="accent")  # turret finial
    for cu,cv in [(7.1,-9.8),(13.66,-9.8),(13.66,-2.85)]:       # turret quoins
        s.box(cu-0.24,cu+0.24,cv-0.24,cv+0.24,1.5,9.05,"trim")
    s.box(11.25,13.85,-3.0,1.35,4.45,4.85,"trim")               # entry porch entablature
    s.tri("wall",[(13.8,-3.0,4.85),(13.8,1.35,4.85),(13.8,-0.82,6.05)])  # porch pediment
    s.quad("roof",[(13.85,-3.0,4.85),(11.2,-3.0,5.35),(11.2,-0.82,6.35),(13.85,-0.82,6.05)])
    s.quad("roof",[(13.85,-0.82,6.05),(11.2,-0.82,6.35),(11.2,1.35,5.35),(13.85,1.35,4.85)])
    for cv in (-2.4,-0.8,0.8):
        x,y=T(13.45,cv); s.B.column(x,y,1.5,4.5,r=0.19,mat="trim")
    s.box(-2.6,1.6,-0.85,-0.35,12.88,13.18,"trim")              # main ridge cap (plane separation)
    s.box(5.45,13.75,2.32,2.82,12.08,12.38,"trim")              # parlor gable ridge cap
    for q in [[(-6.88,-8.48,8.4),(-2.4,-0.6,13.0)],[(-6.88,7.28,8.4),(-2.4,-0.6,13.0)],
              [(5.88,-8.48,8.4),(1.4,-0.6,13.0)],[(5.88,7.28,8.4),(1.4,-0.6,13.0)]]:
        (a,b)=q; s.quad("accent",[(a[0]-0.14,a[1],a[2]),(a[0]+0.14,a[1],a[2]),(b[0]+0.14,b[1],b[2]),(b[0]-0.14,b[1],b[2])])  # hip edges
    s.wins(fS(-6.6,7.1,-8.2),[0.2,0.45,0.7],0.8,0.35,1.3)       # granite basement windows S

WALL4=WALL

import argparse, math, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
REPO=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import FaceSculptor, face_transform, face_e, face_w, face_n, face_s, ModelSpec, cli_main
import footprints
FOOTPRINTS=[
 {'gersId':'2edb67ba-7167-49d5-b21a-ebe6c2cd312f','version':1,
  'outline':[[-112.0449497,46.5952096],[-112.0449491,46.5951676],[-112.0449488,46.5951431],[-112.0448893,46.5951435],[-112.0448888,46.5950998],[-112.0447882,46.5951004],[-112.0447882,46.5950939],[-112.0447103,46.5950944],[-112.0446887,46.5950856],[-112.0446426,46.5951105],[-112.044643,46.5951485],[-112.0446245,46.5951486],[-112.0446256,46.5952465],[-112.0447303,46.5952459],[-112.0447305,46.5952594],[-112.0448247,46.5952589],[-112.0448244,46.5952374],[-112.0448661,46.5952372],[-112.0448657,46.5952101],[-112.0449377,46.5952097],[-112.0449497,46.5952096]]},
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
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, HEIGHT_NOTE, photo_credit='NRHP nomination Photos PDF')
def main():
    cli_main(SPEC, build, HERE, choices=[1,2,3,4,5], description=__doc__,
             texture_from_stage=4, wall_color_from_stage=4,
             wall_color=WALL4, compact=False, catch_value_error=True, final_stage=5)
if __name__=="__main__": main()
