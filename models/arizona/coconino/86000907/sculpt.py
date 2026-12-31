#!/usr/bin/env python3
"""Our Lady of Guadaloupe Church (86000907), 302 S. Kendrick, Flagstaff.
Evidence: Text not digitized; Photos PDF = inventory form + photo viewed: Our Lady of Guadalupe Church 1926, Gothic, 2 stories, 100x35 ft, coursed malpais rubble/stone walls, stone foundation, gable roof wood shingles, exposed rafters, pointed-arched leaded-glass windows, central double wood doors with strap hinges, CMU addition at rear. Photo: steep front gable, square bell tower at front-left with pyramidal cap and cross, round window in gable, pointed-arch windows along nave, cross on gable apex.
MATCH: GERS 0d5ba1f4-9b02-4692-837e-bf28bf1ef2cc v3 score 61.9 dist 3.1m area 375.7m2; see README match decision. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: front (+v) azimuth 90deg, modelled block 11.0x29.0m centred at (OU,OV)=(0.0,0.0) in footprint frame; openings on modelled walls only.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="86000907"; NAME="Our Lady of Guadaloupe Church"; GERS="0d5ba1f4-9b02-4692-837e-bf28bf1ef2cc"
ANG=-90; EAVE=6.4; TOTAL=10.6; W=11.0; D=29.0; OU=0.0; OV=0.0
WALL=[0.42, 0.36, 0.32, 1]; ROOF=[0.36, 0.28, 0.22, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="stone"
ANCHOR=(-111.653396425,35.1955878)
FOOTPRINTS=[
 {'gersId': '0d5ba1f4-9b02-4692-837e-bf28bf1ef2cc', 'version': 3, 'outline': [[-111.6535807, 35.1955853], [-111.6532581, 35.1954883], [-111.6532122, 35.1955903], [-111.6535347, 35.1956873], [-111.6535807, 35.1955853]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fff22444d4e95bc0078a69f00899414037d60ffbcee95bc015a0b7c20599414049168b3acee95bc019f55a1a0999414046d33483d3e95bc00cdf0c480c994140fff22444d4e95bc0078a69f008994140",-111.653396425,35.1955878)
T,_th=uv_transform(ANG)
U0=OU-W/2; U1=OU+W/2; V0=OV-D/2; V1=OV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.4)
    s.walls(U0-0.4,U0+3.4,V1-3.8,V1+0.6,0,11.2)
    s.pyramid(U0+1.5,V1-1.6,2.15,2.5,11.2,13.6)
    # Stage 2: openings on modelled walls
    s.win(F,0.5,2.0,0.25,3.4,'door')
    s.win(F,0.5,1.7,4.2,6.2,'gothic')
    s.win(Lf,0.18,1.15,1.6,4.8,'gothic')
    s.win(Lf,0.38,1.15,1.6,4.8,'gothic')
    s.win(Lf,0.58,1.15,1.6,4.8,'gothic')
    s.win(Lf,0.78,1.15,1.6,4.8,'gothic')
    s.win(Rt,0.18,1.15,1.6,4.8,'gothic')
    s.win(Rt,0.38,1.15,1.6,4.8,'gothic')
    s.win(Rt,0.58,1.15,1.6,4.8,'gothic')
    s.win(Rt,0.78,1.15,1.6,4.8,'gothic')
    s.win(Bk,0.5,1.6,2.0,5.0,'gothic')
    # Stage 3: materials/refinement, documented features
    s.win(((U0-0.4,V1+0.6),(U0+3.4,V1+0.6)),0.5,1.3,7.6,10.4,'gothic')
    s.win(((U0-0.4,V1-3.8),(U0-0.4,V1+0.6)),0.5,1.3,7.6,10.4,'gothic')
    s.box(OU-0.12,OU+0.12,V1-0.15,V1+0.15,10.4,11.7,mat='accent')
    s.box(OU-0.55,OU+0.55,V1-0.12,V1+0.12,11.05,11.3,mat='accent')
    s.box(U0+1.38,U0+1.62,V1-1.72,V1-1.48,13.5,14.6,mat='accent')
    s.box(U0+1.05,U0+1.95,V1-1.7,V1-1.5,14.05,14.3,mat='accent')
    s.win(F,0.5,1.15,7.3,8.6,'disc')
    s.brackets(Lf,6.35,n=12); s.brackets(Rt,6.35,n=12)
    s.steps(F,0.5,w=2.6,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 10.6m from documented stories/form + photo proportion; Overture height 6.84665060043335 not used directly.",photo_credit="NRHP nomination/inventory evidence; see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
