#!/usr/bin/env python3
"""Garvey, Luella, House (03001510), 589-599 California Ave., Reno.
Evidence read/viewed: Garvey House compound plan open patio, L from street, west wing, SE rear servants wing, small 1-story projection west end of 2-story wing, front south 1-story, north/west 2-story, complex gabled composition roof brick chimney, brick lower/board-and-batten upper, open balcony iron railing, recessed loggia iron panels, French Regency window, divided lights. Photo1 low house behind trees/fence.
MATCH: Top 7778bf61 score35.1 dist4.9m area620m2 score>=34; compound footprint, wings+patio modelled inside, flagged complex.
Frame: u at 0deg from east, u -17..14m, v -12..11m, front +v unless body notes otherwise.
Anchor = footprint ring vertex-mean (-119.81986676000001, 39.520320388), never the NRHP point.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage-5 fix round applied against independent judge HELD verdict (stage-3 mean 2.80); pending independent re-judge. Fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927.
"""
import math, sys
from pathlib import Path
REF="03001510"; NAME='Garvey, Luella, House'; GERS="7778bf61-b621-4e46-a3bf-2bc9d5dd5330"
ANG=0; EAVE=3.6; TOTAL=8.8
U0,U1,V0,V1=-17,14,-12,11
WALL=[0.72, 0.62, 0.5, 1]; ROOF=[0.34, 0.29, 0.25, 1]; ACCENT=[0.35, 0.22, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-119.81986676000001,39.520320388)
FOOTPRINTS=[
 {'gersId': '7778bf61-b621-4e46-a3bf-2bc9d5dd5330', 'version': 4, 'outline': [[-119.8200463, 39.5204042], [-119.8200463, 39.5203792], [-119.8201162, 39.5203792], [-119.8201153, 39.5203112], [-119.8200002, 39.52031], [-119.8200002, 39.5202517], [-119.8199907, 39.5202517], [-119.8199907, 39.5201799], [-119.8198176, 39.5201799], [-119.8198176, 39.5201964], [-119.8197686, 39.5201964], [-119.8197686, 39.5202517], [-119.819744, 39.5202517], [-119.819744, 39.5203056], [-119.8197541, 39.5203056], [-119.8197541, 39.5203255], [-119.8196937, 39.5203255], [-119.8196937, 39.5203978], [-119.8197058, 39.5203978], [-119.8197058, 39.5204191], [-119.8198085, 39.5204191], [-119.8198085, 39.5203756], [-119.8199035, 39.5203756], [-119.8199035, 39.5204151], [-119.8199715, 39.5204042], [-119.8200463, 39.5204042]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000020000001a0000002ced79a37bf45dc0bcd9d59a9cc243402ced79a37bf45dc063c21ec99bc24340de7aa8c87cf45dc063c21ec99bc24340c01ce2c47cf45dc00bdfb18e99c24340a96d1ee27af45dc011e4a08499c24340a96d1ee27af45dc01e98929b97c243408ce145ba7af45dc01e98929b97c243408ce145ba7af45dc0ae44454195c24340da2b3de477f45dc0ae44454195c24340da2b3de477f45dc09cbfaecb95c243406ad2b71677f45dc09cbfaecb95c243406ad2b71677f45dc01e98929b97c24340e7c589af76f45dc01e98929b97c24340e7c589af76f45dc07cf6b75f99c24340c390e6d976f45dc07cf6b75f99c24340c390e6d976f45dc02ee3a6069ac243402f8f90dc75f45dc02ee3a6069ac243402f8f90dc75f45dc086f425659cc24340dbd5500f76f45dc086f425659cc24340dbd5500f76f45dc05c5bd3179dc24340e61e12be77f45dc05c5bd3179dc24340e61e12be77f45dc075d1ebaa9bc243400f98874c79f45dc075d1ebaa9bc243400f98874c79f45dc01b6c45f69cc24340bb09be697af45dc0bcd9d59a9cc243402ced79a37bf45dc0bcd9d59a9cc243400500000015f99a8a79f45dc0c4f06cea97c2434015f99a8a79f45dc0c4a8b57a98c24340d4b0845a78f45dc0c4a8b57a98c24340d4b0845a78f45dc0c4f06cea97c2434015f99a8a79f45dc0c4f06cea97c24340",*ANCHOR)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # south 1-story front wing + west/north 2-story wing + SE rear wing, patio open centre
    s.walls(U0,U1,V1-6.5,V1,0,3.3); s.roof_gable(U0,U1,V1-6.5,V1,3.3,5.15,axis='u',over=.45)  # 1-story south
    s.walls(U0,U0+10,V0,V1,0,6.6); s.roof_gable(U0,U0+10,V0,V1,6.6,8.8,axis='v',over=.45)  # 2-story west/north
    s.walls(4,U1,V0,V0+7,0,3.8); s.roof_gable(4,U1,V0,V0+7,3.8,6.2,axis='u',over=.45)
    s.walls(U0-2.2,U0,V1-5,V1,0,3.2); s.roof_hip(U0-2.2,U0,V1-5,V1,3.2,4.8,1.4,over=.35)
    s.band(U0,U1,V1-6.5,V1,1.85,3.3,mat='trim',off=.05)  # board-and-batten upper, south
    s.band(U0,U0+10,V0,V1,3.55,6.6,mat='trim',off=.05)  # and west wing upper story
    for u in range(-16,14,2): s.box(u-.07,u+.07,V1,V1+.12,1.85,3.3,mat='wall')
    for v in range(-11,11,2): s.box(U0-.12,U0,v-.07,v+.07,3.55,6.6,mat='wall')
    for t in (.10,.20,.30,.70,.80,.90): s.win(F,t,.95,.75,2.95)
    for u in (-3.2,-1.1,1.1,3.2): s.column(u,V1+.55,0,3.05,.13)  # recessed loggia
    s.box(-3.7,3.7,V1+.3,V1+.85,3.05,3.32,mat='trim')
    for u in (-2.15,0,2.15): s.win(F,(u-U0)/(U1-U0),1.45,.15,2.95,'arch')
    s.win(F,.52,1.15,.1,2.85,'door')
    s.walls(10,14,-5,4.5,0,3.6); s.roof_gable(10,14,-5,4.5,3.6,5.6,axis='v',over=.4)
    for t in (.72,.86,.96): s.win(Bk,t,1.15,1.0,2.9)
    for seg in (Lf,Rt):
        s.win(seg,.25,1.15,1.1,2.9); s.win(seg,.25,1.15,4.2,6.0); s.win(seg,.65,1.15,1.1,2.9)
    s.box(U0+10,U0+12.4,V1-8,V1-2,3.5,3.72,mat='trim')  # open balcony
    for v in (V1-7.8,V1-5,V1-2.2): s.column(U0+12.25,v,0,3.5,.11)
    s.rail(((U0+12.32,V1-8),(U0+12.32,V1-2)),3.72,4.68,n=14)
    s.rail(((U0+10,V1-7.92),(U0+12.32,V1-7.92)),3.72,4.68,n=6)
    s.rail(((U0+10,V1-2.08),(U0+12.32,V1-2.08)),3.72,4.68,n=6)
    s.win(((U0+10,V1-8),(U0+10,V1-2)),.5,1.5,3.72,6.15,'door')
    s.chimney(U0+5,-6,7.2,9.7,.8,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 3.6m/total 7.4m from nomination form, photo proportion and Overture height 4.878674507141113.",
 photo_credit="NRHP nomination Photos PDF / substitute source in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",
          extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge (stage-3 HELD mean 2.80)"}))
if __name__=="__main__":
    main()
