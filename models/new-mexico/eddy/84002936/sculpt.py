#!/usr/bin/env python3
"""Ross, Dr. Robert M., House (84002936), 1002 S. Roselawn Ave., Artesia.
Evidence read/viewed: NPS nomination Section 7 read; Photos PDF viewed (looking southwest, east side). Dr Robert M. Ross House c.1904 1.5-story gabled cottage artificial stone Queen Anne, shed dormers north+south, bay window east end, porch inset NE corner, rectangular plan shingled roof/gables/dormers/bay, double-hung multi-pane upper, flared eaves, rock-face blocks rusticated quoins belt course sill level, open-work porch/terrace rail east, smooth lintels painted white, gazebo SE excluded.
MATCH: Score 36.7 (>=34), 255m2 ML footprint 3.3m SW of point west side S. Roselawn even address front east (road evidence), E-W long trace converging with bay east/porch NE. Anchor unverified.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along front facade at -90deg, v outward to front (+v = front);
model envelope 11.1x21.0m centred at offset (0.0,0.0) from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84002936"; NAME='Ross, Dr. Robert M., House'; GERS="90062054-b29f-481e-9ff5-f783906923b9"
ANG=-90; EAVE=4.0; TOTAL=7.4; W=11.1; D=21.0
OU=0.0; OV=0.0
WALL=[0.86, 0.84, 0.78, 1]; ROOF=[0.48, 0.46, 0.44, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="ashlar"
ANCHOR=(-104.40019165,32.831474325)
FOOTPRINTS=[
 {'gersId': '90062054-b29f-481e-9ff5-f783906923b9', 'version': 4, 'outline': [[-104.4003148, 32.831527], [-104.4003178, 32.831427], [-104.4000685, 32.8314216], [-104.4000655, 32.8315217]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b586f7c19e195ac0d95e0b7a6f6a40406dc08cce9e195ac075012f336c6a40403aeae8b89a195ac01098e2056c6a404081b053ac9a195ac009b5954d6f6a4040b586f7c19e195ac0d95e0b7a6f6a4040",-104.40019165,32.831474325)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0=OU-W2; U1=OU+W2; V0=OV-D2; V1=OV+D2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0+6.2,V1-2.0,0,EAVE)  # cottage core: front portion of the oversize trace
    s.roof_gable(U0,U1,V0+6.2,V1-2.0,EAVE,TOTAL,axis='v',over=0.55)
    s.walls(U0+0.9,U1-0.9,V0+2.2,V0+6.2,0,3.0,mat='roof')  # rear tail demoted: lower, inset, muted
    s.roof_gable(U0+0.9,U1-0.9,V0+2.2,V0+6.2,3.0,4.45,axis='v',over=0.3,gable='roof')
    s.prism([(U0+2.4,V1-2.0),(U1-2.4,V1-2.0),(U1-2.9,V1),(U0+2.9,V1)],0,3.5,mat='wall')  # east bay window, angled sides
    s.roof_hip(U0+2.4,U1-2.4,V1-2.0,V1,3.5,4.25,1.0,over=0.22)  # shingled bay roof
    s.win(F,0.5,1.3,1.0,2.9); s.win(F,0.33,0.8,1.0,2.9); s.win(F,0.67,0.8,1.0,2.9)
    Lf=((U0,V0+6.2),(U0,V1-2.0)); Rt=((U1,V1-2.0),(U1,V0+6.2))  # core side walls only
    s.win(Rt,0.16,1.2,0.2,2.9,'door')
    for t in (0.38,0.62,0.86):
        s.win(Lf,t,1.05,1.0,2.9); s.win(Rt,t,1.05,1.0,2.9)
    for t in (0.35,0.65): s.win(((U1-0.9,V0+2.2),(U0+0.9,V0+2.2)),t,0.85,1.05,2.45)  # small sash on demoted tail
    s.box(U0+1.2,U1-1.2,V1-3.4,V1-2.0,4.55,6.15,mat='wall')
    s.roof_shed_v(U0+1.2,U1-1.2,V1-3.4,V1-2.0,6.15,6.55)
    for t in (0.3,0.5,0.7): s.win(((U0+1.2,V1-2.0),(U1-1.2,V1-2.0)),t,1.0,4.85,5.95)
    s.band(U0,U1,V0+6.2,V1-2.0,0.9,1.1,mat='trim',off=0.07)  # belt course, core only
    s.box(U1-2.6,U1+0.9,V1-4.6,V1-2.0,0,0.4,mat='trim')  # inset NE corner porch floor
    s.box(U1-2.75,U1+1.05,V1-4.75,V1-1.85,3.0,3.32,mat='roof')  # porch roof
    for cu,cv in ((U1+0.55,V1-4.25),(U1+0.55,V1-2.35),(U1-2.25,V1-2.35)):
        s.column(cu,cv,0.4,3.0,0.12)
    s.rail(((U1+0.6,V1-4.3),(U1+0.6,V1-2.3)),0.45,1.25,n=5)  # open-work porch rail
    s.box(U0+1.2,U1-1.2,V0+6.2,V0+7.6,4.55,6.15,mat='wall')  # rear shed dormer on core slope
    s.roof_shed_v(U0+1.2,U1-1.2,V0+6.2,V0+7.6,6.15,6.55)
    for t in (0.3,0.5,0.7): s.win(((U1-1.2,V0+6.2),(U0+1.2,V0+6.2)),t,1.0,4.85,5.95)  # multi-pane upper sash
    for cu,cv in ((U0,V0+6.2),(U0,V1-2.0),(U1,V0+6.2),(U1,V1-2.0)):  # quoins mark the core corners
        s.box(cu-0.17,cu+0.17,cv-0.17,cv+0.17,0,EAVE,mat='trim')  # rusticated quoins
    s.chimney(OU,OV-3.5,6.4,7.9,0.62,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1.5 stories gable/shed dormers from Section 7/photo.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # explicit baseColorFactor on every material
if __name__=="__main__":
    main()
