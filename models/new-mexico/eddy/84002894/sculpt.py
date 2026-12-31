#!/usr/bin/env python3
"""Atkeson, Willie D., House (84002894), 303 W. Grand Ave., Artesia.
Evidence read/viewed: NPS nomination Section 7 read; Photos PDF viewed (looking southeast, north front). Atkeson House 1904 1.5-story hipped artificial stone Queen Anne, square plan porches inset NE+SE corners round-arch arcades concrete-brick piers open-work rail impost blocks, fish-scale shingles above arches, segmental-arch windows/doors concrete-brick lintels/sills, tall west chimney, rock-face blocks cement-grey brownish-grey bricks dark pink mortar, hip roof upturned eaves asbestos shingles, large front/rear dormers two small each side fish-scale, service building SW rear excluded.
MATCH: Assumptive nearest <=25m: 275m2 stepped ML footprint 17.0m SW of point south of W. Grand Ave, north front as documented (odd address south side, road evidence); stepped outline converging with inset corner porches/service building. Score 23.0. East candidate rejected as neighbour. Anchor unverified, merged service building possible.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along front facade at 0deg, v outward to front (+v = front);
model envelope 16.5x15.0m centred at offset (0.0,0.0) from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84002894"; NAME='Atkeson, Willie D., House'; GERS="7085f4cd-d042-49ba-85e8-8a94dcee65fb"
ANG=0; EAVE=4.3; TOTAL=7.9; W=16.5; D=15.0
OU=0.0; OV=0.0
WALL=[0.68, 0.66, 0.62, 1]; ROOF=[0.46, 0.44, 0.42, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="ashlar"
ANCHOR=(-104.39868936,32.83876731)
FOOTPRINTS=[
 {'gersId': '7085f4cd-d042-49ba-85e8-8a94dcee65fb', 'version': 4, 'outline': [[-104.3986161, 32.8386795], [-104.3986247, 32.8387759], [-104.3985767, 32.8387789], [-104.3985835, 32.8388551], [-104.3986861, 32.8388486], [-104.3986829, 32.8388128], [-104.3987656, 32.8388076], [-104.3987582, 32.8387247], [-104.3988023, 32.8387219], [-104.3987975, 32.8386681]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000002e4a1aed82195ac0ae2990d9596b40402e782c1183195ac0249639025d6b4040a6dcd84782195ac09509641b5d6b40406a4e5e6482195ac09a4a9a9a5f6b4040ab37b41284195ac0cfa513645f6b40405d3e480584195ac0acbbc3375e6b404045b1266085195ac071d1240c5e6b4040c2001d4185195ac0786cba545b6b4040740415fa85195ac031783d3d5b6b4040800ef3e585195ac067d9ee79596b40402e4a1aed82195ac0ae2990d9596b4040",-104.39868936,32.83876731)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0=OU-W2; U1=OU+W2; V0=OV-D2; V1=OV+D2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0+1.9,V1,0,EAVE)  # square historic block reads first
    s.roof_hip(U0,U1,V0+1.9,V1,EAVE,TOTAL,3.6,over=0.55)
    s.walls(U0+0.6,U0+6.2,V0,V0+1.9,0,2.7,mat='roof')  # rear service building demoted in merged trace
    s.roof_shed_v(U0+0.6,U0+6.2,V0,V0+1.9,2.7,3.15)
    s.win(((U0+0.6,V0),(U0+6.2,V0)),0.5,0.85,1.05,2.35)
    s.win(F,0.38,1.45,0.2,2.78,'arch')
    for t in (0.30,0.62): s.win(F,t,1.55,1.12,2.72,'arch')  # segmental-arch openings: wide, shallow rise
    for t in (0.28,0.58,0.84):
        s.win(Lf,t,1.5,1.12,2.72,'arch'); s.win(Rt,t,1.5,1.12,2.72,'arch')
    for t in (0.35,0.65): s.win(((U1,V0+1.9),(U0,V0+1.9)),t,1.5,1.12,2.72,'arch')  # rear sash on core wall
    s.dormer(OU,V1-1.2,'N',4.85,w=3.0,h=1.7,depth=1.8)
    s.dormer(OU,V0+3.1,'S',4.85,w=3.0,h=1.7,depth=1.8)  # rear dormer on core slope, clear of service strip
    for cu in (U0+0.55,U0+3.35,U1-3.35,U1-0.55):
        s.box(cu-0.36,cu+0.36,V1-0.28,V1+0.3,0,3.2,mat='wall')  # arcade piers flush with facade, arch recessed between
        s.box(cu-0.47,cu+0.47,V1-0.3,V1+0.34,2.42,2.66,mat='trim')  # impost blocks
    s.box(U0-0.1,U1+0.1,V1-0.12,V1+0.34,3.2,3.72,mat='roof')  # fish-scale shingles above arches
    for t in (0.118,0.882): s.win(F,t,2.25,0.35,3.18,'arch')  # inset round-arch arcade openings, deep and dark
    s.rail(((U0+0.7,V1+0.18),(U0+3.2,V1+0.18)),0.4,1.25,n=6)  # open-work rail inside the recess
    s.rail(((U1-3.2,V1+0.18),(U1-0.7,V1+0.18)),0.4,1.25,n=6)
    s.win(Rt,0.9,2.0,0.35,3.18,'arch')  # SE corner arcade return
    s.band(U0,U1,V0+1.9,V1,2.72,2.9,mat='trim',off=0.09)  # concrete-brick lintel course
    s.band(U0,U1,V0+1.9,V1,0.92,1.12,mat='trim',off=0.09)  # sill course
    s.dormer(U0,OV,'W',4.85,w=1.5,h=1.35,depth=1.4)  # small side dormers
    s.dormer(U1,OV,'E',4.85,w=1.5,h=1.35,depth=1.4)
    s.chimney(U0+0.55,OV,3.8,8.6,0.85,mat='wall')
    s.band(U0,U1,V0+1.9,V1,3.95,4.3,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1.5 stories + hip/dormers from Section 7/photo.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # explicit baseColorFactor on every material
if __name__=="__main__":
    main()
