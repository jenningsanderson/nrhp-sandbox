#!/usr/bin/env python3
"""Pleasant Valley School (90002182), 1901 S. Sangre Rd., Stillwater.
Evidence: Pleasant Valley School 1899 one-room wood-frame National idiom, native stone foundation, rectangular symmetrical facade 24ft6in x 40ft6in, 23ft3in high, pedimented gable entry porch north, shed lean-to rear 1907, front-gable red cedar shingle roof, small ridge chimney south, bell cupola north with returned bell, tall narrow side windows. Text read, photo viewed.
MATCH: point-in score90 area117.5 9x13m vs documented 7.5x12.3m + porch/lean-to. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.0m at -89.4deg, v depth 9.0m, front facade at +v (bearing 0).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="90002182"; NAME='Pleasant Valley School'; GERS="e7344844-2ff0-46e1-bdce-7079e99d6a6c"
ANG=-89.43; EAVE=4.4; TOTAL=7.1; W=13.04; D=9.04
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.48, 0.3, 0.24, 1]; ACCENT=[0.35, 0.38, 0.36, 1]; TEXTURE="wood"
ANCHOR=(-97.10465443,36.10069605)
FOOTPRINTS=[{'gersId': 'e7344844-2ff0-46e1-bdce-7079e99d6a6c', 'version': 2, 'outline': [[-97.1046049, 36.1007553], [-97.1047053, 36.1007546], [-97.1047039, 36.1006368], [-97.1046036, 36.1006375], [-97.1046049, 36.1007553]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001620c0d8b14658c00833b78ce50c4240f2cddb7db34658c0f6f5d786e50c4240e090fc77b34658c01563aaaae10c4240cf424cd3b14658c027a089b0e10c42401620c0d8b14658c00833b78ce50c4240",-97.10465443,36.10069605)
T,_th=uv_transform(ANG)
U0=-6.52; U1=6.52; V0=-4.52; V1=4.52; CU=(U0+U1)/2; CV=(V0+V1)/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0+W*.08,U1-W*.08,V0+D*.10,V1-D*.08,0,EAVE)
    s.roof_gable(U0+W*.08,U1-W*.08,V0+D*.10,V1-D*.08,EAVE,TOTAL,axis='v',over=.45)
    s.walls(U0+W*.16,U1-W*.16,V0,V0+D*.10,0,2.9)
    s.roof_shed_v(U0+W*.13,U1-W*.13,V0,V0+D*.10,2.75,3.35,over=.2)
    # Stage 2: openings/features
    s.win(F,.5,1.05,.3,2.9,'door')
    for t in (.2,.8): s.win(F,t,.8,1.5,3.3)
    for seg in (Lf,Rt):
        for t in (.22,.42,.62,.82): s.win(seg,t,.8,1.5,3.4)
    s.win(Bk,.5,.95,.2,2.7,'door')
    # Stage 3: materials/refinement
    s.roof_gable(CU-1.35,CU+1.35,V1-D*.08,V1+D*.06,3.15,4.15,axis='v',over=.2)
    s.column(CU-1.1,V1, .3,3.2,.1); s.column(CU+1.1,V1,.3,3.2,.1)
    s.box(CU-.55,CU+.55,V1-D*.30,V1-D*.08,TOTAL-.7,TOTAL+.75,mat='wall')
    s.pyramid(CU,V1-D*.19,.8,.55,TOTAL+.75,TOTAL+1.55,mat='roof')
    s.chimney(CU,V0+D*.22,6.2,7.7,.6)
    s.band(U0+W*.08,U1-W*.08,V0+D*.10,V1-D*.08,.0,.5,mat='trim',off=.07)
    s.steps(F,.5,w=2.0,top=.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 7.1m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
