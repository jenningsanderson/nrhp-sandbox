#!/usr/bin/env python3
"""Pioneer Club (80003253), 1st and Mississippi Sts., Atoka.
Evidence: Section 7 read; Photos PDF viewed (frontal west, oblique). 1905 Pioneer Club facing east, 57x33ft, combination hipped-gabled roof, recessed central entryway, three doors with fanlights (wings + centre), porch roof on four small Tuscan columns, wood porch floor, lap siding entire structure, shuttered windows in photo.
MATCH: nearest score 27.1 dist 12.9m area 622m2 merged footprint east of point; documented 17.4x10.1m modelled at SW edge near NRHP point, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -16deg, u -22.0..-4.6m, v -8.0..9.4m (F=+v face, Bk=-v, Lf=-u, Rt=+u).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80003253"; NAME='Pioneer Club'; GERS="7ab82320-5bb8-498e-81e1-f961a267d1cd"
ANG=-16; EAVE=3.9; TOTAL=6.4
U0=-22.0; U1=-4.6; V0=-8.0; V1=9.4
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.15, 0.19, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-96.12841081,34.38467466)
FOOTPRINTS=[{'gersId': '7ab82320-5bb8-498e-81e1-f961a267d1cd', 'version': 4, 'outline': [[-96.1282957, 34.3847647], [-96.1283339, 34.384774], [-96.1283103, 34.38484], [-96.1284978, 34.3848857], [-96.1285834, 34.3846467], [-96.128444, 34.3846127], [-96.1284743, 34.384528], [-96.1284188, 34.3845145], [-96.1283904, 34.3845939], [-96.1283595, 34.3845864], [-96.1282957, 34.3847647]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000eaed2aff350858c0df933df83f314140f6dd639f360858c0f12c4146403141405b8f673c360858c0a818e76f42314140e926d64e390858c05a1943ef43314140be73deb53a0858c0d581621a3c31414084d72e6d380858c029102cfd3a314140183845ec380858c0ba32a83638314140438c7c03380858c03d2b69c537314140b4475e8c370858c0dc5e775f3a31414061a8c30a370858c0423e8d203a314140eaed2aff350858c0df933df83f314140",-96.12841081,34.38467466)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,inset=6.7,over=0.4)
    s.roof_hip(-4.8,-2.0,-6.2,7.6,3.2,4.5,inset=1.2,over=0.3)
    s.roof_gable(U0,U1,-4.0,5.4,EAVE,TOTAL,axis='u',over=0.35)  # central gable over hip
    # Stage 2: openings/features
    # Stage 5 fix: three fanlight doors, shuttered windows, open porch
    for t in (0.2,0.5,0.8):
        s.win(Rt,t,1.35,0.15,2.75,'door')  # wing + centre doors
        s.win(Rt,t,1.15,2.82,3.45,'arch')  # fanlights
    for seg in (F,Bk):
        for t in (0.2,0.45,0.7,0.9):
            s.win(seg,t,1.05,1.05,2.85)
            s.win(seg,t-0.045,0.42,1.05,2.85,mat='trim'); s.win(seg,t+0.045,0.42,1.05,2.85,mat='trim')  # shutters
    for t in (0.25,0.55,0.85): s.win(Lf,t,1.05,1.05,2.85)
    s.rail(((-2.4,-6.0),(-2.4,7.4)),0.4,1.2,n=14)  # porch rail between Tuscan columns
    # Stage 3: materials/refinement
    for v in (-5.4,-1.8,1.8,5.4): s.column(-2.4,v,0,3.2,0.13)  # Tuscan porch columns
    s.box(-4.6,-2.0,-6.0,7.4,0,0.35,mat='trim')  # wood porch floor
    s.steps(Rt,0.5,w=2.2,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 6.4m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-3)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
