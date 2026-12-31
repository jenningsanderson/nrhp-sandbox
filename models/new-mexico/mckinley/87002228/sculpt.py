#!/usr/bin/env python3
"""US Post Office (87002228), 201 S. First St., Gallup.
Evidence: 1933 old US Post Office, Mediterranean/Decorative Brick/Spanish Pueblo mix, one high story front two rear, truncated hipped clay-tile roof, tall side wings, Mediterranean tower SE quadrant, corbeled portal with concrete columns/wood corbels, stairs with balustrades, 8-lite casements concrete frames. Photo viewed.
MATCH: score 90.0 point-in-footprint, 587m2, almost square as described. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 28m at -70deg, v depth 28m, front facade at +v, centre offset (-4.0,1.7).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87002228"; NAME='US Post Office'; GERS="0d941371-b817-485c-bc30-00c095b566b2"
ANG=-70; EAVE=7.2; TOTAL=11.0; W=24; D=24; CU=0.0; CV=-3.0
WALL=[0.84, 0.69, 0.47, 1]; ROOF=[0.58, 0.33, 0.22, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE='brick'
ANCHOR=(-108.74084937,35.52749875)
FOOTPRINTS=[
 {'gersId': '0d941371-b817-485c-bc30-00c095b566b2', 'version': 2, 'outline': [[-108.741051, 35.527569], [-108.740982, 35.527348], [-108.740766, 35.527393], [-108.740784, 35.52745], [-108.740726, 35.527462], [-108.740766, 35.527589], [-108.740854, 35.527571], [-108.740866, 35.527608], [-108.741051, 35.527569]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000c26a2c616d2f5bc014b1886187c341402e3bc43f6c2f5bc036cea62380c3414047ffcbb5682f5bc0d591239d81c341409b594b01692f5bc03a234a7b83c341400053060e682f5bc0fef0f3df83c3414047ffcbb5682f5bc05b5d4e0988c341401747e5266a2f5bc0b5a84f7287c34140f92d3a596a2f5bc0d28db0a888c34140c26a2c616d2f5bc014b1886187c34140',-108.74084937,35.52749875)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    # Stage 6 fix round (see README); stage 5: (judge HELD): shrunk to 24x24 footprint, tower moved to photo corner/smaller, corbeled portal with concrete columns/corbels/beam/tile shed/stairs/balustrades, one high front casement row (two rows removed), dark glass
    s=UVSculptor(PTS,T,_th)
    # 24x24 = footprint area; one high storey front, Mediterranean tower at photo corner (U0)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,10.1,8.4,over=0.35)  # lower truncated clay-tile hip, less dominant
    s.walls(U0,U0+5.2,V1-6.0,V1,0,10.6)
    s.pyramid(U0+2.6,V1-3.0,3.1,3.5,10.6,12.2)
    s.win(((U0,V1),(U0+5.2,V1)),0.5,1.15,7.9,9.9,'arch')
    s.win(((U0,V1-6.0),(U0,V1)),0.5,1.15,7.9,9.9,'arch')
    # corbeled portal: concrete columns, wood corbels, beam, tile shed roof, stairs+balustrades
    s.box(U0+5.2,U1-1.5,V1,V1+3.0,0,0.95,mat='trim')
    for i in range(5):
        u=U0+6.2+i*3.4
        s.column(u,V1+2.55,0.95,5.15,0.27,mat='trim')
        s.box(u-0.42,u+0.42,V1+2.05,V1+2.95,5.15,5.62,mat='accent')  # corbel
    s.box(U0+5.0,U1-1.3,V1+1.95,V1+3.05,5.62,6.0,mat='accent')  # beam
    s.roof_shed_v(U0+4.9,U1-1.2,V1-0.2,V1+3.35,6.85,6.0,over=0.12,mat='roof')
    s.steps(((U0+5.2,V1+3.0),(U1-1.5,V1+3.0)),0.5,w=6.0,top=0.95,n=6)
    s.rail(((U0+5.4,V1+3.0),(U0+8.2,V1+3.0)),0.95,1.85,n=6)
    s.rail(((U1-4.3,V1+3.0),(U1-1.7,V1+3.0)),0.95,1.85,n=6)
    # tall 8-lite casements, ONE high row front; rear/side sparse
    for t in (0.34,0.52,0.7,0.88): s.win(F,t,1.3,1.7,5.1,'rect')
    s.win(F,0.61,1.9,0.95,4.3,'door')
    for seg in (Lf,Rt):
        for t in (0.3,0.62): s.win(seg,t,1.15,1.9,4.9,'rect')
    for t in (0.3,0.62): s.win(Bk,t,1.1,3.4,5.9,'rect')
    s.band(U0,U1,V0,V1,EAVE-0.42,EAVE-0.12,mat='trim',off=0.09)  # concrete frame band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 11.0m from nomination form + photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # stage 6: light texture + wall baseColorFactor
if __name__=="__main__":
    main()
