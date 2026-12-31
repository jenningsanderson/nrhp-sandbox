#!/usr/bin/env python3
"""Eagar School (93000624), 174 S. Main St., Eagar.
Evidence: 1930 six-room one-story Prairie/neoclassical school, roughly C-shaped plan, symmetric facade to Main Street (east) with two short end wings projecting toward street, stuccoed brick, vertically proportioned windows in strips of two to four with common sills, pedimented parapets on pilasters framing entries, broad stairs with cheek blocks, recessed windowless panels on wing ends, low-pitched hip roof wide overhangs, exposed rafter tails, diamond asbestos shingles/mission-tile ridges, massive low chimney at south wing, 1951 rear (west) addition in same footprint. Photo viewed.
MATCH: score 19.8, dist 20.2 m, area 1917.3 m2, name 'Eagar Town Hall, Eagar Police Department, Eagar Elementary School' at 174 S. Main St.; footprint merges historic east block + 1951 west addition, historic C-plan modelled at east end where wing projections match outline. Identity high by name/address, footprint merged/complex.
Frame: u width 18.8 m at 0 deg, v depth 26.0 m, centre offset (15.2,0) from footprint anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="93000624"; NAME="Eagar School"; GERS="be506d68-8057-4e4c-bbf8-76f5aa9ba598"
ANG=0; EAVE=4.3; TOTAL=6.3; W=18.8; D=26.0; OU=15.2; OV=0
WALL=[0.86, 0.8, 0.7, 1]; ROOF=[0.45, 0.4, 0.36, 1]; ACCENT=[0.42, 0.3, 0.24, 1]; TEXTURE="stucco"  # stage-5 : darker diamond-shingle roof
ANCHOR=(-109.29227108,34.10787373)
FOOTPRINTS=[
 {'gersId': 'be506d68-8057-4e4c-bbf8-76f5aa9ba598', 'version': 2, 'outline': [[-109.2922079, 34.1080053], [-109.2927201, 34.1080122], [-109.2927215, 34.1079421], [-109.292755, 34.1079426], [-109.2927561, 34.1078848], [-109.2927226, 34.1078844], [-109.2927243, 34.1078014], [-109.2921936, 34.1077943], [-109.2921942, 34.1077672], [-109.2921586, 34.1077667], [-109.29216, 34.1076955], [-109.2920479, 34.107694], [-109.2920467, 34.1077547], [-109.2919509, 34.1077535], [-109.2919494, 34.107831], [-109.2920073, 34.1078318], [-109.2920042, 34.1079895], [-109.2919481, 34.1079887], [-109.2919466, 34.1080657], [-109.2922067, 34.1080692], [-109.2922079, 34.1080053]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000150000008088c388b3525bc0b8a51f1ed30d4140701816edbb525bc0d5480158d30d41408255f5f2bb525bc048aef60bd10d414064af777fbc525bc0306c2810d10d414017cd1484bc525bc025de4b2bcf0d4140357392f7bb525bc0d2dff027cf0d4140a6cfb3febb525bc044bbaf6fcc0d41406f06c94cb3525bc0fd982034cc0d41402d454d4fb3525bc06ecacb50cb0d4140b00ffcb9b2525bc0860c9a4ccb0d4140c24cdbbfb2525bc0933655f7c80d414064d7ace9b0525bc0dbfcbfeac80d4140e759a4e4b0525bc0c23ef0e7ca0d41406be2d352af525bc0c843dfddca0d41408e45894caf525bc05b3ffd67cd0d41405eec623fb0525bc0023cb36ecd0d4140db526232b0525bc0dc679599d20d414047681547af525bc0356bdf92d20d41406bcbca40af525bc0e0a8cb18d50d4140030bbb83b3525bc03ada2736d50d41408088c388b3525bc0b8a51f1ed30d4140",-109.29227108,34.10787373)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((OU-W2,OV+D2),(OU+W2,OV+D2)); Bk=((OU+W2,OV-D2),(OU-W2,OV-D2))
Lf=((OU-W2,OV-D2),(OU-W2,OV+D2)); Rt=((OU+W2,OV+D2),(OU+W2,OV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(OU-W2,OU+W2,OV-D2,OV+D2,0,EAVE)
    s.roof_hip(OU-W2,OU+W2,OV-D2,OV+D2,EAVE,TOTAL,inset=6.0,over=0.65)
    s.walls(OU+W2,OU+W2+5.3,OV+8.2,OV+16.7,0,EAVE)
    s.roof_hip(OU+W2,OU+W2+5.3,OV+8.2,OV+16.7,EAVE,5.9,inset=2.2,over=0.5)
    s.walls(OU+W2,OU+W2+5.3,OV-16.7,OV-8.2,0,EAVE)
    s.roof_hip(OU+W2,OU+W2+5.3,OV-16.7,OV-8.2,EAVE,5.9,inset=2.2,over=0.5)
    # Stage 2: openings/features
    # stage-5: vertically proportioned windows in strips of 2-4 with common
    # sill (was single wide windows); wing ends are recessed WINDOWLESS panels.
    def strip(seg,t,n):
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1])
        for i in range(n):
            s.win(seg,t+(i-(n-1)/2)*0.88/L,0.72,1.25,3.45)
    for t in (0.16,0.32,0.68,0.84): strip(Rt,t,3)
    s.win(Rt,0.5,1.8,0.15,3.2,'door')
    for t in (0.18,0.5,0.82):
        strip(F,t,3); strip(Bk,t,3)
    for v0,v1 in ((8.2,16.7),(-16.7,-8.2)):
        seg=((OU+W2+5.3,OV+v0),(OU+W2+5.3,OV+v1))
        s.win(seg,0.5,3.2,1.1,3.7,mat='trim')   # recessed panel field
        s.win(seg,0.5,2.5,1.45,3.35,mat='wall')  # windowless inner panel
    # Stage 3: materials/refinement
    s.box(OU+W2,OU+W2+0.35,OV-2.1,OV+2.1,EAVE,5.35,mat='trim')
    s.pyramid(OU+W2+0.18,0,0.35,2.5,5.35,5.95,mat='trim')
    s.band(OU-W2,OU+W2,OV-D2,OV+D2,3.95,4.3,mat='trim',off=0.06)
    s.chimney(OU+3.5,OV-10.5,5.0,6.15,1.05)
    s.steps(Rt,0.5,w=3.0,top=0.55,n=3)
    # stage-5: exposed rafter tails under wide eaves
    s.brackets(F,EAVE-0.05,n=14); s.brackets(Bk,EAVE-0.05,n=14); s.brackets(Rt,EAVE-0.05,n=18)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3 m/total 6.3 m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
