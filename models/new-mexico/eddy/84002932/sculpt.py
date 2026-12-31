#!/usr/bin/env python3
"""Moore-Ward Cobblestone House (84002932), 505 W. Richardson Ave., Artesia.
Evidence read/viewed: NPS nomination Section 7 read; Photos PDF viewed (looking southeast/south). Moore-Ward Cobblestone House 1905 small 1.5-story, porch inset across facade under high gabled roof large dormer front+rear, walls/porch base/supports entirely small round water-washed cobblestones, gables/dormers fish-scale shingles Queen Anne/California Bungalow folk vernacular. Photo: steep roof, wide front dormer oval window, inset porch cobble piers, chimney.
MATCH: Assumptive nearest <=25m: 185m2 ML footprint 16.7m south of point south side W. Richardson odd address front north (road evidence); score 23.3. East candidate 647acc0e (280m2, 21.8m) rejected as larger neighbour, ambiguity flagged. Anchor unverified.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along front facade at 0deg, v outward to front (+v = front);
model envelope 11.8x14.5m centred at offset (0.0,0.0) from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84002932"; NAME='Moore-Ward Cobblestone House'; GERS="77fd4da5-c433-4e4a-a8bf-d4699dee734a"
ANG=0; EAVE=4.1; TOTAL=8.0; W=11.8; D=14.5
OU=0.0; OV=0.0
WALL=[0.64, 0.59, 0.52, 1]; ROOF=[0.44, 0.42, 0.4, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="stone"  # water-washed cobblestone tone
ANCHOR=(-104.4029296,32.839717175)
FOOTPRINTS=[
 {'gersId': '77fd4da5-c433-4e4a-a8bf-d4699dee734a', 'version': 4, 'outline': [[-104.4029955, 32.839647], [-104.4028696, 32.8396433], [-104.4028637, 32.8397874], [-104.4029896, 32.839791]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000da3ba3adca195ac09e978a8d796b40405e23939dc8195ac01be7806e796b4040b70fd484c8195ac0e34b4d277e6b40403328e494ca195ac0d13c80457e6b4040da3ba3adca195ac09e978a8d796b4040",-104.4029296,32.839717175)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0=OU-W2; U1=OU+W2; V0=OV-D2; V1=OV+D2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1-2.0,0,EAVE)
    s.roof_gable(U0,U1,V0,V1-2.0,EAVE,TOTAL,axis='u',over=0.6,gable='roof')  # fish-scale shingle gables vs cobble walls
    CF=((U0,V1-2.0),(U1,V1-2.0))
    s.win(CF,0.36,1.2,0.2,2.85,'door')
    for t in (0.14,0.62,0.84): s.win(CF,t,1.05,1.0,2.85)
    for t in (0.3,0.65):
        s.win(Lf,t,1.0,1.0,2.85); s.win(Rt,t,1.0,1.0,2.85); s.win(Bk,t,1.0,1.0,2.85)
    s.dormer(OU,V1-3.1,'N',4.9,w=4.6,h=2.0,depth=2.0)
    s.win(((OU-2.3,V1-3.02),(OU+2.3,V1-3.02)),0.5,1.45,5.55,6.85,'disc',mat='trim')  # oval window trim ring
    s.win(((OU-2.3,V1-2.98),(OU+2.3,V1-2.98)),0.5,1.15,5.68,6.72,'disc')  # oval dormer window, enlarged
    s.dormer(OU,V0+1.1,'S',4.9,w=4.2,h=1.9,depth=1.9)
    s.box(U0,U1,V1-2.0,V1,0,0.4,mat='wall')
    s.box(U0-0.2,U1+0.2,V1-2.2,V1+0.2,3.25,3.6,mat='roof')
    for cu in (U0+0.55,OU,U1-0.55):
        s.box(cu-0.36,cu+0.36,V1-0.78,V1-0.02,0.4,3.25,mat='wall')  # cobblestone porch piers
        for k in range(6):  # coursed cobble rows on pier faces
            zz=0.62+k*0.44
            for du in (-0.19,0.19):
                s.box(cu+du-0.15,cu+du+0.15,V1-0.06,V1+0.05,zz,zz+0.3,mat='trim' if (k+(du>0))%2 else 'wall')
    for i in range(16):  # cobble coursing along the porch base / foundation
        cu=U0+0.45+i*(W-0.9)/15
        s.box(cu-0.24,cu+0.24,V1-0.05,V1+0.06,0.06,0.36,mat='trim' if i%2 else 'wall')
    for k in range(8):  # coursed cobblestone rows on the main front wall
        zz=0.5+k*0.44
        for i in range(15):
            cu=U0+0.45+i*(W-0.9)/14
            if any(abs(cu-x)<0.85 for x in (U0+0.14*W,OU-0.14*W,OU+0.12*W,U0+0.84*W)) and zz<3.0: continue
            s.box(cu-0.35,cu+0.35,V1-2.06,V1-1.93,zz,zz+0.36,mat='trim' if (i+k)%2 else 'wall')
    for k in range(8):  # cobble coursing returns on both side walls
        zz=0.5+k*0.44
        for i in range(12):
            cv=V0+0.6+i*(D-3.2)/11
            if any(abs(cv-y)<0.8 for y in (V0+0.3*D,V0+0.65*D)) and zz<3.0: continue
            s.box(U0-0.07,U0+0.06,cv-0.46,cv+0.46,zz,zz+0.36,mat='trim' if (i+k)%2 else 'wall')
            s.box(U1-0.06,U1+0.07,cv-0.46,cv+0.46,zz,zz+0.36,mat='wall' if (i+k)%2 else 'trim')
    s.chimney(U1-1.6,OV-1.5,6.8,8.5,0.65,mat='wall')
    s.steps(F,0.36,w=2.2,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1.5 stories high gable/dormer from Section 7/photo.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # explicit baseColorFactor on every material
if __name__=="__main__":
    main()
