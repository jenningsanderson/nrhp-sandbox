#!/usr/bin/env python3
"""Anderson, R. L., House (87001160), 703 E. Beale, Kingman.
Evidence: R.L. Anderson House, 703 E Beale, only brick bungalow in Kingman MRA: low-pitched hipped roof wide open soffit, exposed roof rafters, decorative false beams under porch gable, partial-width gabled porch on square columns (Text PDF resubmission Section 8 read; Photos PDF facade photo viewed).
MATCH: score38.5 d1.5m area198.6 margin3.2 over 131.6m2 neighbour. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 11.0m at 163.1deg, v depth 15.0m, front facade at +v; openings only on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="87001160"; NAME='Anderson, R. L., House'; GERS="40453068-145f-4d92-909f-0b5c78edb32e"
ANG=163.06; EAVE=3.4; TOTAL=5.2; W=11.0; D=15.0; CU=0.0; CV=0.0
WALL=[0.50, 0.17, 0.11, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.23,0.25,0.27,1]; TEXTURE="brick"
ANCHOR=(-114.04703910,35.18889494)
FOOTPRINTS=[
 {'gersId': '40453068-145f-4d92-909f-0b5c78edb32e', 'version': 4, 'outline': [[-114.0469697, 35.1889462], [-114.0470852, 35.1889747], [-114.0471432, 35.1888181], [-114.0470277, 35.1887895], [-114.0469697, 35.1889462]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ca59338d01835cc00bda9a632f9841400a88a47103835cc0be22ae5230984140a48ee96404835cc0493206312b9841406460788002835cc0022a1c412a984140ca59338d01835cc00bda9a632f984140",-114.04703910,35.18889494)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (hip roof, 1 floor(s))
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,inset=min(W,D)*0.32,over=0.45)
    # Stage 2: openings/features on modelled walls (front bays [0.25, 0.78], door t=0.52, 3 side bays/floor)
    s.win(F,0.25,0.95,1.00,2.70,'rect')
    s.win(F,0.78,0.95,1.00,2.70,'rect')
    s.win(Lf,0.25,0.9,1.00,2.70,'rect')
    s.win(Lf,0.50,0.9,1.00,2.70,'rect')
    s.win(Lf,0.75,0.9,1.00,2.70,'rect')
    s.win(Rt,0.25,0.9,1.00,2.70,'rect')
    s.win(Rt,0.50,0.9,1.00,2.70,'rect')
    s.win(Rt,0.75,0.9,1.00,2.70,'rect')
    s.win(Bk,0.3,0.9,1.00,2.70,'rect'); s.win(Bk,0.7,0.9,1.00,2.70,'rect')
    s.win(F,0.52,1.15,0.25,2.55,'door')
    s.win(Bk,0.5,1.05,0.25,2.45,'door')
    # Stage 3: porch/features/materials refinement
    s.box(-3.41,3.41,V1,V1+2.0,0,0.28,mat='trim')  # porch deck
    s.column(-3.16,V1+1.75,0.28,3.15,0.13)
    s.column(-1.05,V1+1.75,0.28,3.15,0.13)
    s.column(1.05,V1+1.75,0.28,3.15,0.13)
    s.column(3.16,V1+1.75,0.28,3.15,0.13)
    s.roof_gable(-3.41,3.41,V1-0.2,V1+2.2,3.15,4.3,axis='v',over=0.25)
    s.steps(F,0.52,w=2.2,top=0.35,n=2)
    s.brackets(F,3.3,n=10)  # exposed rafter ends
    s.chimney(CU+3.5,CV-2,4.4,6.0,0.65)
    s.band(U0,U1,V0,V1,0.0,0.45,mat='trim',off=0.05)  # foundation band
    # Stage 5 fix (judge largest discrepancy): red brick, full front porch under hip extension on square columns, false beams under porch gable, exposed rafters
    s.box(U0,U1,V1,V1+2.15,0,0.32,mat='trim')  # full front porch deck
    s.roof_hip(U0,U1,V1-0.35,V1+2.55,3.18,4.35,inset=1.9,over=0.35)  # porch under main hip extension
    for _u in (-5.0,-2.5,2.5,5.0): s.box(_u-0.24,_u+0.24,V1+1.72,V1+2.2,0.32,3.18,mat='trim')  # square porch columns
    for _u in (-2.4,-0.8,0.8,2.4): s.box(_u-0.14,_u+0.14,V1+0.55,V1+2.35,3.72,4.02,mat='accent')  # decorative false beams under porch gable
    s.brackets(F,3.36,n=12); s.brackets(Lf,3.36,n=10); s.brackets(Rt,3.36,n=10)  # exposed rafters, wide open soffit
    s.band(U0,U1,V0,V1,0.0,0.65,mat='accent',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.2m from inventory stories/form and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Photos PDF (Arizona inventory form)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
