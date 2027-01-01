#!/usr/bin/env python3
"""Land's End Observatory (97000124), Land's End Rd., 10 mi. W of CO 65, Whitewater, Colorado.
Evidence: Section 7 + Photo 1 viewed: Lands End Observatory one-story T 43x33ft rough basalt stone, log sills vertical/diagonal logs gables, cross gables log rafters/purlins pointed ends wood shingles, basalt chimney west ridge, picture/casement windows concrete sills wood lintels.
MATCH: score84 dist5m name margin84; 92m2 vs T bounding 132m2 close.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -61.6deg, W=10.5m D=8.8m centred CU=-0.0 CV=0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="97000124"; NAME="Land's End Observatory"; GERS="07c52b29-df39-427a-adda-64c48382bcfb"
ANG=-61.6; EAVE=3.6; TOTAL=6.6; W=10.5; D=8.8; CU=-0.0; CV=0.0
WALL=[0.58, 0.5, 0.44, 1]; ROOF=[0.5, 0.44, 0.38, 1]; ACCENT=[0.56, 0.5, 0.46, 1]; TEXTURE='basalt-stone'
ANCHOR=(-108.22424617499999,39.02522375)
FOOTPRINTS=[
 {'gersId': '07c52b29-df39-427a-adda-64c48382bcfb', 'version': 1, 'outline': [[-108.2242298, 39.0252839], [-108.2243197, 39.0252465], [-108.2242625, 39.0251636], [-108.2241727, 39.025201], [-108.2242298, 39.0252839]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007972F2C7590E5BC0C3CEB9803C8343404ED603415B0E5BC053EBFD463B83434007CE19515A0E5BC05A86938F38834340FCC973D8580E5BC0CB694FC9398343407972F2C7590E5BC0C3CEB9803C834340",-108.22424617499999,39.02522375)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=4; SB=3
    for i,(h0,h1) in enumerate([(0.9, 3.05)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'rect')
            s.win(Bk,t,1.05,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'rect')
            s.win(Rt,t,1.05,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.chimney(CU-W2+2.2,CV,5.4,8.2,1.0,mat='accent')
    s.box(CU-2,CU+2,CV+D2,CV+D2+2.4,0,3.4,mat='wall')
    s.roof_gable(CU-2,CU+2,CV+D2,CV+D2+2.4,3.4,5.6,axis='v',over=0.3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'one-story rustic form/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
