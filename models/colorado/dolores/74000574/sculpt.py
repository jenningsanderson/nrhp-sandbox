#!/usr/bin/env python3
"""Rico City Hall (74000574), NE corner of Commercial and Mantz Sts., Rico.
Evidence: Two stories plus full basement half above ground; cut red sandstone basement to main floor, light common red brick stretcher bond above; rectangular, front/back shorter than sides; originally high gables across front and back connected by high gable (later centre gable altered to shed for snow). Survey appendix in nomination describes parapet-gable/centre-door form. Photos PDF caption: front and west side of courthouse.
MATCH: REJECT nearest 113m2 20.8x5.4m strip SW of point (cae1eac8, dist17.8) as too narrow for courthouse; chosen 299m2 22x13m footprint NE of Commercial/Mantz corner (address NE corner), dist28.4 score11.6, size/orientation convergence; assumptive, flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.0m at 90deg, v depth 22.0m, front facade at +v unless noted in evidence.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="74000574"; NAME="Rico City Hall"; GERS="032b1056-3712-4a34-9150-e4723e166e88"
ANG=90; EAVE=8.6; TOTAL=12.2; W=13.0; D=22.0; CX=0; CY=0
WALL=[0.62, 0.3, 0.22, 1]; ROOF=[0.35, 0.3, 0.28, 1]; ACCENT=[0.85, 0.78, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-108.0301637,37.6928557)
FOOTPRINTS=[
 {'gersId': '032b1056-3712-4a34-9150-e4723e166e88', 'version': 3, 'outline': [[-108.030014, 37.692918], [-108.030266, 37.692915], [-108.0302645, 37.6928545], [-108.030263, 37.692794], [-108.030011, 37.692797], [-108.030014, 37.692918]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000041bd7bfeb015bc0a5677a89b1d84240910bcee0ef015bc034f44f70b1d84240b56e83daef015bc07731cd74afd84240d9d138d4ef015bc0b96e4a79add842404ce141b3eb015bc02ae27492add84240041bd7bfeb015bc0a5677a89b1d84240",-108.0301637,37.6928557)
T,_th=uv_transform(ANG)
X0=CX-W/2; X1=CX+W/2; Y0=CY-D/2; Y1=CY+D/2
F=((X0,Y1),(X1,Y1)); Bk=((X1,Y0),(X0,Y0)); Lf=((X0,Y0),(X0,Y1)); Rt=((X1,Y1),(X1,Y0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(X0,X1,Y0,Y1,0,8.6)
    s.roof_gable(X0,X1,Y0,Y1,8.6,12.2,axis='v',over=0.35)
    # Stage 2: openings/features
    for t in (0.25,0.5,0.75):
        s.win(F,t,1.1,1.0,3.0,'arch'); s.win(F,t,1.1,4.2,6.8,'arch'); s.win(F,t,0.9,7.0,8.2,'arch')
        s.win(Bk,t,1.1,1.0,3.0,'arch'); s.win(Bk,t,1.1,4.2,6.8,'arch')
    s.win(F,0.5,1.6,0.2,3.0,'door')
    for seg in (Lf,Rt):
        for t in (0.15,0.35,0.55,0.75,0.9):
            s.win(seg,t,1.0,1.0,3.0,'arch'); s.win(seg,t,1.0,4.2,6.8,'arch')
    # Stage 3: materials/refinement
    s.band(X0,X1,Y0,Y1,3.4,3.75,mat='trim',off=0.09)
    s.band(X0,X1,Y0,Y1,8.15,8.6,mat='trim',off=0.1)
    s.box(X0-0.15,X1+0.15,Y0-0.15,Y1+0.15,0,1.1,mat='accent')
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 12.2m from nomination form, story count and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF" if "text+photos"!="none-substitute" else "substitute evidence, see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
