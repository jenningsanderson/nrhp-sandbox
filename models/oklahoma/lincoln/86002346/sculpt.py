#!/usr/bin/env python3
"""Carpenter, Joseph, House (86002346), 204 W. Sixth St., Stroud.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-5). 2.5-story Joseph Carpenter Home approx 25x50ft hipped roof stucco+clapboard, one-story hipped porch 36ft front wrapping east, two-story three-sided east bay, west projection, hipped dormer paired geometric-muntin windows, interior brick chimney SE (photo).
MATCH: score 39.4 dist 0.6m; GERS 2bd923af-14a5-4b0b-bac2-beb15366facd v4. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, rect u -6.36..9.18 v -11.5..8.8, front N.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86002346"; NAME="Carpenter, Joseph, House"; GERS="2bd923af-14a5-4b0b-bac2-beb15366facd"
ANG=0.00; EAVE=6.4; TOTAL=9.4
U0=-6.36; U1=9.18; V0=-11.5; V1=8.8
WALL=[0.82, 0.76, 0.64, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.34, 0.4, 0.42, 1]; TEXTURE="stucco"
ANCHOR=(-96.65543006,35.75192372)
FOOTPRINTS=[{'gersId': '2bd923af-14a5-4b0b-bac2-beb15366facd', 'version': 4, 'outline': [[-96.655367, 35.7519024], [-96.6553309, 35.7519018], [-96.6553284, 35.752001], [-96.6554664, 35.7520033], [-96.6554671, 35.7519737], [-96.6554859, 35.751974], [-96.6554873, 35.7519196], [-96.655498, 35.7519198], [-96.6555005, 35.7518219], [-96.6553691, 35.7518197], [-96.655367, 35.7519024]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000002bf86d88f12958c057e47c563ee04140bae303f1f02958c0da6674513ee04140f68887e6f02958c097c79a9141e041401ee85729f32958c0f6fde5a441e04140a786472cf32958c0df7998ac40e041404edf217bf32958c09db81caf40e04140601c0181f32958c0579cc5e63ee04140fa25e2adf32958c0811b73e83ee04140bf805eb8f32958c0537534b33be04140c6d33c91f12958c088febfa03be041402bf86d88f12958c057e47c563ee04140",-96.65543006,35.75192372)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
F,Bk,Lf,Rt=N,S,W,E
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,min(U1-U0,V1-V0)*0.34,over=0.45)
    s.win(Lf,0.167,1.0,1.05,2.95); s.win(Lf,0.167,1.0,4.15,5.85)
    s.win(Lf,0.500,1.0,1.05,2.95); s.win(Lf,0.500,1.0,4.15,5.85)
    s.win(Lf,0.833,1.0,1.05,2.95); s.win(Lf,0.833,1.0,4.15,5.85)
    s.win(Rt,0.167,1.0,1.05,2.95); s.win(Rt,0.167,1.0,4.15,5.85)
    s.win(Rt,0.500,1.0,1.05,2.95); s.win(Rt,0.500,1.0,4.15,5.85)
    s.win(Rt,0.833,1.0,1.05,2.95); s.win(Rt,0.833,1.0,4.15,5.85)
    s.win(Bk,0.167,1.0,1.05,2.95); s.win(Bk,0.167,1.0,4.15,5.85)
    s.win(Bk,0.500,1.0,1.05,2.95); s.win(Bk,0.500,1.0,4.15,5.85)
    s.win(Bk,0.833,1.0,1.05,2.95); s.win(Bk,0.833,1.0,4.15,5.85)
    s.box(U0,U1,V1,V1+2.5,3.15,3.42,mat='roof'); s.box(U1,U1+2.5,V0+2.0,V1,3.15,3.42,mat='roof')
    for i in range(5):
     u=U0+0.7+i*(U1-U0-1.4)/4; s.column(u,V1+2.25,0,3.15,0.17,mat='trim')
    s.win(F,0.62,1.2,0.3,3.0,'door'); s.steps(F,0.62,w=2.2,top=0.55,n=3)
    s.dormer(0,V1-2.3,'N',6.8,w=2.6,h=1.5,depth=1.9)
    s.box(U1-0.2,U1+1.7,-2.3,2.3,0,6.3,mat='wall'); s.roof_hip(U1-0.2,U1+1.7,-2.3,2.3,6.3,7.6,1.1,over=0.2)
    s.chimney(4.2,-4.5,7.2,9.9,0.75,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.4m from nomination form, photo proportion and footprint height 3.5389275550842285.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok6-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
