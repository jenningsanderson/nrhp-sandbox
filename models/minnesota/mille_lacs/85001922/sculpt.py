#!/usr/bin/env python3
"""Dunn, Robert C., House (85001922), 708 S. 4th St., Princeton. Evidence: Colonial Revival brick house facing south, 2 stories+basement+attic, balustraded porch fluted Roman Doric columns on brick piers dentilled entablature full front + front third east, hipped roof three large pedimented gables south/east/west, bracketed eaves past two symmetrical front bays + wider east bay, Palladian window front gable, tall chimneys east/west, etched/colored glass. Photo looking northwest viewed. Carriage house/garage separate, not modelled. MATCH: Nearest 6dd27e64 score27.5 dist12.5m area206.9m2 bbox14.1x17.1m assumptive <=25m identity_held; size/form converge, porch projection in outline south. Anchor=footprint ring vertex-mean, never NRHP point. Frame u at 0.0deg, footprint extent 14.1x17.1m, front per body comments. No procedural generator; explicit dimensions from evidence."""
import math,sys
from pathlib import Path
REF="85001922"; NAME='Dunn, Robert C., House'; GERS="6dd27e64-26b5-4b08-9a72-318ab08b9122"
ANG=0.0; EAVE=7.1; TOTAL=10.6; W=14.11; D=17.06; CU=-0.33; CV=0.61
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.3, 0.28, 0.28, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-93.58433624,45.56608425)
FOOTPRINTS=[{'gersId':'6dd27e64-26b5-4b08-9a72-318ab08b9122','version':4,'outline':[[-93.5843237, 45.5661669], [-93.584431, 45.5661664], [-93.5844297, 45.5660462], [-93.5843922, 45.5660464], [-93.5843918, 45.5660126], [-93.5842845, 45.5660132], [-93.5842849, 45.566047], [-93.58425, 45.5660471], [-93.5842511, 45.5661485], [-93.5843235, 45.5661482], [-93.5843237, 45.5661669]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor,footprint_from_wkb,uv_transform,ModelSpec,write_model
PTS=footprint_from_wkb("0103000000010000000b000000c6713b8f656557c0f2c92f2878c8464030f14751676557c00a0cfe2378c84640e913d44b676557c03683ae3374c8464066c28aae666557c05f025c3574c846403d43ddac666557c0dd0fd31973c84640d2c3d0ea646557c05a8ddb1e73c84640fc427eec646557c0dc7f643a74c8464008ac1c5a646557c0713f3b3b74c84640bbc9b95e646557c0f816d68d77c8464031b2648e656557c03ad8518b77c84640c6713b8f656557c0f2c92f2878c84640",-93.58433624,45.56608425)
_T0,_th=uv_transform(ANG)
T=lambda u,v:_T0(u+CU,v+CV)  # centre model on footprint uv bbox centre
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-6.2,6.2,-5.2,7.8,0,EAVE)
    s.roof_hip(-6.2,6.2,-5.2,7.8,EAVE,TOTAL,4.2,over=0.55)
    s.roof_gable(-3.6,3.6,-6.4,1.5,7.0,10.3,axis='v',over=0.45)  # south pedimented gable
    s.roof_gable(1.5,7.4,-2.5,3.5,7.0,9.7,axis='u',over=0.4)  # east gable
#S2
    SF=((6.2,-5.2),(-6.2,-5.2))
    for t in (0.18,0.38,0.62,0.82): s.win(SF,t,1.25,1.1,3.6); s.win(SF,t,1.25,4.5,6.7)
    s.win(SF,0.5,1.5,0.3,3.2,'door')
    s.win((( -1.5,-6.35),(1.5,-6.35)),0.5,1.7,7.55,9.35,'arch')  # Palladian gable window
    for t in (0.22,0.5,0.78): s.win(((6.2,7.8),(6.2,-5.2)),t,1.25,1.1,3.6); s.win(((6.2,7.8),(6.2,-5.2)),t,1.25,4.5,6.7); s.win(((-6.2,-5.2),(-6.2,7.8)),t,1.2,4.5,6.7); s.win(((6.2,7.8),(-6.2,7.8)),t,1.2,1.1,3.6)
#S3
    s.box(-6.6,6.6,-7.9,-5.1,3.75,4.05,mat='roof')  # porch roof front
    s.box(6.1,8.0,-7.9,-1.0,3.75,4.05,mat='roof')  # porch wrap east third
    for u in (-6.1,-3.7,-1.2,1.2,3.7,6.1): s.column(u,-7.55,0.75,3.75,0.16); s.box(u-0.34,u+0.34,-7.9,-7.2,0,0.75,mat='wall')
    for v in (-5.2,-2.6): s.column(7.65,v,0.75,3.75,0.16)
    s.rail(((-6.1,-7.55),(6.1,-7.55)),0.75,1.55,n=17)
    s.band(-6.2,6.2,-5.2,7.8,6.75,7.1,mat='trim',off=0.13)
    s.brackets(((6.2,-5.35),(-6.2,-5.35)),6.75,n=13)
    s.chimney(-5.6,1.2,6.8,11.2,0.95); s.chimney(5.6,1.2,6.8,11.2,0.95)
    s.steps(SF,0.5,w=2.4,top=0.75,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.1m/total 10.6m from nomination form, photo proportion and footprint extent; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
