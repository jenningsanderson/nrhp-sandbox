#!/usr/bin/env python3
"""Ridgeway, David, House (87002576), 928 Central, Safford.
Evidence: 1905 Queen Anne cut stone 40ft wide, gable roof asphalt boxed cornice, double windows each side of entry with transom, open porch turned wood posts shed roof, decorative wood pediment; form+photo viewed (Text not digitized).
MATCH: chosen GERS 0a6a0fcc-5a88-4505-8f31-a511bdc5ee22 score 43.8 dist 13.7m area 137.5m2 name 'David Ridgeway House'. Score>=34 with margin.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=12.3m at 0.5deg, v=11.2m, front +v long side (street side inferred).
Stage-5 fix: attached open porch shed roof on five turned posts within porch span; decorative pediment over porch; double windows each side of entry. Modelled block 12.3x11.2 m centred on footprint bbox centre (CU,CV); openings/porch on modelled walls, not footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="87002576"; NAME='Ridgeway, David, House'; GERS="0a6a0fcc-5a88-4505-8f31-a511bdc5ee22"
ANG=0.5; EAVE=3.6; TOTAL=6.4; W=12.30; D=11.20  # modelled dims (stage-5), footprint bbox 12.3x11.2 m
WALL=[0.68, 0.6, 0.5, 1]; ROOF=[0.42, 0.37, 0.31, 1]; ACCENT=[0.25,0.27,0.3,1]; TEXTURE="stone"
ANCHOR=(-109.71154552,32.82928236)
FOOTPRINTS=[{'gersId': '0a6a0fcc-5a88-4505-8f31-a511bdc5ee22', 'version': 2, 'outline': [[-109.7114936, 32.8293234], [-109.7116245, 32.8293224], [-109.7116234, 32.8292208], [-109.7114925, 32.8292218], [-109.7114936, 32.8293234]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000dd4731c896d5bc05d67e844276a404012a27c418b6d5bc08deb843c276a40405f84df3c8b6d5bc0dc943ce8236a40405bb6d617896d5bc0ac10a0f0236a40400dd4731c896d5bc05d67e844276a4040",-109.71154552,32.82928236)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; CU=-1.22; CV=-1.12  # footprint bbox centre in uv frame
U0,U1,V0,V1=CU-W2,CU+W2,CV-D2,CV+D2  # modelled walls
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.45)
    s.win(F,0.150,0.82,0.9,2.7)
    s.win(F,0.250,0.82,0.9,2.7)
    s.win(F,0.750,0.82,0.9,2.7)
    s.win(F,0.850,0.82,0.9,2.7)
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
    s.box(-6.88,4.43,V1,V1+1.85,0,0.18,mat='trim')  # porch deck attached to front wall
    s.roof_shed_v(-6.88,4.43,V1-0.05,V1+1.85,3.12,2.82,over=0.2)  # porch shed roof attached to front wall
    s.roof_gable(CU-1.7,CU+1.7,V1+0.15,V1+1.95,3.0,3.85,axis='v',over=0.18)  # decorative wood pediment over porch
    s.win(((CU-1.7,V1+1.95),(CU+1.7,V1+1.95)),0.5,0.55,3.18,3.72,'disc')  # pediment detail in pediment plane
    s.column(-6.58,V1+1.57,0.18,2.84,0.13)  # porch column under porch roof edge
    s.column(-3.90,V1+1.57,0.18,2.84,0.13)  # porch column under porch roof edge
    s.column(-1.22,V1+1.57,0.18,2.84,0.13)  # porch column under porch roof edge
    s.column(1.45,V1+1.57,0.18,2.84,0.13)  # porch column under porch roof edge
    s.column(4.13,V1+1.57,0.18,2.84,0.13)  # porch column under porch roof edge
    s.steps(((-6.88,V1+1.85),(4.43,V1+1.85)),0.5,w=2.0,top=0.3,n=2)
    s.chimney(CU+1.6,CV+0,3.00,7.0,0.6)  # documented chimney
    s.band(U0,U1,V0,V1,EAVE-0.28,EAVE,mat='trim',off=0.07)  # cornice/eaves band on modelled walls
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.4m from form stories + photo proportion.",photo_credit="NRHP nomination Photos PDF / Historic Building Form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
