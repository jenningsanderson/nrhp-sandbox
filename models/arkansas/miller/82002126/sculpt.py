#!/usr/bin/env python3
"""Garrison, Augustus M. House (82002126), 600 Pecan St., Texarkana.
Evidence: 1895 two-and-half-story Queen Anne wood-frame house, hip roof with cross gables, round two-story SW corner turret with conical shingled roof, chamfered half-hexagon bays, one-story wraparound porch with turned columns on square piers + Eastlake gable, second-floor balcony under front cross gable with bank of three gable windows, imbricated shingles, 1/1 windows with classical surrounds. Section 7 read; photo viewed.
MATCH: score 39.2 dist 0.8m area 226.6m2, margin 16.0 over 43m2 outbuilding; identity high (near point, size fits).
Frame: u width 19.6m at 30deg, v depth 13.4m, front facade at +v (U0..U1 x V0..V1 extents from footprint outline in metres, offset from vertex-mean anchor).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82002126"; NAME="Garrison, Augustus M. House"; GERS="069b7c97-68e2-494f-857c-f72b6d612cbe"
ANG=30; EAVE=7.2; TOTAL=10.4; W=19.6; D=13.4
U0=-9.4; U1=10.2; V0=-6.2; V1=7.2
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.36, 0.34, 0.34, 1]; ACCENT=[0.95, 0.93, 0.88, 1]; TEXTURE="weatherboard"
ANCHOR=(-94.03652727,33.42940025)
FOOTPRINTS=[
 {'gersId': '069b7c97-68e2-494f-857c-f72b6d612cbe', 'version': 5, 'outline': [[-94.0364838, 33.4294683], [-94.0364971, 33.429488], [-94.036539, 33.4294681], [-94.0365947, 33.4294422], [-94.0365934, 33.4294401], [-94.0366477, 33.4294148], [-94.036596, 33.4293361], [-94.0365974, 33.4293328], [-94.0365551, 33.4293226], [-94.0365539, 33.4293266], [-94.0365012, 33.4293506], [-94.0365042, 33.4293562], [-94.036451, 33.4293808], [-94.0364555, 33.4293874], [-94.0364097, 33.4294085], [-94.0364566, 33.4294809], [-94.0364838, 33.4294683]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000110000005df525c0558257c0999537d1f8b6404087b9eef7558257c021037976f9b64040d481aca7568257c06f168acff8b640403eed4b91578257c0da4246f6f7b64040f70fd88b578257c0a58ba8e4f7b64040503e986f588257c08e356d10f7b6404086cabf96578257c0003f3e7cf4b6404098079f9c578257c0d08c8f60f4b6404021c033eb568257c08337ff0af4b64040a4422be6568257c0c5268d2cf4b64040f2102109568257c04dc2e0f5f4b64040aa4ab615568257c0dcaada24f5b64040043a9336558257c0e1c336f3f5b6404099107349558257c04128942af6b6404075b05989548257c0ed0f94dbf6b640404b2e104e558257c0dae0e93af9b640405df525c0558257c0999537d1f8b64040",-94.03652727,33.42940025)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(U0,U1,V0,5.2,0,7.2)
    s.roof_hip(U0,U1,V0,5.2,7.2,10.4,4.2,over=0.55)
    s.roof_gable(-6.5,0.5,-1,5.6,7.2,10.2,axis='v',over=0.4)  # front cross gable
    s.box(U0,U1,5.2,V1,0,0.5,mat='trim')
    s.cyl(8.2,5.4,1.9,0,8.6,mat='wall',seg=14)  # round corner turret
# STAGE2
    s.win(F,0.68,1.4,0.5,3.4,'door'); s.win(F,0.5,1.3,4.2,6.9,'door')
    for t in (0.14,0.32,0.84):
        s.win(F,t,1.1,1.1,3.6); s.win(F,t,1.1,4.4,6.9)
    for t in (0.25,0.5,0.75):
        s.win(L,t,1.1,1.1,3.6); s.win(L,t,1.1,4.4,6.9)
        s.win(R,t,1.1,1.1,3.6); s.win(R,t,1.1,4.4,6.9)
        s.win(B,t,1.1,1.1,3.6); s.win(B,t,1.1,4.4,6.9)
    for u in (-4.6,-3.0,-1.4): s.win(F,(u-U0)/(U1-U0),0.9,8.0,9.4)  # gable bank of three
# STAGE3
    s.cone(8.2,5.4,2.25,8.6,12.3,mat='roof',seg=14)  # turret conical roof
    s.cyl(8.2,5.4,0.07,12.3,13.1,mat='trim')
    s.roof_shed_v(U0-0.3,U1+0.3,5.0,V1+0.3,4.15,3.55,over=0.15)  # porch roof
    for u in (-8.6,-5.5,-2.4,0.7,3.8,6.4): s.column(u,7.0,0.5,3.55,0.11,mat='trim')
    s.rail(((U0+0.4,7.0),(6.4,7.0)),0.5,1.35,n=16)
    s.box(-5.2,-0.8,5.2,6.6,3.9,4.05,mat='trim')  # balcony deck
    s.rail(((-5.2,6.55),(-0.8,6.55)),4.05,4.95,n=9)
    s.band(U0,U1,V0,5.2,6.9,7.2,mat='trim',off=0.09)
    s.chimney(-7,-3,8.0,10.8,0.75)
    s.steps(F,0.68,w=2.2,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 10.4m from nomination form, storey count and photo proportion; Overture height 7.88m.",photo_credit="NRHP nomination Text PDF photo sheets / Section 7")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
