#!/usr/bin/env python3
"""House at 611 Third Avenue (87002568), 611 Third Ave., Safford.
Evidence: 1900 Queen Anne adobe stucco 30x25ft, gable with cross gable asphalt shingle, plain boxed cornice, 2/2 windows in pairs, single-light door, small shed roof over corner entry, decorative vents/shingle pediment, central brick chimney; form+photo viewed (Text not digitized).
MATCH: chosen GERS 84b9ed0d-e8ae-4abc-b840-5d38bdd9bc6b score 86.2 dist 18.8m area 152.5m2 name 'House at 611 Third Avenue'. nearest point-in candidate is Woman's Club (87002586) explicitly rejected; named footprint chosen
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=18.0m at -1.8deg, v=11.6m, front +v long side (street side inferred).
Stage-5 fix: shrunk to 30x25 ft; steep front gable + perpendicular cross gable, paired 2/2 windows, shed roof over corner entry on one post, central chimney, gable vent. Modelled block 9.1x7.6 m centred on footprint bbox centre (CU,CV); openings/porch on modelled walls, not footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="87002568"; NAME='House at 611 Third Avenue'; GERS="84b9ed0d-e8ae-4abc-b840-5d38bdd9bc6b"
ANG=-1.8; EAVE=3.4; TOTAL=6.9; W=9.14; D=7.62  # modelled dims (stage-5), footprint bbox 18.0x11.6 m
WALL=[0.78, 0.7, 0.58, 1]; ROOF=[0.45, 0.4, 0.34, 1]; ACCENT=[0.25,0.27,0.3,1]; TEXTURE="stucco"
ANCHOR=(-109.70969614,32.83283695)
FOOTPRINTS=[{'gersId': '84b9ed0d-e8ae-4abc-b840-5d38bdd9bc6b', 'version': 2, 'outline': [[-109.7097391, 32.8328383], [-109.7097975, 32.8328384], [-109.7097976, 32.8327845], [-109.7096463, 32.8327844], [-109.7096463, 32.8327903], [-109.7096072, 32.8327903], [-109.7096071, 32.8328622], [-109.7096479, 32.8328622], [-109.7096479, 32.8328853], [-109.7097174, 32.8328854], [-109.7097174, 32.8328604], [-109.709739, 32.8328604], [-109.7097391, 32.8328383]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000051cc8b5d6c6d5bc099ad06729a6a404015527e526d6d5bc02e6ddd729a6a4040e0b1e9526d6d5bc0d00eb8ae986a40408e8e50d86a6d5bc03b4fe1ad986a40408e8e50d86a6d5bc088765fdf986a4040644051346a6d5bc088765fdf986a40409ae0e5336a6d5bc08d89833a9b6a4040348b06df6a6d5bc08d89833a9b6a4040348b06df6a6d5bc0da684afc9b6a4040bd9987026c6d5bc06f2821fd9b6a4040bd9987026c6d5bc016116a2b9b6a4040876c205d6c6d5bc016116a2b9b6a404051cc8b5d6c6d5bc099ad06729a6a4040",-109.70969614,32.83283695)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; CU=-0.50; CV=-0.30  # footprint bbox centre in uv frame
U0,U1,V0,V1=CU-W2,CU+W2,CV-D2,CV+D2  # modelled walls
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.45)
    s.roof_gable(U0,U1,CV+0-2.2,CV+0+2.2,EAVE,6.5,axis='u',over=0.35)  # cross gable, perpendicular axis
    s.win(F,0.200,1.0,0.9,2.7)
    s.win(F,0.500,1.0,0.9,2.7)
    s.win(F,0.132,0.82,0.9,2.7)
    s.win(F,0.268,0.82,0.9,2.7)
    s.win(F,0.432,0.82,0.9,2.7)
    s.win(F,0.568,0.82,0.9,2.7)
    s.win(Lf,0.333,0.95,0.9,2.7)
    s.win(Lf,0.667,0.95,0.9,2.7)
    s.win(Rt,0.333,0.95,0.9,2.7)
    s.win(Rt,0.667,0.95,0.9,2.7)
    s.win(Bk,0.250,0.95,0.9,2.7)
    s.win(Bk,0.500,0.95,0.9,2.7)
    s.win(Bk,0.750,0.95,0.9,2.7)
    s.win(F,0.840,1.15,0.1,2.3,'door')
    s.roof_shed_v(1.56,3.66,V1,V1+1.25,2.78,2.5,over=0.15)  # shed roof over corner entry
    s.column(3.49,V1+1.05,0,2.52,0.1)
    s.steps(F,0.84,w=1.6,top=0.32,n=2)
    s.win(F,0.5,0.58,4.6,5.35,'disc')  # decorative vent in front gable plane
    s.chimney(CU+0,CV+0,2.80,7.5,0.62)  # documented chimney
    s.band(U0,U1,V0,V1,EAVE-0.28,EAVE,mat='trim',off=0.07)  # cornice/eaves band on modelled walls
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.0m from form stories + photo proportion.",photo_credit="NRHP nomination Photos PDF / Historic Building Form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
