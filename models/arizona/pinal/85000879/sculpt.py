#!/usr/bin/env python3
"""Baylis, Wilbur O./Grasty House (85000879), 221 N. Cameron, Casa Grande.
Evidence: Early-1920s two-storey rectangular Bungalow, wood shiplap siding, gabled roofs perpendicular to front facade, low gabled full-width front porch two wood posts large masonry bases, single-storey shed addition east, two 6/1 windows symmetrical about central door, 8-light casements elsewhere, diagonal braces large open eaves, gable-head ventilation screens.
MATCH: score 36.8 at 3.2m margin 12.3; 118m2 fits two-storey house+porch. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along longest footprint edge at -0.3deg, modelled rect fractions (0.02, 0.98, 0.02, 0.98) of footprint extents; openings on modelled walls only.
No procedural generator; explicit dimensions/features from nomination text/photos viewed in cache-az4-1."""
import math, sys
from pathlib import Path
REF="85000879"; NAME="Baylis, Wilbur O./Grasty House"; GERS="d9d64eb8-bc49-473e-a4da-052f64e23328"
ANG=-0.32; EAVE=5.7; TOTAL=7.9
WALL=[0.82, 0.76, 0.66, 1]; ROOF=[0.36, 0.32, 0.29, 1]; ACCENT=[0.32, 0.26, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-111.74784680,32.87801332)
FOOTPRINTS=[{'gersId': 'd9d64eb8-bc49-473e-a4da-052f64e23328', 'version': 2, 'outline': [[-111.7478681, 32.878021], [-111.7478989, 32.8780212], [-111.7478993, 32.8779597], [-111.7477737, 32.8779591], [-111.747773, 32.8780592], [-111.7478678, 32.8780597], [-111.7478681, 32.878021]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000030ce2912ddef5bc0c119fcfd62704040b80d5993ddef5bc0eb98a9ff62704040e28c0695ddef5bc05d5ac3fb60704040c5933886dbef5bc0e0dcbaf6607040403cf54883dbef5bc0d9f96d3e64704040d0aee710ddef5bc0c1b79f426470404030ce2912ddef5bc0c119fcfd62704040",-111.74784680,32.87801332)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=(-4.88, 6.87, -5.95, 5.12)
a=U0+(U1-U0)*0.02; b=U0+(U1-U0)*0.98; c=V0+(V1-V0)*0.02; d=V0+(V1-V0)*0.98
cx=(a+b)/2; cy=(c+d)/2; W=b-a; D=d-c
F=((a,d),(b,d)); Bk=((b,c),(a,c)); Lf=((a,c),(a,d)); Rt=((b,d),(b,c))
F2=F; B2=Bk; L2=Lf; R2=Rt
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(a,b-1.4,c,d-2.1,0,EAVE); s.roof_gable(a,b-1.4,c,d-2.1,EAVE,TOTAL,axis='v',over=0.55)
    s.walls(b-1.4,b,c+1.0,d-2.1,0,2.9); s.roof_shed_u(b-1.5,b+0.1,c+1.0,d-2.1,3.35,2.85,over=0.2)
    s.box(a,b-1.4,d-2.1,d,0,0.25,mat='trim')
    # Stage 2: openings/features on modelled walls
    s.win(((a,d-2.1),(b-1.4,d-2.1)),0.5,1.05,0.15,2.6,'door')
    for t in (0.2,0.8): s.win(((a,d-2.1),(b-1.4,d-2.1)),t,1.05,1.0,2.7); s.win(((a,d-2.1),(b-1.4,d-2.1)),t,1.05,3.7,5.35)
    s.win(((a,d-2.1),(b-1.4,d-2.1)),0.5,0.9,3.9,5.3)
    for t in (0.3,0.65): s.win(((a,c),(a,d-2.1)),t,1.0,1.0,2.6); s.win(((a,c),(a,d-2.1)),t,1.0,3.7,5.3); s.win(Bk,t,1.0,1.0,2.6); s.win(Bk,t,1.0,3.7,5.3)
    # Stage 3: materials/refinement, attached porch/feature detail
    s.roof_gable(a-0.15,b-1.25,d-2.2,d+0.15,3.15,4.25,axis='v',over=0.35)
    for u in (a+0.55,b-1.95):
        s.box(u-0.42,u+0.42,d-0.75,d-0.05,0,1.05,mat='wall'); s.column(u,d-0.4,1.05,3.18,0.09,mat='trim')
    s.win(((a,d-2.1),(b-1.4,d-2.1)),0.5,0.85,6.15,7.05)
    for u in (a+0.25,b-1.65): s.box(u-0.09,u+0.09,d-2.55,d-2.05,5.05,5.75,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.7m/total 7.9m from nomination storeys/ceilings + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
