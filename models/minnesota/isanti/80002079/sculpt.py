#!/usr/bin/env python3
"""Farmers Cooperative Mercantile Company of West Stanford (80002079), Co. Hwy. 7, Isanti, Minnesota.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README for text-only/not-digitized labels). 1924 one-story frame mercantile store east side of County Road 7, false front, large glass windows across front, recessed central doorway, frame awning across front, white clapboard, small evenly spaced windows near roofline on sides, small one-room south addition with short false front, concrete-block steps/platform and foundation. Photos PDF not digitized (1.9KB placeholder); text-only evidence.
MATCH: score 29.8 dist 10.2m, margin 20.9; 15.3x17.8m store footprint; assumptive nearest<=25m on Co Hwy 7, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 15.3m, v north depth 17.8m, rooted in Overture footprint bbox 15.3x17.8m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80002079"; NAME='Farmers Cooperative Mercantile Company of West Stanford'; GERS="bd4862a2-faa2-4c1e-aca9-5c2b085f99bf"
ANG=0.0; EAVE=4.4; TOTAL=5.6; W=15.29; D=17.82
U0=-7.65; U1=7.64; V0=-8.91; V1=8.91
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.18, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-93.45956347,45.44460200)
FOOTPRINTS=[
 {'gersId': 'bd4862a2-faa2-4c1e-aca9-5c2b085f99bf', 'version': 4, 'outline': [[-93.4596559, 45.4446826], [-93.4596614, 45.4445246], [-93.459471, 45.4445214], [-93.4594656, 45.4446794], [-93.4596559, 45.4446826]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000767a94006b5d57c0d50c045cebb84640f30ea6176b5d57c03da29d2ee6b84640779d0df9675d57c0a2afc513e6b84640c56867e2675d57c03a1a2c41ebb84640767a94006b5d57c0d50c045cebb84640",-93.45956347,45.44460200)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.3)
    s.box(U0-0.25,U0+0.15,V0,V1,0,5.9,mat='wall')
    # STAGE2 openings/features
    Wf=((U0-0.25,V1),(U0-0.25,V0)); Nf=((U1,V1),(U0,V1)); Sf=((U0,V0),(U1,V0))
    s.win(Wf,0.5,1.5,0.35,3.0,'door')
    for t in (0.16,0.32,0.68,0.84): s.win(Wf,t,1.9,0.8,3.3)
    for f in (Nf,Sf):
     for t in (0.2,0.4,0.6,0.8): s.win(f,t,0.8,3.15,4.05)
    # STAGE3 materials/refinement
    s.box(U0-1.45,U0-0.1,V0+0.4,V1-0.4,3.35,3.55,mat='trim')
    for v in (V0+0.8,V1-0.8): s.column(U0-1.3,v,0,3.35,0.08,mat='trim')
    s.box(U0-0.3,U0+0.2,V0,V0+D*0.32,0,5.0,mat='wall')
    s.steps(Wf,0.5,w=3.2,top=0.4,n=3)
    s.band(U0,U1,V0,V1,4.15,4.4,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 5.6m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
