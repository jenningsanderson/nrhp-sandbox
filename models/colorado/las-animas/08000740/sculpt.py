#!/usr/bin/env python3
"""White School (08000740), Jct. of Co. Rd. 191 and Co. Rd. 30, Kim, Colorado.
Evidence: Section 7 read, Photos PDF not digitized (text-only): one-story rectangular stone rural school gable roof central entry gabled end, large double-hung windows grouped south side, WPA stone addition/barn context.
MATCH: score38 dist2m; 180m2/19x9.4m incl addition.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 1.7deg, W=19.0m D=9.4m centred CU=0.0 CV=0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="08000740"; NAME='White School'; GERS="dd2727e9-c11b-408c-92c9-5a84194db32c"
ANG=1.7; EAVE=3.4; TOTAL=5.8; W=19.0; D=9.4; CU=0.0; CV=0.0
WALL=[0.76, 0.66, 0.52, 1]; ROOF=[0.5, 0.52, 0.5, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='sandstone'
ANCHOR=(-103.40920885,37.2062856)
FOOTPRINTS=[
 {'gersId': 'dd2727e9-c11b-408c-92c9-5a84194db32c', 'version': 4, 'outline': [[-103.4093145, 37.2062404], [-103.4091001, 37.2062454], [-103.4091032, 37.2063308], [-103.4093176, 37.2063258], [-103.4093145, 37.2062404]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000D4D1713532DA59C0968EDE15669A424095922FB22EDA59C0A8F9CF3F669A4240182C30BF2EDA59C02A14330C699A4240576B724232DA59C018A941E2689A4240D4D1713532DA59C0968EDE15669A4240",-103.40920885,37.2062856)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='v',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=4
    for i,(h0,h1) in enumerate([(0.9, 2.85)]):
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
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'one-story school form.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
