#!/usr/bin/env python3
"""Welker, James R., House (87002582), 1127 Central, Safford.
Evidence: 1915 Queen Anne Transitional brick/rusticated cast stone 45x30ft, hip roof with dormers asphalt, plain boxed cornice, 1/1 and bay window with leaded glass, single-light door, full-front hip porch three round columns, brick chimney; form+photo viewed (Text not digitized).
MATCH: chosen GERS 291e90fe-0c5c-48e2-bb6a-b4b07dfa2517 score 30.8 dist 25.4m area 164.2m2 name 'James R. Welker House'. named footprint 25.4m south chosen over nearer unnamed; identity_held
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=17.9m at 9.3deg, v=12.6m, front +v long side (street side inferred).
Stage-5 fix: shrunk to 45x30 ft; full-front hip porch on three round columns attached, two front dormers, projecting bay window, brick chimney. Modelled block 13.7x9.1 m centred on footprint bbox centre (CU,CV); openings/porch on modelled walls, not footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="87002582"; NAME='Welker, James R., House'; GERS="291e90fe-0c5c-48e2-bb6a-b4b07dfa2517"
ANG=9.3; EAVE=3.6; TOTAL=6.4; W=13.72; D=9.14  # modelled dims (stage-5), footprint bbox 17.9x12.6 m
WALL=[0.6, 0.38, 0.3, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.25,0.27,0.3,1]; TEXTURE="brick"
ANCHOR=(-109.71094404,32.82650548)
FOOTPRINTS=[{'gersId': '291e90fe-0c5c-48e2-bb6a-b4b07dfa2517', 'version': 2, 'outline': [[-109.710864, 32.82657], [-109.7110422, 32.8265696], [-109.711042, 32.8264852], [-109.7110225, 32.8264852], [-109.7110225, 32.826479], [-109.710968, 32.8264791], [-109.710968, 32.8264695], [-109.7109299, 32.8264696], [-109.7109299, 32.8264786], [-109.7108778, 32.8264788], [-109.7108779, 32.8265183], [-109.7108638, 32.8265183], [-109.710864, 32.82657]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000d7f9b7cb7e6d5bc067edb60bcd694040dbc424b7816d5bc014ef5b08cd69404047054eb6816d5bc063505c44ca694040170e8464816d5bc063505c44ca694040170e8464816d5bc057ea5910ca6940402920ed7f806d5bc0eca93011ca6940402920ed7f806d5bc01cd2a8c0c9694040e88f1fe07f6d5bc0b1917fc1c9694040e88f1fe07f6d5bc004ecfe0cca694040f59c99057f6d5bc02d6bac0eca694040bffc04067f6d5bc0d305065acb694040423ae1ca7e6d5bc0d305065acb694040d7f9b7cb7e6d5bc067edb60bcd694040",-109.71094404,32.82650548)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; CU=-0.43; CV=2.18  # footprint bbox centre in uv frame
U0,U1,V0,V1=CU-W2,CU+W2,CV-D2,CV+D2  # modelled walls
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,4.22,over=0.45)
    s.win(F,0.120,1.0,0.9,2.7)
    s.win(Lf,0.250,0.95,0.9,2.7)
    s.win(Lf,0.500,0.95,0.9,2.7)
    s.win(Lf,0.750,0.95,0.9,2.7)
    s.win(Rt,0.250,0.95,0.9,2.7)
    s.win(Rt,0.500,0.95,0.9,2.7)
    s.win(Rt,0.750,0.95,0.9,2.7)
    s.win(Bk,0.200,0.95,0.9,2.7)
    s.win(Bk,0.400,0.95,0.9,2.7)
    s.win(Bk,0.600,0.95,0.9,2.7)
    s.win(Bk,0.800,0.95,0.9,2.7)
    s.win(F,0.340,1.15,0.1,2.3,'door')
    s.box(-7.02,6.15,V1,V1+1.85,0,0.18,mat='trim')  # porch deck attached to front wall
    s.roof_hip(-7.02,6.15,V1-0.05,V1+1.85,2.86,3.5,1.55,over=0.22)  # porch hip roof attached to front wall
    s.column(-6.72,V1+1.57,0.18,2.88,0.13)  # porch column under porch roof edge
    s.column(-0.43,V1+1.57,0.18,2.88,0.13)  # porch column under porch roof edge
    s.column(5.85,V1+1.57,0.18,2.88,0.13)  # porch column under porch roof edge
    s.steps(((-7.02,V1+1.85),(6.15,V1+1.85)),0.5,w=2.0,top=0.3,n=2)
    s.dormer(CU-3.4,V1-0.55,'N',3.85,1.15,1.25,1.5)  # documented dormer, facing front slope
    s.dormer(CU+3.4,V1-0.55,'N',3.85,1.15,1.25,1.5)  # documented dormer, facing front slope
    s.box(CU+3.55,CU+5.75,V1,V1+0.85,0,2.95,mat='wall')  # projecting bay window
    s.roof_hip(CU+3.55,CU+5.75,V1,V1+0.85,2.95,3.55,0.8,over=0.18)
    s.win(((CU+3.55,V1+0.85),(CU+5.75,V1+0.85)),0.5,1.5,0.85,2.65)  # leaded bay window
    s.win(((CU+5.75,V1+0.85),(CU+5.75,V1)),0.5,0.6,0.85,2.65)
    s.chimney(CU+-2.2,CV+0,3.00,7.0,0.65)  # documented chimney
    s.band(U0,U1,V0,V1,EAVE-0.28,EAVE,mat='trim',off=0.07)  # cornice/eaves band on modelled walls
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.2m from form stories + photo proportion.",photo_credit="NRHP nomination Photos PDF / Historic Building Form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
