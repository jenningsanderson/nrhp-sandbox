#!/usr/bin/env python3
"""Bethelhem Lutheran Church (82002928), Off Co. Hwy. 12, Aitkin.
Evidence: 1897 Swedish Evangelical Lutheran Bethlehem Church: rectangular clapboard, stone foundation, steep gable roof/chimney west, double-hung pointed-upper-sash windows evenly E/W, semipolygonal rear apse, extended square tower/louvered belfry/octagonal spire/cross, double-door arched transom at tower base, large circular window above entrance, decorative shingles tower upper, c.1938 gable kitchen east. Photo viewed. Fellowship hall separate footprint not modelled.
MATCH: chosen candidate idx0 score 111.8 dist 0.0m area 165.9m2 margin_vs_other 65.0 sources OpenStreetMap name=Bethlehem Lutheran Church ELCA; footprint 18.4x13.2m at 90deg. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 18.4m at 90deg, v depth 13.2m, centre offset (-0.45,-0.4).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82002928"; NAME='Bethelhem Lutheran Church'; GERS="58efa108-266e-4b8e-9a11-37676f7ae82d"
ANG=90; EAVE=4.6; TOTAL=13.5; W=18.4; D=13.2; CU=-0.45; CV=-0.4
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.55, 0.45, 0.35, 1]; TEXTURE="clapboard"
ANCHOR=(-93.61663434,46.47607230)
FOOTPRINTS=[{'gersId': '58efa108-266e-4b8e-9a11-37676f7ae82d', 'version': 1, 'outline': [[-93.616543, 46.4760921], [-93.6165443, 46.4761281], [-93.6166113, 46.476127], [-93.6166272, 46.4761514], [-93.6166785, 46.4761502], [-93.6166945, 46.476127], [-93.6167152, 46.4761267], [-93.6167113, 46.4760096], [-93.6166733, 46.4760102], [-93.6166724, 46.4759851], [-93.6166229, 46.4759859], [-93.6166238, 46.4760134], [-93.6165802, 46.4760141], [-93.6165828, 46.4760914], [-93.616543, 46.4760921]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000f964c570756757c026b1ff95f03c474041423976756757c0721afdc3f13c474005f63d8f766757c00ddfc2baf13c4740bd74eed1766757c0e9787187f23c47405e6919a9776757c0ef7d607df23c4740e04735ec776757c00ddfc2baf13c47408dbc0743786757c04fa03eb8f13c4740b724ac32786757c0804af0e1ed3c474040f44993776757c0fdc7f8e6ed3c47402296838f776757c010f16a14ed3c4740bd5de5bf766757c0b6ed201bed3c4740dbbbabc3766757c098bad001ee3c47401d97cc0c766757c0aaf7af07ee3c4740ac51b417766757c014742090f03c4740f964c570756757c026b1ff95f03c4740",-93.61663434,46.47607230)
_T,_th=uv_transform(ANG)
def T(u,v):
    x,y=_T(u,v); cx,cy=_T(CU,CV); return [x+cx,y+cy]
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2+2.5,W2-1.5,-3.4,3.4,0,EAVE); s.roof_gable(-W2+2.5,W2-1.5,-3.4,3.4,EAVE,8.2,axis='u',over=0.35)  # nave, u=north
    s.walls(-W2,-W2+3.2,-2.0,2.0,0,9.2); s.cone(-W2+1.6,0,2.35,9.2,12.8,seg=8)  # tower+belfry+octagonal spire
    s.prism([(W2-1.5,-2.4),(W2+0.6,-1.4),(W2+0.9,0),(W2+0.6,1.4),(W2-1.5,2.4)],0,4.0,mat='wall',cap='roof')  # apse
    # Stage 2: openings/features
    for seg in (F,Bk):
        for t in (0.35,0.55,0.75): s.win(seg,t,0.95,1.5,3.9,'gothic')
    s.win(Lf,0.5,1.7,0.15,3.1,'door'); s.win(Lf,0.5,1.7,4.6,6.3,'disc')
    for t in (0.3,0.7): s.win(Lf,t,0.75,7.3,8.8,'gothic')
    # Stage 3: materials/refinement
    s.column(-W2+1.6,0,12.8,14.1,0.07,mat='trim'); s.box(-W2+1.15,-W2+2.05,-0.06,0.06,13.55,13.7,mat='trim')  # cross
    s.band(-W2,-W2+3.2,-2.0,2.0,6.6,9.2,mat='trim',off=0.05)  # decorative-shingle tower upper (palette)
    s.walls(-1,3.5,-6.2,-3.4,0,3.4); s.roof_gable(-1,3.5,-6.2,-3.4,3.4,5.0,axis='u',over=0.25)  # east kitchen approx
    s.chimney(1.5,2.6,5.2,8.8,0.65); s.steps(Lf,0.5,w=2.0,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 13.5m from nomination form + photo proportion; Overture height None noted not solely relied on.",photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
