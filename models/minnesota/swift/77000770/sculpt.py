#!/usr/bin/env python3
"""Appleton City Hall (77000770), 23 S. Miles St., Appleton.
Evidence: 1895 two-story Richardsonian city hall, red brick, granite/concrete foundation, three-story corner tower with main entrance, arched entryways, gables capped with stone coping, stone lintels/sills, hipped roof on heavy timber trusses, auditorium second floor. Photo shows long front facade, central gable, tower at one end, arched ground openings. Photos viewed.
MATCH: GERS 21beea33-27da-4b1a-bce5-1ceb41cf9d4b v1 score 90.0 dist 0.0m area 1908.1m2 sources ['OpenStreetMap', 'Microsoft ML Buildings'] evidence ['point-in-footprint', 'dist 0.0m']. awaiting judge; identity_held: point-in-footprint but 1908m2 footprint is merged block; city hall modelled in east sub-rectangle containing NRHP point, west annexes excluded
Anchor = footprint ring vertex-mean (-96.01942227,45.19975883), never NRHP point [-96.01915097599999, 45.19982435400004].
Frame: u at 0deg, modelled bounds u 11..34 v -13..13 m in footprint frame.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="77000770"; NAME="Appleton City Hall"; GERS="21beea33-27da-4b1a-bce5-1ceb41cf9d4b"
ANG=0; EAVE=9.0; TOTAL=16.5
U0,U1,V0,V1=11,34,-13,13
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.28, 0.26, 0.26, 1]; ACCENT=[0.8, 0.74, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-96.01942227,45.19975883)
FOOTPRINTS=[{'gersId': '21beea33-27da-4b1a-bce5-1ceb41cf9d4b', 'version': 1, 'outline': [[-96.0192661, 45.1996412], [-96.018983, 45.1996404], [-96.0189817, 45.1998821], [-96.0192804, 45.1998829], [-96.0192807, 45.1998364], [-96.0193683, 45.1998366], [-96.0193681, 45.1998853], [-96.0200012, 45.1998872], [-96.0200021, 45.1997321], [-96.0196778, 45.1997312], [-96.0196786, 45.1995928], [-96.0193795, 45.1995919], [-96.0193787, 45.1997419], [-96.0192656, 45.1997416], [-96.0192661, 45.1996412]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000f95ae1a73b0158c09477c4d78d994640850b7904370158c0ed7a0ed18d9946403d2e05ff360158c0254795bc959946400bdddbe33b0158c0cb434bc3959946406afc1de53b0158c07346393d9499464010c589543d0158c09cc5e63e949946407b05b3533d0158c0bf396dd7959946405ef81cb3470158c0cb715de7959946407c56e3b6470158c00fbb4ad29099464043ddac66420158c0d4febdca9099464097db076a420158c02f42c2418c9946409fad83833d0158c0f485353a8c9946404caf28803d0158c00912802491994640057cc8a53b0158c04bd3fb2191994640f95ae1a73b0158c09477c4d78d994640",-96.01942227,45.19975883)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_hip(U0,U1,V0,V1,EAVE,12.8,7.0,over=0.4)
    s.walls(28.8,34.2,V0,-7.8,0,13.0); s.pyramid(31.5,-10.4,3.0,2.9,13.0,16.8)
    s.walls(19.8,25.2,V0-1.0,V0+2,0,9.6); s.roof_gable(19.8,25.2,V0-1.0,V0+3,9.6,13.2,axis='v',over=0.3)
    # Stage 2: openings/features
    F=((U1,V0),(U0,V0)); Bk=((U0,V1),(U1,V1)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
    for t in (0.12,0.26,0.62,0.76):
        s.win(F,t,1.5,0.7,3.6,'arch'); s.win(F,t,1.25,5.0,8.2)
    s.win(((25.2,V0-1.0),(19.8,V0-1.0)),0.5,1.8,0.3,3.8,'arch')
    s.win(((25.2,V0-1.0),(19.8,V0-1.0)),0.5,1.3,5.2,8.6,'arch')
    s.win(((34.2,V0),(28.8,V0)),0.5,1.9,0.3,4.0,'arch')
    s.win(((34.2,V0),(28.8,V0)),0.5,1.1,6.0,9.0,'arch')
    s.win(((34.2,V0),(28.8,V0)),0.5,0.85,10.2,12.3,'arch')
    for seg in (Lf,Rt,Bk):
        for t in (0.2,0.4,0.6,0.8):
            s.win(seg,t,1.2,1.2,3.8,'arch'); s.win(seg,t,1.15,5.2,8.2)
    # Stage 3: materials/refinement
    s.band(U0,U1,V0,V1,8.55,9.0,mat='trim',off=0.1)
    s.band(U0,U1,V0,V1,4.25,4.6,mat='trim',off=0.07)
    s.band(28.8,34.2,V0,-7.8,12.5,13.0,mat='trim',off=0.09)
    s.chimney(15,6,11.0,13.8,0.9); s.chimney(20,8,11.2,13.6,0.8)
    s.steps(((34.2,V0),(28.8,V0)),0.5,w=3.0,top=0.6,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9m, tower total 16.8m from two-story+auditorium form and photo; Overture height 4.9m is merged-block artifact, not used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
