#!/usr/bin/env python3
"""Sculpt Castle Rock Elementry School (84000827), 3rd and Cantril Sts., Castle Rock.
Evidence (text+photos): This structure, built in 1897, is two story, Italian Villa in its style. It consists of a L-shaped main block, with a three-story tower inset in the right angle of the L. Elements featured in its Italianate design are a round arched entrance on the front (west) facade, brackets under the wide bellcast roof eaves as well as the tower which extends above the roof line. All stones are squared with rough-cut faces laid in regular, but sometimes broken, continuous courses. The pointing between the stones have tooled beaded joints. The forward wing of the original two-story building has six identical bays.
MATCH: score 90.0 dist 0.0m area 1257m2 margin 53.8; chosen GERS c0787a1b-3671-454a-8a64-2e2a0df9b15c v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 41.1m at 93.3deg, v depth 30.6m, front facade at +v (street side inference where not documented).
Form: 2-story hip roof, stone; school tower, arched entry. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='84000827'; NAME='Castle Rock Elementry School'; GERS='c0787a1b-3671-454a-8a64-2e2a0df9b15c'
ANG=93.3; EAVE=6.8; TOTAL=16.0; W=41.1; D=30.6
WALL=[0.6, 0.5, 0.4, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stone'
ANCHOR=(-104.85566086875,39.37307443125)
FOOTPRINTS=[{"gersId":'c0787a1b-3671-454a-8a64-2e2a0df9b15c',"version":2,"outline":[[-104.855559, 39.3734053], [-104.8555446, 39.373211], [-104.8558574, 39.3731972], [-104.8558501, 39.3730992], [-104.8558809, 39.3730978], [-104.8558704, 39.3729561], [-104.8558102, 39.3729588], [-104.8558047, 39.3728844], [-104.855671, 39.3728903], [-104.8556728, 39.3729151], [-104.8556194, 39.3729174], [-104.8556328, 39.3730985], [-104.8555005, 39.3731043], [-104.8554942, 39.3730196], [-104.8553886, 39.3730243], [-104.8554173, 39.3734116], [-104.855559, 39.3734053]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000110000001a33897ac1365ac098d3afbecbaf43403e51233ec1365ac0f4c0c760c5af434089c21d5ec6365ac0b97a04edc4af4340d0717f3fc6365ac0f614efb6c1af434059b1aec0c6365ac0d29a30abc1af43405367a494c6365ac0ff2b8606bdaf434053252598c5365ac0b1602c1dbdaf4340d6901381c5365ac023980fadbaaf4340ae484c50c3365ac071bf8ddebaaf4340e904d957c3365ac0a05797aebbaf4340ae34df77c2365ac0ff8de2c1bbaf4340a25813b0c2365ac0e4d70fb1c1af43408c4d2b85c0365ac09d3fb7e1c1af4340bbbabe6ac0365ac02d62331bbfaf4340c297d3afbe365ac0808ea042bfaf4340b0fb3328bf365ac038f988f3cbaf43401a33897ac1365ac098d3afbecbaf4340',-104.85566086875,39.37307443125)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,14.1,over=0.45)
    s.box(-1.6,1.6,D2-3.2,D2,0,EAVE+2.6,mat='wall')  # tower/steeple/cupola per evidence
    s.pyramid(0,D2-1.6,1.85,1.85,EAVE+2.6,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(F,0.056,1.05,0.9,2.8,'arch')
    s.win(Bk,0.056,1.0,0.9,2.8,'arch')
    s.win(F,0.167,1.05,0.9,2.8,'arch')
    s.win(Bk,0.167,1.0,0.9,2.8,'arch')
    s.win(F,0.278,1.05,0.9,2.8,'arch')
    s.win(Bk,0.278,1.0,0.9,2.8,'arch')
    s.win(F,0.389,1.05,0.9,2.8,'arch')
    s.win(Bk,0.389,1.0,0.9,2.8,'arch')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'arch')
    s.win(F,0.611,1.05,0.9,2.8,'arch')
    s.win(Bk,0.611,1.0,0.9,2.8,'arch')
    s.win(F,0.722,1.05,0.9,2.8,'arch')
    s.win(Bk,0.722,1.0,0.9,2.8,'arch')
    s.win(F,0.833,1.05,0.9,2.8,'arch')
    s.win(Bk,0.833,1.0,0.9,2.8,'arch')
    s.win(F,0.944,1.05,0.9,2.8,'arch')
    s.win(Bk,0.944,1.0,0.9,2.8,'arch')
    s.win(Lf,0.056,1.0,0.9,2.8,'arch'); s.win(Rt,0.056,1.0,0.9,2.8,'arch')
    s.win(Lf,0.167,1.0,0.9,2.8,'arch'); s.win(Rt,0.167,1.0,0.9,2.8,'arch')
    s.win(Lf,0.278,1.0,0.9,2.8,'arch'); s.win(Rt,0.278,1.0,0.9,2.8,'arch')
    s.win(Lf,0.389,1.0,0.9,2.8,'arch'); s.win(Rt,0.389,1.0,0.9,2.8,'arch')
    s.win(Lf,0.5,1.0,0.9,2.8,'arch'); s.win(Rt,0.5,1.0,0.9,2.8,'arch')
    s.win(Lf,0.611,1.0,0.9,2.8,'arch'); s.win(Rt,0.611,1.0,0.9,2.8,'arch')
    s.win(Lf,0.722,1.0,0.9,2.8,'arch'); s.win(Rt,0.722,1.0,0.9,2.8,'arch')
    s.win(Lf,0.833,1.0,0.9,2.8,'arch'); s.win(Rt,0.833,1.0,0.9,2.8,'arch')
    s.win(Lf,0.944,1.0,0.9,2.8,'arch'); s.win(Rt,0.944,1.0,0.9,2.8,'arch')
    s.win(F,0.056,1.05,4.05,5.95,'arch')
    s.win(Bk,0.056,1.0,4.05,5.95,'arch')
    s.win(F,0.167,1.05,4.05,5.95,'arch')
    s.win(Bk,0.167,1.0,4.05,5.95,'arch')
    s.win(F,0.278,1.05,4.05,5.95,'arch')
    s.win(Bk,0.278,1.0,4.05,5.95,'arch')
    s.win(F,0.389,1.05,4.05,5.95,'arch')
    s.win(Bk,0.389,1.0,4.05,5.95,'arch')
    s.win(F,0.5,1.05,4.05,5.95,'arch')
    s.win(Bk,0.5,1.0,4.05,5.95,'arch')
    s.win(F,0.611,1.05,4.05,5.95,'arch')
    s.win(Bk,0.611,1.0,4.05,5.95,'arch')
    s.win(F,0.722,1.05,4.05,5.95,'arch')
    s.win(Bk,0.722,1.0,4.05,5.95,'arch')
    s.win(F,0.833,1.05,4.05,5.95,'arch')
    s.win(Bk,0.833,1.0,4.05,5.95,'arch')
    s.win(F,0.944,1.05,4.05,5.95,'arch')
    s.win(Bk,0.944,1.0,4.05,5.95,'arch')
    s.win(Lf,0.056,1.0,4.05,5.95,'arch'); s.win(Rt,0.056,1.0,4.05,5.95,'arch')
    s.win(Lf,0.167,1.0,4.05,5.95,'arch'); s.win(Rt,0.167,1.0,4.05,5.95,'arch')
    s.win(Lf,0.278,1.0,4.05,5.95,'arch'); s.win(Rt,0.278,1.0,4.05,5.95,'arch')
    s.win(Lf,0.389,1.0,4.05,5.95,'arch'); s.win(Rt,0.389,1.0,4.05,5.95,'arch')
    s.win(Lf,0.5,1.0,4.05,5.95,'arch'); s.win(Rt,0.5,1.0,4.05,5.95,'arch')
    s.win(Lf,0.611,1.0,4.05,5.95,'arch'); s.win(Rt,0.611,1.0,4.05,5.95,'arch')
    s.win(Lf,0.722,1.0,4.05,5.95,'arch'); s.win(Rt,0.722,1.0,4.05,5.95,'arch')
    s.win(Lf,0.833,1.0,4.05,5.95,'arch'); s.win(Rt,0.833,1.0,4.05,5.95,'arch')
    s.win(Lf,0.944,1.0,4.05,5.95,'arch'); s.win(Rt,0.944,1.0,4.05,5.95,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.chimney(11.5,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 16.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
