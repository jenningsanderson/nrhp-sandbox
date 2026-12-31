#!/usr/bin/env python3
"""Pawnee Armory (94000486), Jct. of First and Cleveland Sts., Pawnee.
Evidence read/viewed: 1935-37 WPA Pawnee Armory single-story 149x237ft native rusticated buff sandstone random laid, barrel-roofed drill hall axis parallel First St core + three large flat-roofed extensions north/west/south, rolled asphalt roofs concrete coping, tall narrow multi-paned steel windows elongated openings precast sills, broad pilasters corners fortress-like, south public entrance corbelled lintel flat projecting portal flanked pilasters four windows each side, pediment parapet disguising barrel curve, west extension overhead doors + windows, north portal double doors four windows each side, east drill hall massive two-story projecting piers each end + centre stepped portal overhead door, Art Deco piers/pilasters/triangular parapets. Photo looking NE viewed.
MATCH: score 90.0 point-in-footprint, area 2300.0m2, bbox 70.8x45.3m matches 237x149ft; identity certain.
Frame: u at -87.86deg from east, u -33.51..37.27m, v -23.73..21.62m about footprint ring vertex-mean anchor; never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="94000486"; NAME="Pawnee Armory"; GERS="9e389ddd-e0db-4877-a881-bc79f3cd1890"
ANG=-87.86; EAVE=6.05; TOTAL=9.35; U0=-33.51; U1=37.27; V0=-23.73; V1=21.62; W=U1-U0; D=V1-V0
WALL=[0.65,0.51,0.35,1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="stone"
ANCHOR=(-96.79532608,36.33255307)
FOOTPRINTS=[
 {'gersId': '9e389ddd-e0db-4877-a881-bc79f3cd1890', 'version': 4, 'outline': [[-96.7954906, 36.3324744], [-96.7954129, 36.3324767], [-96.7954008, 36.3322135], [-96.7950804, 36.3322231], [-96.7950888, 36.3324054], [-96.7951102, 36.3324048], [-96.7951226, 36.3326745], [-96.7950905, 36.3326754], [-96.7950991, 36.3328632], [-96.7953589, 36.3328554], [-96.7953522, 36.3327087], [-96.7954717, 36.3327051], [-96.7954701, 36.3326695], [-96.795596, 36.3326657], [-96.7955844, 36.3324154], [-96.795488, 36.3324183], [-96.7954906, 36.3324744]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000a0d16751e93258c0ed6069858e2a42404214820be83258c04c97b4988e2a424095cdc1d8e73258c015e5d2f8852a424033ece698e23258c0e5bc5a49862a42409e5a22bce23258c0c40199428c2a4240d36de415e33258c04784903d8c2a4240dfd3e649e33258c049dbf813952a42400fb743c3e23258c08497851b952a42400fe555e7e23258c05d05e7429b2a424048050429e73258c004a678019b2a42404ef3e90ce73258c01eccdc32962a42402f192202e93258c030dba914962a4240891c6cfbe83258c0377007ea942a424005357c0beb3258c01f0027ca942a42404ccdd4daea3258c0e8d77b968c2a424012178046e93258c0c48bcfae8c2a4240a0d16751e93258c0ed6069858e2a4240",-96.79532608,36.33255307)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-24,24,-13.5,13.5,0,6.7)
    s.roof_gable(-24,24,-13.5,13.5,6.7,9.35,axis='u',over=0.25)
    s.walls(24,U1,-16.5,16.5,0,5.15)
    s.walls(U0,-24,-16.5,16.5,0,5.15)
    s.walls(-13,13,V0,-13.5,0,5.15)
    s.box(24,U1,-16.5,16.5,5.0,5.18,mat='roof')
    s.box(U0,-24,-16.5,16.5,5.0,5.18,mat='roof')
    s.box(-13,13,V0,-13.5,5.0,5.18,mat='roof')
    # Stage 2: openings/features
    segS=((U1,-16.5),(U1,16.5))
    s.win(segS,0.5,1.5,0.12,3.0,'door')
    for t in (0.10,0.20,0.31,0.40,0.60,0.69,0.80,0.90): s.win(segS,t,1.15,1.35,3.85)
    segN=((U0,16.5),(U0,-16.5))
    s.win(segN,0.5,1.9,0.12,3.0,'door')
    for t in (0.10,0.20,0.31,0.40,0.60,0.69,0.80,0.90): s.win(segN,t,1.15,1.35,3.85)
    segW=((-13,V0),(13,V0))
    s.win(segW,0.5,1.25,0.12,2.9,'door')
    for t in (0.10,0.20,0.31,0.40,0.60,0.69,0.80,0.90): s.win(segW,t,1.1,1.35,3.7)
    segE=((-24,13.5),(24,13.5))
    s.win(segE,0.5,3.2,0.05,3.6,'door')
    for t in (0.16,0.32,0.68,0.84): s.win(segE,t,1.15,2.2,4.9)
    # Stage 3: materials/refinement
    s.box(U1-0.55,U1+0.35,-2.4,2.4,0,5.75,mat='wall')
    s.box(U0-0.35,U0+0.55,-2.4,2.4,0,5.75,mat='wall')
    s.box(-2.2,2.2,13.5,14.45,0,6.15,mat='wall')
    for uu in (-23.5,23.5):
        s.box(uu-2.6,uu+2.6,12.6,15.1,0,7.15,mat='wall')
    s.band(24,U1,-16.5,16.5,4.78,5.15,mat='trim',off=0.09)
    s.band(U0,-24,-16.5,16.5,4.78,5.15,mat='trim',off=0.09)
# Stage 5 fix: portals/corner pilasters/tall narrow windows tiny; rusticated sandstone flat pale
    for uu,vv in ((U1,0),(U0,0)):
        s.box(uu-0.85,uu+0.85,-3.2,3.2,0,6.25,mat='wall')
    s.win(((U1+0.86,-3.2),(U1+0.86,3.2)),0.5,2.5,0.1,4.3,'arch')
    s.win(((U0-0.86,3.2),(U0-0.86,-3.2)),0.5,2.5,0.1,4.3,'arch')
    s.box(-3.0,3.0,13.4,15.1,0,6.7,mat='wall')
    s.win(((-3.0,15.11),(3.0,15.11)),0.5,2.6,0.1,4.5,'arch')
    for uu in (-23.5,23.5):
        s.box(uu-3.3,uu+3.3,12.2,15.6,0,7.7,mat='wall')
        s.win(((uu-3.3,15.61),(uu+3.3,15.61)),0.5,1.5,1.6,5.6)
    for seg in (((U1,-16.5),(U1,16.5)),((U0,16.5),(U0,-16.5)),((-13,V0),(13,V0))):
        for t in (0.1,0.2,0.31,0.4,0.6,0.69,0.8,0.9): s.win(seg,t,1.35,1.15,4.35)
    for h in (1.0,2.6,4.2):
        s.band(24,U1,-16.5,16.5,h,h+0.32,mat='accent',off=0.14)
        s.band(U0,-24,-16.5,16.5,h,h+0.32,mat='accent',off=0.14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.05m/total 9.35m from nomination dimensions/storeys + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-0)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
