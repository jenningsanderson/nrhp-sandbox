#!/usr/bin/env python3
"""Protectworth Tavern (80000322), NH 4A, Springfield.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). 2.5-story late Georgian/early Federal wood-frame clapboard, 5-bay (2-1-2) symmetrical facade, central door with 4-light transom and flared surround, paired 9/6 sash; ridge parallel facade; SE 2-bay gable end with secondary door and two offset 6/6 attic windows; two chimney stacks forward of ridge; NW 1-story garage, gable following main pitch, two 9/6 windows in front. Photo 1 viewed: dark clapboard, steep gable, tall sash.
MATCH: assumptive identity_held: nearest 14.3m, score 25.7, elongated 109.2m2 ML footprint consistent with 5-bay house + NW 1-story garage on NH 4A; no name/address convergence in candidate data, flag identity_held. Rejected 36.6m/152.9m2 and 41.5m/232.9m2 neighbours as farther with no convergence. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 19.6m at -54.0deg, v depth 7.1m (see build() for front side).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000322"; NAME='Protectworth Tavern'; GERS="e7f5a729-2347-405b-a164-df7fd2e15a4f"
ANG=-54.0; EAVE=5.6; TOTAL=9.2; W=19.6; D=7.1
WALL=[0.42, 0.3, 0.24, 1]; ROOF=[0.25, 0.23, 0.22, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="clapboard"
ANCHOR=(-72.03352861666666,43.51062986666667)
FOOTPRINTS=[
 {'gersId': 'e7f5a729-2347-405b-a164-df7fd2e15a4f', 'version': 4, 'outline': [[-72.0334879, 43.5105275], [-72.0334377, 43.5105539], [-72.0335385, 43.5106545], [-72.0335174, 43.5106656], [-72.0335595, 43.5107076], [-72.0336307, 43.5106701], [-72.0334879, 43.5105275]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000f3d36eaa240252c0b51a12f758c1454005fde0d7230252c031ac87d459c145400b2aaa7e250252c012876c205dc1454034362a26250252c09b98897d5dc1454016bebed6250252c0cae8dbdd5ec1454010296101270252c0c44549a35dc14540f3d36eaa240252c0b51a12f758c14540",-72.03352861666666,43.51062986666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-2.0,9.8,-3.55,3.55,0,5.6)  # main 5-bay block, SE (+u)
    s.roof_gable(-2.0,9.8,-3.55,3.55,5.6,9.2,axis='u',over=0.35)
    s.walls(-9.8,-2.0,-3.2,3.2,0,2.9)  # NW garage addition
    s.roof_gable(-9.8,-2.0,-3.2,3.2,2.9,5.4,axis='u',over=0.3)
    F=((9.8,-3.55),(-2.0,-3.55)); Bk=((-2.0,3.55),(9.8,3.55)); SE=((9.8,-3.55),(9.8,3.55)); NW=((-9.8,3.2),(-9.8,-3.2))
    for u in (0.2,1.9,5.9,7.6):  # paired 9/6 flanking centre (u=3.9)
        s.win(F,(9.8-u)/11.8,0.85,1.0,3.1); s.win(F,(9.8-u)/11.8,0.85,3.6,5.3)
    s.win(F,(9.8-3.9)/11.8,1.05,0.15,2.7,'door'); s.win(F,(9.8-3.9)/11.8,1.05,2.75,3.15)
    s.win(F,(9.8-3.9)/11.8,0.85,3.6,5.3)
    for v in (-1.7,1.7):  # SE gable end: 2-bay + offset attic pair
        s.win(SE,(v+3.55)/7.1,0.8,1.0,3.0); s.win(SE,(v+3.55)/7.1,0.8,3.6,5.3)
        s.win(SE,(v*0.62+3.55)/7.1,0.7,6.3,7.8)
    s.win(SE,0.5,0.95,0.15,2.5,'door')
    for t in (0.2,0.4,0.6,0.8): s.win(Bk,t,0.85,1.0,3.1); s.win(Bk,t,0.85,3.6,5.3)
    GF=((-9.8,-3.2),(-2.0,-3.2))  # garage front plane, recessed from main front
    for u in (-7.6,-4.6): s.win(GF,(u+9.8)/7.8,0.85,0.9,2.5)  # garage 9/6 pair on its own front
    s.win(NW,0.5,2.4,0.1,2.4,'door')
    s.chimney(1.2,-0.7,7.5,9.9,0.75,mat='wall'); s.chimney(6.6,-0.7,7.5,9.9,0.75,mat='wall')  # brick stacks forward of ridge
    for cu in (-2.0,9.8):
     for cv in (-3.55,3.55): s.box(cu-0.15,cu+0.15,cv-0.15,cv+0.15,0,5.6,mat='trim')  # corner boards
    for du in (-0.85,0.85): s.box(3.9+du-0.13,3.9+du+0.13,-3.72,-3.52,0.15,3.3,mat='trim')  # flared surround pilasters
    s.box(3.15,4.65,-3.75,-3.55,2.55,3.3,mat='trim')  # flared entrance surround head
    s.band(-2.0,9.8,-3.55,3.55,5.35,5.6,mat='trim',off=0.08)
    s.steps(F,(9.8-3.9)/11.8,w=1.7,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6m/total 9.2m from 2.5-story form + steep gable in Photo 1; Overture height 2.7m rejected as ML fragment height.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
