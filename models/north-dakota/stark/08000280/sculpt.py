#!/usr/bin/env python3
"""Elks Club and Store Building, Dickinson Lodge #1137 (1913), 103 1st Ave W. Section 7 read (Photos not digitized): 3-story flat-roof brick block, buff Dickinson brick primary east+south facades, limestone sill course 2nd story, modillioned galvanized cornice above 3rd, quoins corners/intermediate south, 2nd-story flat-arch limestone lintels keystones, 3rd taller round-arched recessed panels continuous sill, diamond limestone accents, lodge entry east facade north end recessed brick pilasters+limestone columns, storefronts east+south ground, south upper windows 3+7+3 divisions. Match: assumptive: nearest 10.8m score 29.2 (<34); 30.4x15.2m block at 103 1st Ave W, held. Anchor=footprint ring vertex-mean. Frame u at -6deg from east. No procedural generator; explicit dimensions. Rounds stage-1 massing, stage-2 identity, stage-3 materials candidate (no stage-4; separate judge)."""
import sys
from pathlib import Path
REF="08000280"; NAME='Elks Club and Store Building--Dickenson Lodge #1137'; GERS="63027f19-334a-4062-87ca-8c7443b50f86"
ANG=-6; EAVE=12.6; TOTAL=13.6
WALL=[0.72, 0.57, 0.4, 1]; ROOF=[0.35, 0.34, 0.33, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-102.78429314,46.87989338)
FOOTPRINTS=[
 {"gersId": "63027f19-334a-4062-87ca-8c7443b50f86", "version": 2, "outline": [[-102.7841335, 46.8799246], [-102.7845147, 46.8799542], [-102.7845326, 46.8798466], [-102.7841514, 46.8798169], [-102.7841335, 46.8799246]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ac8c463e2fb259c013f9895ea1704740cdee247d35b259c02a7dd756a270474056e938c835b259c0973f3ad09e70474035875a892fb259c0ebfb15d79d704740ac8c463e2fb259c013f9895ea1704740",-102.78429314,46.87989338)
T,_th=uv_transform(ANG)
def make():
    install_panelization(Builder,[True,2.8])  # stage-5: panelize large planes so openings/bays read in renders (no wedge diagonals)
    return UVSculptor(PTS,lambda u,v:T(u+(-2.9),v+(-1.2)),_th)  # stage-5: centred on footprint extent


def massing(s):
    s.walls(-15,15,-7.4,7.4,0,12.6)
    s.box(-15.25,15.25,-7.65,7.65,12.6,13.25,mat="roof")
def identity(s):
    for u in (-13,-11,-9,-6,-4,-2,0,2,4,6,9,11,13):  # south upper 3+7+3 divisions (stage-5)
        s.win(((-15,-7.4),(15,-7.4)),(u+15)/30,1.15,5.0,7.9)
        s.win(((-15,-7.4),(15,-7.4)),(u+15)/30,1.15,8.9,12.0,"arch")
    for v in (-4.5,-1.5,1.5,4.5):
        s.win(((15,-7.4),(15,7.4)),(v+7.4)/14.8,1.3,5.0,7.9)
        s.win(((15,-7.4),(15,7.4)),(v+7.4)/14.8,1.3,8.9,12.0,"arch")
        s.win(((-15,7.4),(-15,-7.4)),(7.4-v)/14.8,1.3,5.0,7.9)
    for u in (-11,-7.5,-3.5,0.5,4.5,8.5,12): s.win(((-15,-7.4),(15,-7.4)),(u+15)/30,2.9,0.7,3.9)  # storefronts S
    s.win(((15,-7.4),(15,7.4)),0.82,2.0,0.2,3.9,"door")
    for v in (-4.5,-0.5): s.win(((15,-7.4),(15,7.4)),(v+7.4)/14.8,3.2,0.7,3.9)  # east storefronts
    for u in (-12,-9,-6,-3,0,3,6,9,12):  # north rear regular sash (unseen elevation rhythm)
        s.win(((15,7.4),(-15,7.4)),(15-u)/30,1.2,5.0,7.9)
        s.win(((15,7.4),(-15,7.4)),(15-u)/30,1.2,8.9,11.8)
        s.win(((15,7.4),(-15,7.4)),(15-u)/30,1.2,1.2,3.8)
def finish(s):
    s.band(-15,15,-7.4,7.4,4.5,4.95,mat="trim",off=0.12)
    s.band(-15,15,-7.4,7.4,8.4,8.8,mat="trim",off=0.1)
    s.band(-15,15,-7.4,7.4,12.1,12.65,mat="trim",off=0.2)   # modillioned cornice
    s.brackets(((-15,-7.85),(15,-7.85)),12.1,n=30)
    s.brackets(((15.35,-7.4),(15.35,7.4)),12.1,n=14)
    for u in (-14.7,-7.5,7.5,14.7):  # quoins: alternating limestone blocks, corners + intermediate S
        for i in range(9):
            w=0.95 if i%2 else 0.65
            s.box(u-w/2,u+w/2,-7.78,-7.32,i*1.4,i*1.4+0.72,mat="trim")
    for u in (-7.5,7.5):  # diamond limestone accents between divisions
        x,y=s.T(u,-7.62); s.B.g.box("trim",[x,10.45,-y],[0.85,0.85,0.18],yaw=-s.yaw+0.785)
        x,y=s.T(u,-7.62); s.B.g.box("trim",[x,6.45,-y],[0.7,0.7,0.18],yaw=-s.yaw+0.785)
    for u in (-13.2,-9.2,-5.5,-1.5,2.5,6.5,10.2,13.8):  # storefront piers
        s.box(u-0.3,u+0.3,-7.72,-7.35,0,4.5,mat="wall")

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 12.6m/cornice 13.6m from 3-story form.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
