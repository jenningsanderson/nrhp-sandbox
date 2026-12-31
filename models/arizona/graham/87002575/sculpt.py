#!/usr/bin/env python3
"""Packer, Alonzo Hamilton, House (87002575), 1203 Central, Safford.
Evidence: 1892 Queen Anne painted brick 30x25ft, rolled hip roof wood shingle, plain boxed cornice, 1/1 windows under segmental arches, single-light central entry curvilinear leaded transom, full-front hip porch four Corinthian columns jigsaw balustrade, cast-stone quoins, diamond lattice attic vent; form+photo viewed (Text not digitized).
MATCH: chosen GERS 66e1c03d-7ace-4f48-bbae-71ae6d7cded2 score 46.0 dist 12.8m area 153.4m2 name 'Alonzo Hamilton Packer House'. 2 contributing; separate garage not modelled
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=16.4m at 30.5deg, v=16.2m, front +v long side (street side inferred).
Stage-5 fix: shrunk to 30x25 ft; full-front hip porch on four columns with balustrade attached, segmental-arch windows, cast-stone quoins, diamond vent in front pediment; unevidenced chimney removed. Modelled block 9.1x7.6 m centred on footprint bbox centre (CU,CV); openings/porch on modelled walls, not footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="87002575"; NAME='Packer, Alonzo Hamilton, House'; GERS="66e1c03d-7ace-4f48-bbae-71ae6d7cded2"
ANG=30.5; EAVE=3.6; TOTAL=6.0; W=9.14; D=7.62  # modelled dims (stage-5), footprint bbox 16.4x16.2 m
WALL=[0.78, 0.72, 0.64, 1]; ROOF=[0.44, 0.38, 0.32, 1]; ACCENT=[0.25,0.27,0.3,1]; TEXTURE="brick"
ANCHOR=(-109.71097724,32.82606235)
FOOTPRINTS=[{'gersId': '66e1c03d-7ace-4f48-bbae-71ae6d7cded2', 'version': 2, 'outline': [[-109.7109223, 32.8261026], [-109.711026, 32.8261018], [-109.7110259, 32.8260933], [-109.7110445, 32.8260931], [-109.7110437, 32.8260079], [-109.7110227, 32.826008], [-109.7110226, 32.8259952], [-109.7108982, 32.8259961], [-109.7108992, 32.8260927], [-109.7109222, 32.8260925], [-109.7109223, 32.8261026]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000d01f3fc07f6d5bc0fe11e1babd694040c4263273816d5bc058152bb4bd694040f9c6c672816d5bc0ec78dd6cbd6940400b60cac0816d5bc0c3f92f6bbd694040b8616fbd816d5bc06b5e7aa0ba694040accd5a65816d5bc0001e51a1ba694040e26def64816d5bc09553f135ba69404042f2295b7f6d5bc0d00f7e3dba6940402ab05b5f7f6d5bc06ffbd467bd69404006c0d3bf7f6d5bc0467c2766bd694040d01f3fc07f6d5bc0fe11e1babd694040",-109.71097724,32.82606235)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; CU=-0.21; CV=-1.97  # footprint bbox centre in uv frame
U0,U1,V0,V1=CU-W2,CU+W2,CV-D2,CV+D2  # modelled walls
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,3.46,over=0.45)
    s.roof_gable(CU-2.1,CU+2.1,V1-2.3,V1+0.3,EAVE-0.15,EAVE+1.55,axis='v',over=0.25)  # front pediment/cross gable
    s.win(((CU-2.1,V1+0.3),(CU+2.1,V1+0.3)),0.5,0.62,EAVE+0.35,EAVE+1.05,'disc')  # pediment vent, in pediment plane
    s.win(F,0.200,1.0,0.9,2.7,'arch')
    s.win(F,0.800,1.0,0.9,2.7,'arch')
    s.win(Lf,0.333,0.95,0.9,2.7,'arch')
    s.win(Lf,0.667,0.95,0.9,2.7,'arch')
    s.win(Rt,0.333,0.95,0.9,2.7,'arch')
    s.win(Rt,0.667,0.95,0.9,2.7,'arch')
    s.win(Bk,0.250,0.95,0.9,2.7,'arch')
    s.win(Bk,0.500,0.95,0.9,2.7,'arch')
    s.win(Bk,0.750,0.95,0.9,2.7,'arch')
    s.win(F,0.500,1.15,0.1,2.3,'door')
    s.box(-4.60,4.18,V1,V1+1.85,0,0.18,mat='trim')  # porch deck attached to front wall
    s.roof_hip(-4.60,4.18,V1-0.05,V1+1.85,2.86,3.5,1.55,over=0.22)  # porch hip roof attached to front wall
    s.column(-4.30,V1+1.57,0.18,2.88,0.13)  # porch column under porch roof edge
    s.column(-1.57,V1+1.57,0.18,2.88,0.13)  # porch column under porch roof edge
    s.column(1.15,V1+1.57,0.18,2.88,0.13)  # porch column under porch roof edge
    s.column(3.88,V1+1.57,0.18,2.88,0.13)  # porch column under porch roof edge
    s.rail(((-4.60,V1+1.75),(-1.06,V1+1.75)),0.18,1.0,n=8)  # jigsaw balustrade substitute
    s.rail(((0.64,V1+1.75),(4.18,V1+1.75)),0.18,1.0,n=8)
    s.steps(((-4.60,V1+1.85),(4.18,V1+1.85)),0.5,w=2.0,top=0.3,n=2)
    s.box(U0-0.14,U0+0.14,V1-0.14,V1+0.14,0,EAVE,mat='trim')  # cast-stone quoin corner
    s.box(U1-0.14,U1+0.14,V1-0.14,V1+0.14,0,EAVE,mat='trim')  # cast-stone quoin corner
    s.box(U0-0.14,U0+0.14,V0-0.14,V0+0.14,0,EAVE,mat='trim')  # cast-stone quoin corner
    s.box(U1-0.14,U1+0.14,V0-0.14,V0+0.14,0,EAVE,mat='trim')  # cast-stone quoin corner
    s.band(U0,U1,V0,V1,EAVE-0.28,EAVE,mat='trim',off=0.07)  # cornice/eaves band on modelled walls
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.0m from form stories + photo proportion.",photo_credit="NRHP nomination Photos PDF / Historic Building Form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
