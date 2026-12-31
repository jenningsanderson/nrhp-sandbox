#!/usr/bin/env python3
"""Wilson, J. Mark, House (87002585), 712 Relation, Safford.
Evidence: 1929 Cottage Bungalow/Period Revival brick 1.5 stories 40x30ft, steep gable with cross gable wood shingle, projecting eaves exposed rafters, double-hung sash, random ashlar stone arch with keystone, lancet-shaped brick gable vent, no porch; form+photo viewed (Text not digitized).
MATCH: chosen GERS d2d35d08-fa81-4c14-bcc1-39c914fdcacc score 30.2 dist 25.6m area 208.0m2 name 'J. Mark Wilson House'. named footprint 25.6m south chosen over nearer unnamed incl. 29.8m2 shed; identity_held
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=18.9m at 75.2deg, v=18.5m, front +v long side (street side inferred).
Stage-5 fix: shrunk to 40x30 ft; steep cross-gabled silhouette, stone arch entry, lancet gable vent in cross-gable plane; no porch (documented), unevidenced chimney removed. Modelled block 12.2x9.1 m centred on footprint bbox centre (CU,CV); openings/porch on modelled walls, not footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="87002585"; NAME='Wilson, J. Mark, House'; GERS="d2d35d08-fa81-4c14-bcc1-39c914fdcacc"
ANG=75.2; EAVE=3.8; TOTAL=7.6; W=12.19; D=9.14  # modelled dims (stage-5), footprint bbox 18.9x18.5 m
WALL=[0.58, 0.36, 0.28, 1]; ROOF=[0.4, 0.34, 0.28, 1]; ACCENT=[0.25,0.27,0.3,1]; TEXTURE="brick"
ANCHOR=(-109.71588194,32.82430720)
FOOTPRINTS=[{'gersId': 'd2d35d08-fa81-4c14-bcc1-39c914fdcacc', 'version': 2, 'outline': [[-109.7158396, 32.8243642], [-109.7159753, 32.8243652], [-109.7159757, 32.8243262], [-109.7159612, 32.8243261], [-109.7159623, 32.8242145], [-109.7158551, 32.8242137], [-109.7158545, 32.8242753], [-109.7157993, 32.8242749], [-109.7157987, 32.8243273], [-109.71584, 32.8243276], [-109.7158396, 32.8243642]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000a1cbe550d06d5bc0217f1fc4846940409a8f108ad26d5bc0f2fa82cc84694040c40ebe8bd26d5bc0341e5b85836940401dcdec4ed26d5bc09f5e848483694040d0ea8953d26d5bc0ca3159dc7f69404030cbe891d06d5bc02435a3d57f694040728c648fd06d5bc0463360da81694040fbffdda7cf6d5bc0f33405d7816940403cc159a5cf6d5bc09959958e83694040cb4a9352d06d5bc05798199183694040a1cbe550d06d5bc0217f1fc484694040",-109.71588194,32.82430720)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; CU=-2.36; CV=0.85  # footprint bbox centre in uv frame
U0,U1,V0,V1=CU-W2,CU+W2,CV-D2,CV+D2  # modelled walls
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.45)
    s.roof_gable(CU+0-2.4,CU+0+2.4,V0,V1,EAVE,7.25,axis='v',over=0.35)  # cross gable, perpendicular axis
    s.win(F,0.180,1.0,0.9,2.7)
    s.win(F,0.820,1.0,0.9,2.7)
    s.win(F,0.129,0.82,0.9,2.7)
    s.win(F,0.231,0.82,0.9,2.7)
    s.win(F,0.769,0.82,0.9,2.7)
    s.win(F,0.871,0.82,0.9,2.7)
    s.win(Lf,0.250,0.95,0.9,2.7)
    s.win(Lf,0.500,0.95,0.9,2.7)
    s.win(Lf,0.750,0.95,0.9,2.7)
    s.win(Rt,0.250,0.95,0.9,2.7)
    s.win(Rt,0.500,0.95,0.9,2.7)
    s.win(Rt,0.750,0.95,0.9,2.7)
    s.win(Bk,0.250,0.95,0.9,2.7)
    s.win(Bk,0.500,0.95,0.9,2.7)
    s.win(Bk,0.750,0.95,0.9,2.7)
    s.win(F,0.500,1.15,0.1,2.3,'door')
    s.steps(F,0.5,w=1.9,top=0.32,n=2)
    s.win(F,0.5,1.55,2.35,3.35,'arch')  # random-ashlar stone arch with keystone over entry
    s.win(((CU-2.4,V1),(CU+2.4,V1)),0.5,0.62,4.7,6.15,'gothic')  # lancet brick gable vent
    s.band(U0,U1,V0,V1,EAVE-0.28,EAVE,mat='trim',off=0.07)  # cornice/eaves band on modelled walls
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 7.0m from form stories + photo proportion.",photo_credit="NRHP nomination Photos PDF / Historic Building Form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
