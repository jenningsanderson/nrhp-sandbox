#!/usr/bin/env python3
"""Meeker I.O.O.F. Lodge--Valentine Lodge No. 47 (14000060), 400 Main St., Meeker.
Evidence: Two-story red brick rectangular, one-story rear section; two-story portion approx 51x77ft, one-story adds 40ft total 51x117ft; rubble stone/concrete foundation, segmental-arched windows except main facade storefronts, stepped-down flat roof; main facade three bays giant-order brick pilasters, arches to 3/4 height, 2/2 storefront windows, double-entry wood doors middle bay, single door west bay; second floor two windows per bay, corbelling, sandstone sills, dentiled frieze, IOOF sandstone plate (lettering not modelled); east side 5 first/7 second windows, rear section 3 windows. Photos embedded in Text PDF (Photos PDF 1p).
MATCH: REJECT nearest 40m2 shed 205d20ab dist10.9 and 38m2 ML fragment; chosen 432m2 26.5x16.2m dist14.1 score25.9, width matches 51ft, length covers two-story+part rear; assumptive flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 15.5m at 99deg, v depth 26.0m, front facade at +v unless noted in evidence.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="14000060"; NAME="Meeker I.O.O.F. Lodge--Valentine Lodge No. 47"; GERS="e29bab3d-2084-4ec0-ad23-c5691845dc54"
ANG=99; EAVE=8.4; TOTAL=8.9; W=15.5; D=26.0; CX=0; CY=0
WALL=[0.6, 0.29, 0.21, 1]; ROOF=[0.34, 0.33, 0.32, 1]; ACCENT=[0.82, 0.74, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-107.9118065,40.039611)
FOOTPRINTS=[
 {'gersId': 'e29bab3d-2084-4ec0-ad23-c5691845dc54', 'version': 2, 'outline': [[-107.911875, 40.039481], [-107.911687, 40.039505], [-107.911738, 40.039741], [-107.911926, 40.039717], [-107.911875, 40.039481]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008fc2f5285cfa5ac01de8a1b60d0544400e4c6e1459fa5ac0a583f57f0e0544404f2157ea59fa5ac0b9a7ab3b16054440d097defe5cfa5ac0310c5872150544408fc2f5285cfa5ac01de8a1b60d054440",-107.9118065,40.039611)
T,_th=uv_transform(ANG)
X0=CX-W/2; X1=CX+W/2; Y0=CY-D/2; Y1=CY+D/2
F=((X0,Y1),(X1,Y1)); Bk=((X1,Y0),(X0,Y0)); Lf=((X0,Y0),(X0,Y1)); Rt=((X1,Y1),(X1,Y0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(X0,X1,Y0,Y1,0,8.4)
    s.box(X0-0.12,X1+0.12,Y0-0.12,Y1+0.12,8.4,8.68,mat='roof')
    s.band(X0,X1,Y0,Y1,8.05,8.65,mat='wall',off=0.07)
    # Stage 2: openings/features
    for bx in (0.18,0.5,0.82):
        s.win(F,bx,2.6,0.8,3.7,'arch'); s.win(F,bx-0.07,1.05,4.7,7.5,'arch'); s.win(F,bx+0.07,1.05,4.7,7.5,'arch')
    s.win(F,0.5,1.8,0.2,3.5,'door'); s.win(F,0.82,1.3,0.2,3.5,'door')
    for seg in (Lf,Rt):
        for t in (0.14,0.3,0.46,0.62,0.78,0.92): s.win(seg,t,1.05,1.0,3.4,'arch'); s.win(seg,t,1.05,4.7,7.5,'arch')
    for t in (0.3,0.5,0.7): s.win(Bk,t,1.05,1.0,3.4,'arch'); s.win(Bk,t,1.05,4.7,7.5,'arch')
    s.win(Bk,0.5,1.4,0.2,3.2,'door')
    # Stage 3: materials/refinement
    for u in (X0+0.4,CX-W/6,CX+W/6,X1-0.4): s.box(u-0.35,u+0.35,Y1-0.05,Y1+0.3,0,8.4,mat='wall')
    s.band(X0,X1,Y0,Y1,7.7,8.4,mat='trim',off=0.1)
    s.band(X0,X1,Y0,Y1,4.15,4.45,mat='trim',off=0.07)
    s.walls(X0+1,X1-1,Y0-6,Y0,0,3.9); s.box(X0+0.9,X1-0.9,Y0-6.1,Y0+0.1,3.9,4.15,mat='roof')
    for t in (0.25,0.5,0.75): s.win(((X1-1,Y0-6),(X1-1,Y0)),t,1.0,1.0,3.1,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.4m/total 8.9m from nomination form, story count and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF" if "text+photos(in text)"!="none-substitute" else "substitute evidence, see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
