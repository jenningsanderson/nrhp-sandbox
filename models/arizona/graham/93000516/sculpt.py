#!/usr/bin/env python3
"""Columbine Work Station (93000516), AZ 366 SW of Safford, Coronado NF, Safford.
Evidence: c.1935 Residence 1, wood frame horizontal flushboard concrete foundation, side-gable roof corrugated metal (1987, orig wood shingle), NE gable dormer six-pane window louvered vents, exterior brick chimney SE wall, open NE porch plywood roof four wooden posts, 6/6 windows, panelled door; text Section 7 + photo viewed.
MATCH: chosen GERS 57d5afb5-6b3e-4cc0-9e29-baa163745304 score 25.2 dist 14.8m area 109.5m2 name None. nearest footprint 14.8m, unnamed; barn (2nd contributor) not modelled; identity_held
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=16.5m at -87.8deg, v=6.6m, front +v long side (street side inferred).
Stage-5 fix: attached NE open porch on four posts at front-right, enlarged NE gable dormer facing front, exterior chimney on SE wall, regular 6/6 windows. Modelled block 16.5x6.6 m centred on footprint bbox centre (CU,CV); openings/porch on modelled walls, not footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="93000516"; NAME='Columbine Work Station'; GERS="57d5afb5-6b3e-4cc0-9e29-baa163745304"
ANG=-87.8; EAVE=3.2; TOTAL=5.4; W=16.50; D=6.60  # modelled dims (stage-5), footprint bbox 16.5x6.6 m
WALL=[0.74, 0.64, 0.5, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.25,0.27,0.3,1]; TEXTURE="wood"
ANCHOR=(-109.91367628,32.70363988)
FOOTPRINTS=[{'gersId': '57d5afb5-6b3e-4cc0-9e29-baa163745304', 'version': 1, 'outline': [[-109.9136506, 32.7037004], [-109.9137215, 32.7036981], [-109.9137148, 32.7035491], [-109.9136439, 32.7035514], [-109.9136506, 32.7037004]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000021be5d40797a5bc05017ceda125a4040bb09be697a7a5bc0f0e082c7125a4040c1f7a34d7a7a5bc0abd09be50d5a404027ac4324797a5bc00b07e7f80d5a404021be5d40797a5bc05017ceda125a4040",-109.91367628,32.70363988)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; CU=1.65; CV=-0.67  # footprint bbox centre in uv frame
U0,U1,V0,V1=CU-W2,CU+W2,CV-D2,CV+D2  # modelled walls
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.45)
    s.win(F,0.100,1.0,0.9,2.7)
    s.win(F,0.280,1.0,0.9,2.7)
    s.win(F,0.460,1.0,0.9,2.7)
    s.win(Lf,0.333,0.95,0.9,2.7)
    s.win(Lf,0.667,0.95,0.9,2.7)
    s.win(Rt,0.333,0.95,0.9,2.7)
    s.win(Rt,0.667,0.95,0.9,2.7)
    s.win(Bk,0.167,0.95,0.9,2.7)
    s.win(Bk,0.333,0.95,0.9,2.7)
    s.win(Bk,0.500,0.95,0.9,2.7)
    s.win(Bk,0.667,0.95,0.9,2.7)
    s.win(Bk,0.833,0.95,0.9,2.7)
    s.win(F,0.780,1.15,0.1,2.3,'door')
    s.box(2.25,9.70,V1,V1+1.8,0,0.16,mat='trim')  # NE porch deck
    s.roof_shed_v(2.25,9.70,V1-0.05,V1+1.8,2.72,2.42,over=0.18)  # NE porch roof attached to front wall
    s.column(2.60,V1+1.55,0.16,2.46,0.1)  # one of four porch posts
    s.column(4.85,V1+1.55,0.16,2.46,0.1)  # one of four porch posts
    s.column(7.10,V1+1.55,0.16,2.46,0.1)  # one of four porch posts
    s.column(9.35,V1+1.55,0.16,2.46,0.1)  # one of four porch posts
    s.steps(((2.25,V1+1.8),(9.70,V1+1.8)),0.62,w=1.7,top=0.3,n=2)
    s.dormer(CU+4.6,V1-0.5,'N',3.45,1.5,1.35,1.7)  # NE gable dormer, six-pane window/louvered vents
    s.chimney(U1+0.18,CV-1.4,0,5.9,0.68)  # exterior brick chimney, SE wall
    s.band(U0,U1,V0,V1,EAVE-0.28,EAVE,mat='trim',off=0.07)  # cornice/eaves band on modelled walls
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 5.4m from form stories + photo proportion.",photo_credit="NRHP nomination Photos PDF / Historic Building Form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
