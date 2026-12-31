#!/usr/bin/env python3
"""Graham Gymnasium (88001554), Florida St., WNMU, Silver City.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1936 painted brick modified Mission Revival gymnasium, gabled asphalt roof pedimented parapets both ends, front 4/2 hopper windows iron gratings, side metal casements 25 lites, front/back double doors flanked by single doors in recessed arches multilite transoms, ornamental brick cornice, raised Zia symbol above front entry (disc, lettering/symbol simplified), rectangular, 1977-78 PE complex addition north/west not modelled. Photo SE facade viewed.
MATCH: Exact name match 142.7m from NRHP point (campus point offset); name identity overrides distance, nearest large PE complex footprint rejected as 1977 addition. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 20m at 45deg, v depth 34m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88001554"; NAME='Graham Gymnasium'; GERS="19d42c5c-9b77-4914-b659-63353a82b70c"
ANG=45; EAVE=7.8; TOTAL=10.6; W=20; D=34; CU=0; CV=0
WALL=[0.91, 0.87, 0.79, 1]; ROOF=[0.36, 0.32, 0.3, 1]; ACCENT=[0.45, 0.32, 0.26, 1]; TEXTURE='brick'
ANCHOR=(-108.28404747, 32.77683098)
FOOTPRINTS=[
 {'gersId': '19d42c5c-9b77-4914-b659-63353a82b70c', 'version': 1, 'outline': [[-108.2841329, 32.7769827], [-108.2841622, 32.7770215], [-108.2842623, 32.7769546], [-108.2842304, 32.7769196], [-108.2842264, 32.7769149], [-108.2840874, 32.7767535], [-108.2840252, 32.7766839], [-108.2840158, 32.7766731], [-108.2839997, 32.7766805], [-108.2839926, 32.7766691], [-108.2839137, 32.7767185], [-108.2838396, 32.776765], [-108.2838459, 32.7767724], [-108.2838338, 32.7767793], [-108.2840587, 32.7770244], [-108.2841329, 32.7769827]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('01030000000100000010000000ee4dc23b2f125bc065074b2b746340409af0a6b62f125bc0f964c57075634040167f805a31125bc007bd923f73634040db21b4d430125bc08acff819726340403a2aedc330125bc037a38bf2716340402a0deb7c2e125bc0dac69fa86c6340405a4f08782d125bc035eac6606a63404007239b502d125bc06a172e066a634040b9e4130d2d125bc0707841446a63404096534cef2c125bc02928a0e469634040ba185ea42b125bc05ed905836b634040d2d3916d2a125bc0b6d617096d634040a366fe872a125bc0bc372b476d634040f61f3e552a125bc0dada0c816d6340403ca98a042e125bc0d618198975634040ee4dc23b2f125bc065074b2b74634040',-108.28404747,32.77683098)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
W2=W/2; D2=D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.35)
    # Stage 2: openings/features
    for t in (0.14,0.86): s.win(F,t,1.65,3.4,6.7,'rect')  # small grated front windows
    for t in (0.08,0.21,0.34,0.47,0.6,0.73,0.86,0.95): s.win(Lf,t,1.15,2.5,6.4,'rect'); s.win(Rt,t,1.15,2.5,6.4,'rect')  # side metal casements, grouped not slits
    # Stage 3: materials/refinement
    # Stage 6: full TRIANGULAR gable pediments both ends (was low stepped
    # parapet), Mission shoulders at the springing, enlarged Zia.
    for v in (D2,-D2):
        for vv in (v-0.28,v+0.28):
            s.B.g.triangle('wall',P(T(-W2+0.4,vv),EAVE-0.1),P(T(W2-0.4,vv),EAVE-0.1),P(T(0,vv),TOTAL+0.75))
        s.box(-W2-0.15,-W2+1.5,v-0.3,v+0.3,EAVE-0.15,EAVE+0.75,mat='wall')  # Mission shoulder
        s.box(W2-1.5,W2+0.15,v-0.3,v+0.3,EAVE-0.15,EAVE+0.75,mat='wall')
        s.box(-1.1,1.1,v-0.32,v+0.32,TOTAL+0.55,TOTAL+0.95,mat='wall')  # pediment cap
    s.win((( -3.2,D2+0.3),(3.2,D2+0.3)),0.5,2.3,8.15,10.45,'disc')  # raised Zia disc, enlarged
    for dx,dz in ((0,1.55),(0,-1.55),(1.55,0),(-1.55,0)): s.box(dx-0.17,dx+0.17,D2+0.28,D2+0.52,9.3+dz-0.55,9.3+dz+0.55,mat='trim')  # Zia rays
    s.win(F,0.5,3.3,0.1,4.1,'arch'); s.win(F,0.24,2.1,0.1,3.8,'arch'); s.win(F,0.76,2.1,0.1,3.8,'arch')  # recessed entrance arches
    s.win(F,0.5,2.45,0.12,3.45,'door'); s.win(F,0.24,1.25,0.12,3.2,'door'); s.win(F,0.76,1.25,0.12,3.2,'door')  # double door flanked by singles
    s.band(-W2,W2,-D2,D2,7.3,7.65,mat='trim',off=0.09)  # brick cornice
    s.steps(F,0.5,w=4.5,top=0.7,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 10.6m from nomination form, photo proportion and footprint scale; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
