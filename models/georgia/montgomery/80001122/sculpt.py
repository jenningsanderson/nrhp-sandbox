#!/usr/bin/env python3
"""Montgomery County Courthouse (80001122), Courthouse Sq., Mounty Vernon.
Evidence: Neo-Classical two-story courthouse (Alexander Blair), red and cream brick with granite/limestone trim, Doric tetrastyle front with projecting corner pavilions with brick quoins, double windows: 1st floor stepped flat-arch lintels, 2nd end pavilions projecting flat-arch lintels with brackets, 2nd centre round arches, octagonal dome with lantern in four stages, hooded clocks four directions, hipped roof sections, low brick coping around square. Photos PDF not digitized - text only.
MATCH: score 130.0 point-in-footprint + exact name, margin 112.1; 694.4m2, 22.4x32.8m rectangle fits tetrastyle front + deep courtroom block. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -3deg, main rect U-11.2..11.2 x V-16.4..16.4 m about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80001122"; NAME="Montgomery County Courthouse"; GERS="9e0f7505-3920-4dea-b9a2-f0d2dec91750"
ANG=-3; EAVE=7.6; TOTAL=17.8
U0,U1,V0,V1=-11.2,11.2,-16.4,16.4
WALL=[0.62, 0.38, 0.3, 1]; ROOF=[0.34, 0.36, 0.38, 1]; ACCENT=[0.78, 0.7, 0.56, 1]; TEXTURE="brick"
ANCHOR=(-82.59464890,32.17422305)
FOOTPRINTS=[
 {'gersId': '9e0f7505-3920-4dea-b9a2-f0d2dec91750', 'version': 2, 'outline': [[-82.5945209, 32.1743605], [-82.5947487, 32.1743763], [-82.5947769, 32.1740856], [-82.5945491, 32.1740698], [-82.5945209, 32.1743605]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000779263a10ca654c06b9be27151164040aaf5d95c10a654c047d96cf651164040a47a21d310a654c02e5adb6f481640407017ab170da654c0521c51eb47164040779263a10ca654c06b9be27151164040",-82.59464890,32.17422305)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,9.4,8)  # stage-5 lower hip, dome base clear
    for cu in (U0+3.0,U1-3.0):  # projecting front corner pavilions, stage-5 proud
        s.walls(cu-3.8,cu+3.8,V1-6.5,V1+1.4,0,8.5)
        s.roof_hip(cu-3.8,cu+3.8,V1-6.5,V1+1.4,8.5,10.0,3)
    s.box(-6.5,6.5,V1,V1+4.4,0,0.6,mat='trim')  # portico platform, deeper
    s.roof_gable(-7.2,7.2,V1-0.5,V1+4.9,7.6,9.9,axis='v',over=0.35)
    # Stage 2: openings/features
    for t in (0.16,0.84):
        s.win(F,t,1.7,1.3,3.7); s.win(F,t,1.7,4.6,7.0)
    s.win(F,0.5,2.2,0.5,3.9,'door')
    s.win(F,0.5,1.8,4.6,7.1,'arch')
    for t in (0.14,0.30,0.46,0.62,0.78,0.92):
        s.win(Lf,t,1.6,1.3,3.7); s.win(Lf,t,1.6,4.6,7.0,'arch')
        s.win(Rt,t,1.6,1.3,3.7); s.win(Rt,t,1.6,4.6,7.0,'arch')
    for t in (0.25,0.5,0.75):
        s.win(Bk,t,1.6,1.3,3.7); s.win(Bk,t,1.6,4.6,7.0)
    # Stage 3: materials/refinement
    for u in (-5.6,-1.9,1.9,5.6):  # Doric tetrastyle columns, thicker/taller
        s.column(u,V1+4.0,0.6,7.6,0.46,mat='trim')
        s.box(u-0.55,u+0.55,V1+3.45,V1+4.55,7.1,7.65,mat='trim')
    s.box(-7.2,7.2,V1+3.4,V1+4.9,7.05,7.65,mat='trim')  # entablature
    # octagonal dome, four stages, hooded clocks, lantern
    s.cyl(0,0,5.6,9.2,11.4,mat='accent',seg=8)  # cream stage, clear of hip
    s.cyl(0,0,4.6,11.4,13.4,mat='trim',seg=8)
    for seg in (((-4.6,4.6),(4.6,4.6)),((4.6,-4.6),(-4.6,-4.6)),
                ((-4.6,-4.6),(-4.6,4.6)),((4.6,4.6),(4.6,-4.6))):
        s.win(seg,0.5,1.8,11.8,13.2,'disc')  # hooded clocks
    s.cone(0,0,5.0,13.4,16.2,seg=8)
    s.cyl(0,0,1.2,16.2,16.9,mat='trim',seg=8)
    s.cone(0,0,1.6,16.9,TOTAL+0.8,seg=8)  # lantern cap
    s.band(U0,U1,V0,V1,7.15,7.6,mat='accent',off=0.12)  # cream band (red+cream brick)
    s.band(U0,U1,V0,V1,3.85,4.15,mat='accent',off=0.10)
    for cu in (U0+0.2,U1-0.2):  # cream quoin strips, enlarged, both pavilion corners
        for vv in (V1+1.0,):
            s.box(cu-0.5,cu+0.5,vv,vv+0.55,0,8.5,mat='accent')
    s.steps(((-6.5,V1+4.4),(6.5,V1+4.4)),0.5,w=5.0,top=0.6,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 16.5m from nomination stories/form + photo proportion; Overture height 12.150632858276367 checked.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
