#!/usr/bin/env python3
"""Bullard Hotel (88000435), 105 S. Bullard St., Silver City.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1916 two-story brick Commercial Style hotel, flat/shed roof low concrete-capped brick parapets, symmetrical west front, centrally inset entry with balcony above, brick columns/railings loggia, 1916/Bullard lintel (lettering not modelled), decorative/dentil brick courses, segmental-arch side/rear openings, straight front lintels, one-story rear wing (1883 Palace core). Photos 1-2 viewed.
MATCH: Point-in-footprint but chosen footprint is a 136m2 fragment of the long hotel; neighbouring 399/232m2 footprints are adjacent blocks; model at photo scale centred on anchor, flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 30m at 90deg, v depth 12m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88000435"; NAME='Bullard Hotel'; GERS="8d74ce41-169d-48ec-85de-cc1cdab23f59"
ANG=90; EAVE=7.0; TOTAL=7.8; W=30; D=12; CU=0; CV=0
WALL=[0.67, 0.45, 0.37, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.25, 0.22, 0.2, 1]; TEXTURE='brick'
ANCHOR=(-108.27627833, 32.77024423)
FOOTPRINTS=[
 {'gersId': '8d74ce41-169d-48ec-85de-cc1cdab23f59', 'version': 1, 'outline': [[-108.276181, 32.7702583], [-108.2763636, 32.7702755], [-108.2763725, 32.7702763], [-108.2763817, 32.7702075], [-108.2761902, 32.7701895], [-108.276181, 32.7702583]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000006000000b3b112f3ac115bc07dfcefd29762404082f3f3f0af115bc07cb4386398624040e1404816b0115bc023b1ee6998624040a0adde3cb0115bc024d1cb2896624040721ea919ad115bc07e1ccd9195624040b3b112f3ac115bc07dfcefd297624040',-108.27627833,32.77024423)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
W2=W/2; D2=D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.walls(-8,8,-D2-4,-D2,0,3.1)  # rear Palace-core wing, demoted
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,EAVE,TOTAL,mat='roof')  # flat roof/parapet cap
    s.band(U0,U1,V0,V1,EAVE,TOTAL-0.15,mat='wall',off=0.10)
    # Stage 2: openings/features
    for t in (0.056, 0.167, 0.278, 0.389, 0.611, 0.722, 0.833, 0.944): s.win(F,t,1.1,0.9,2.75,'rect')  # centre bay is the loggia, no window
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Lf,t,0.95,0.95,2.65,'rect'); s.win(Rt,t,0.95,0.95,2.65,'rect'); s.win(Bk,t,0.95,0.95,2.65,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.611, 0.722, 0.833, 0.944): s.win(F,t,1.1,4.4,6.25,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Lf,t,0.95,4.45,6.15,'rect'); s.win(Rt,t,0.95,4.45,6.15,'rect'); s.win(Bk,t,0.95,4.45,6.15,'rect')
    s.win(F,0.5,1.6,0.15,2.85,'door')
    # Stage 3: materials/refinement
    # Stage 6: INSET loggia -- brick piers proud of the facade, dark recess
    # set back behind them, larger balcony on brick columns (was a dark slab).
    s.box(-3.4,-2.55,D2-0.1,D2+0.5,0,7.0,mat='wall'); s.box(2.55,3.4,D2-0.1,D2+0.5,0,7.0,mat='wall')  # loggia brick piers
    s.box(-2.55,2.55,D2-0.85,D2-0.6,0,6.4,mat='accent')  # recessed loggia back wall, set in
    s.box(-3.4,3.4,D2-0.1,D2+0.5,6.4,7.0,mat='wall')  # loggia head beam
    s.win(((-2.55,D2-0.6),(2.55,D2-0.6)),0.5,2.6,3.8,6.3,'arch')  # loggia arch in the recess
    s.win(((-2.55,D2-0.6),(2.55,D2-0.6)),0.5,2.2,0.12,3.25,'door')  # inset entry doors
    s.box(-3.4,3.4,D2-0.2,D2+2.0,3.35,3.65,mat='trim')  # larger entry balcony slab
    s.rail(((-3.4,D2+1.92),(3.4,D2+1.92)),3.65,4.62,n=15)
    for u in (-3.0,3.0): s.box(u-0.3,u+0.3,D2+1.35,D2+1.95,0,3.35,mat='wall')  # brick balcony columns
    s.box(-3.3,3.3,D2-0.05,D2+0.35,6.35,6.95,mat='trim')  # 1916/Bullard lintel panel (lettering not modelled)
    s.brackets(((-W2,D2),(W2,D2)),6.55,n=24)  # dentil course, front
    s.band(-W2,W2,-D2,D2,6.55,6.85,mat='trim',off=0.09)  # dentil course
    s.band(-W2,W2,-D2,D2,3.35,3.55,mat='trim',off=0.07)
    s.band(-W2,W2,-D2,D2,6.9,7.12,mat='trim',off=0.1); s.band(-W2,W2,-D2,D2,0.55,0.8,mat='trim',off=0.08)  # decorative brick courses
    for tt in (0.2,0.5,0.8): s.win(((-8,-D2-4),(8,-D2-4)),tt,1.15,0.9,2.6,'arch')  # rear Palace-core wing openings
    s.box(-8.15,8.15,-D2-4.15,-D2+0.1,3.1,3.38,mat='roof')  # rear wing flat roof/parapet
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 7.8m from nomination form, photo proportion and footprint scale; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
