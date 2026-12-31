#!/usr/bin/env python3
"""Brownstetter House (82001627), 627 Orange Ave., Yuma.
Evidence read/viewed: NPS nomination inventory sheet (Section 7 equivalent) + Photos PDF (1 B/W photo, front facade from west). 1909 one-and-a-half-story frame cottage, about 35 ft wide x 45 ft deep, roof divided into three gable units each facing front, gables wood-shingled with sawtooth bottom layer, largest central gable with Palladian window, side gables rectangular ventilators, entry centred between window bay and enclosed porch, clapboard exterior.
MATCH: Nearest candidate 14.3 m, score 25.7, area 88.0 m2, east side of Orange Ave matching front-from-west photo; larger MS-ML candidates 20+ m east/west rejected as rear/neighbour lots despite area closer to documented 146 m2. Footprint 12.8x6.9 m is narrower than documented 10.7 m width: truncated/partial footprint, three front gables modelled across modelled width. Identity held.
Frame: u east / v north (Yuma grid, footprint axes axis-aligned); modelled walls
u -6.4..6.4, v -3.45..3.45 m about anchor, front west. Openings are placed
on the modelled walls (not the footprint bbox); Builder centre is reset to the
modelled centre so opening offsets face outward from those walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82001627"; NAME="Brownstetter House"; GERS="fa4520ad-6664-4d2a-974b-a1f581715b9d"
ANG=0; EAVE=3.2; TOTAL=5.8
U0=-6.4; U1=6.4; V0=-4.6; V1=4.6; CU=0.0; CV=0.0
WALL=[0.86, 0.82, 0.74, 1]; ROOF=[0.45, 0.4, 0.36, 1]; ACCENT=[0.28, 0.3, 0.32, 1]; TEXTURE="clapboard"
ANCHOR=(-114.62306340,32.71565222)
FOOTPRINTS=[
 {'gersId': 'fa4520ad-6664-4d2a-974b-a1f581715b9d', 'version': 1, 'outline': [[-114.6229952, 32.7156834], [-114.6231316, 32.7156834], [-114.6231316, 32.7156211], [-114.6229952, 32.715621], [-114.6229952, 32.7156834]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Frame, install_panelization
from manual_lib import Builder
# Stage-5 fix: panelize large wall/roof planes (<=2.4 m) so openings/features
# are not hidden/twisted by single-quad painter sorting in renders/viewers.
PANEL=[True,2.4]
if not getattr(Builder,'_nrhp_panelized',False):
    install_panelization(Builder,PANEL); Builder._nrhp_panelized=True
FR=Frame(0,0,ANG,panel=PANEL)
PTS=footprint_from_wkb("0103000000010000000500000029644227dfa75cc022a57e839b5b4040aac65c63e1a75cc022a57e839b5b4040aac65c63e1a75cc0ed69e278995b404029644227dfa75cc058aa0b78995b404029644227dfa75cc022a57e839b5b4040",-114.62306340,32.71565222)
T,_th=uv_transform(ANG)
E=((U1,V0),(U1,V1)); W=((U0,V1),(U0,V0)); N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0))
F=W
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.4,shed_v_step=0.9); s.B.c=(CU,CV)
    # Stage 1: footprint lock + massing
    # Stage 5: widened from the truncated 6.9 m footprint toward the
    # documented ~35 ft width so the three front gables read at full size
    s.walls(-6.4,6.4,-4.6,4.6,0,3.2)
    FR.gable(s.B,-6.4,6.4,-4.6,-1.53,3.2,5.2,axis='u',over=0.3)
    FR.gable(s.B,-6.4,6.4,-1.53,1.53,3.2,6.1,axis='u',over=0.3)
    FR.gable(s.B,-6.4,6.4,1.53,4.6,3.2,5.2,axis='u',over=0.3)
    # Stage 2: openings/features
    s.win(F,0.5,1.35,3.65,5.35,'arch')  # Palladian window, central gable
    s.win(F,0.415,0.55,3.65,4.75); s.win(F,0.585,0.55,3.65,4.75)  # Palladian sidelights
    for v0,v1 in ((-4.6,-1.53),(-1.53,1.53),(1.53,4.6)):  # sawtooth shingle gable bottoms
        s.box(-6.58,-6.36,v0+0.08,v1-0.08,3.18,3.42,mat='trim')
        for i in range(7):
            vv=v0+0.25+i*(v1-v0-0.5)/6
            s.box(-6.6,-6.34,vv-0.11,vv+0.11,2.98,3.2,mat='trim')
    s.win(F,0.165,0.65,3.7,4.55); s.win(F,0.835,0.65,3.7,4.55)  # side gable ventilators
    s.win(F,0.5,1.05,0.15,2.65,'door')
    s.win(F,0.165,1.35,0.85,2.6); s.win(F,0.835,1.35,0.85,2.6)
    for t in (0.25,0.55,0.85):
        s.win(N,t,0.9,0.9,2.6); s.win(S,t,0.9,0.9,2.6)
    # Stage 3: materials/refinement
    s.walls(-7.6,-6.4,1.8,4.45,0,2.7)  # enclosed porch, front side
    FR.slab(s.B,-7.75,-6.3,1.7,4.55,2.7,2.88,mat='roof')
    s.win(((-7.6,4.45),(-7.6,1.8)),0.5,1.3,0.9,2.4)
    s.walls(-7.3,-6.4,-4.4,-1.8,0,2.7)  # window bay
    FR.slab(s.B,-7.45,-6.3,-4.5,-1.7,2.7,2.88,mat='roof')
    s.win(((-7.3,-1.8),(-7.3,-4.4)),0.5,1.35,0.85,2.5)
    s.band(-6.4,6.4,-4.6,4.6,3.0,3.2,mat='trim',off=0.06)
    s.steps(F,0.5,w=1.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"1.5 story, three front gables from sheet/photo proportion; no Overture height.",photo_credit="NRHP nomination Photos PDF")
def main():
    # stage-5: wall colour as baseColorFactor (brick/stucco not washed tan)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
