#!/usr/bin/env python3
"""Wagon Wheel Gap Railroad Station (76000563), SE of Creede at Wagon Wheel Gap off CO 149, Creede.
Evidence: Basically rectangular with rectangular trackside dispatcher's bay and slightly indented freight wing; bracket-supported slightly bellcast shed roofs pierced front/back by off-center gable roofs signifying 26x37ft passenger section; single-stack chimney with string course near crux; 50x72ft single-floor freight wing juts at level above passenger floor; clapboard over plain vertical wainscoting; shingled gable pediments radiating ornament; yellow paint chocolate-brown trim (photo 1 viewed: cross-gable depot, bay, freight wing).
MATCH: only candidate within range, score15.6 dist24.4m area228m2 12.3x22.1m fits passenger+freight plan; assumptive <=25m flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 21.0m at 90deg, v depth 11.5m, front facade at +v unless noted in evidence.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="76000563"; NAME="Wagon Wheel Gap Railroad Station"; GERS="712c4dde-4542-4917-8c39-1f6ff42ac73e"
ANG=90; EAVE=4.2; TOTAL=7.0; W=21.0; D=11.5; CX=0; CY=0
WALL=[0.85, 0.72, 0.45, 1]; ROOF=[0.38, 0.28, 0.2, 1]; ACCENT=[0.42, 0.28, 0.18, 1]; TEXTURE="wood"
ANCHOR=(-106.826170175,37.7654009875)
FOOTPRINTS=[
 {'gersId': '712c4dde-4542-4917-8c39-1f6ff42ac73e', 'version': 2, 'outline': [[-106.8261663, 37.7654544], [-106.8262924, 37.7654596], [-106.8262998, 37.7653487], [-106.8261734, 37.7653434], [-106.8261719, 37.7653657], [-106.8260477, 37.7653605], [-106.8260427, 37.7654352], [-106.8261672, 37.7654404], [-106.8261663, 37.7654544]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000abe39de8dfb45ac0274ae768fae14240bcbb84f9e1b45ac062348694fae142403f6c8e18e2b45ac09f443af2f6e14240cf746506e0b45ac0cf9ac4c5f6e14240f3d71a00e0b45ac0757dd580f7e14240e81b2cf7ddb45ac03a933655f7e142405f6633e2ddb45ac0869ad7c7f9e14240c94164ecdfb45ac0c28476f3f9e14240abe39de8dfb45ac0274ae768fae14240",-106.826170175,37.7654009875)
T,_th=uv_transform(ANG)
X0=CX-W/2; X1=CX+W/2; Y0=CY-D/2; Y1=CY+D/2
F=((X0,Y1),(X1,Y1)); Bk=((X1,Y0),(X0,Y0)); Lf=((X0,Y0),(X0,Y1)); Rt=((X1,Y1),(X1,Y0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(X0,X1,Y0,Y1,0,4.2)
    s.roof_gable(X0,X1,Y0,Y1,4.2,7.0,axis='v',over=0.35)
    # Stage 2: openings/features
    for t in (0.2,0.4,0.65,0.85): s.win(F,t,1.0,1.1,3.1); s.win(Bk,t,1.0,1.1,3.1)
    s.win(F,0.52,1.4,0.2,3.0,'door'); s.win(Bk,0.52,1.4,0.2,3.0,'door')
    s.win(Lf,0.5,2.2,0.2,3.4,'door'); s.win(Rt,0.35,1.0,1.1,3.1); s.win(Rt,0.7,1.0,1.1,3.1)
    # Stage 3: materials/refinement
    # dispatcher's bay front, cross gable, freight wing shed, chimney, brackets
    s.walls(CX-1.6,CX+1.6,Y1,Y1+1.5,0,3.6); s.roof_hip(CX-1.6,CX+1.6,Y1,Y1+1.5,3.6,4.5,1.0,over=0.25)
    s.win(((CX-1.6,Y1+1.5),(CX+1.6,Y1+1.5)),0.5,1.6,1.2,3.1)
    s.walls(CX-3.2,CX+3.2,Y0-0.2,Y1+0.2,4.2,5.0); s.roof_gable(CX-3.2,CX+3.2,Y0-0.2,Y1+0.2,5.0,7.0,axis='v',over=0.3)
    s.chimney(CX+1.2,CY,6.2,8.0,0.65)
    s.brackets(F,4.15,n=10); s.brackets(Bk,4.15,n=10)
    s.band(X0,X1,Y0,Y1,0,1.0,mat='trim',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 7.0m from nomination form, story count and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF" if "text+photos"!="none-substitute" else "substitute evidence, see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
