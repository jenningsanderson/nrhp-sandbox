#!/usr/bin/env python3
"""Windmill Hill (83004087), Windmill Hill Rd., Dublin.
Evidence read/seen: NPS nomination Text (Section 7/inventory description) + Photos PDF viewed. 1934 Thomas Byrd Epps 1.5-story shingle-covered Colonial farmhouse, extended U-shaped plan on hillside, 6/6 windows throughout, dormers on southeast, stone terrace on southeast enclosed by low stone wall. Photo 1 viewed: two shingled gabled wings projecting toward viewer, recessed center with two dormers and central door, stone terrace wall in front, pale roof.
MATCH: ASSUMPTIVE identity_held: top candidate de40a1ed 266.0m2 dist20.7m score19.3, stepped/U footprint matching extended U plan; next defensible 50.7m small shed rejected. No name/address in Overture; identity_held flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, front/facade as coded.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004087"; NAME="Windmill Hill"; GERS="de40a1ed-2a39-48d6-8512-014af86c8eff"
ANG=0; EAVE=4.4; TOTAL=7.6
WALL=[0.62, 0.55, 0.47, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.46, 0.45, 0.42, 1]; TEXTURE="shingle"
ANCHOR=(-72.03596075714286, 42.88725732857143)
FOOTPRINTS=[{'gersId': 'de40a1ed-2a39-48d6-8512-014af86c8eff', 'version': 4, 'outline': [[-72.035889, 42.8873361], [-72.0358871, 42.8872949], [-72.0361683, 42.8872877], [-72.0361664, 42.8872465], [-72.0361048, 42.887248], [-72.0361025, 42.8872009], [-72.0360195, 42.8872031], [-72.0360206, 42.8872266], [-72.0359509, 42.8872284], [-72.0359501, 42.8872107], [-72.0358671, 42.8872128], [-72.0358703, 42.8872815], [-72.0357257, 42.8872852], [-72.0357283, 42.8873402], [-72.035889, 42.8873361]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000505260014c0252c0b407b53a947145404a3668f94b0252c02cb418e192714540b969d894500252c050d2b2a492714540b34de08c500252c0c87e164b91714540a2ce818a4f0252c080b8ab57917145407233dc804f0252c0ab3d91cc8f7145402ba1bb244e0252c075b405df8f714540debe58294e0252c0159227a490714540c1f000054d0252c08c0a41b3907145406df2a5014d0252c0a494c61e90714540276085a54b0252c0da4b6430907145407459f1b24b0252c0446cb070927145401c487254490252c0c71cba8f92714540ab025a5f490252c08ab6195d94714540505260014c0252c0b407b53a94714540",-72.03596075714286,42.88725732857143)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: compact U (central bar cut to wing extent, NE extension removed); stone-grey terrace, darker roof
    s.walls(-11.6,7.6,-1.2,3.4,0,3.6)  # recessed central bar between wings
    s.roof_gable(-11.6,7.6,-1.2,3.4,3.6,6.4,axis='u',over=0.35)
    s.walls(-11.6,-4.8,-6.2,-1.2,0,4.4)  # west projecting gabled wing
    s.roof_gable(-11.6,-4.8,-6.2,-1.2,4.4,7.6,axis='v',over=0.35)
    s.walls(0.9,7.6,-5.2,-1.2,0,4.4)  # east projecting gabled wing (aligned, no NE sprawl)
    s.roof_gable(0.9,7.6,-5.2,-1.2,4.4,7.6,axis='v',over=0.35)
    C=((-4.8,-1.2),(0.9,-1.2))
    s.win(C,0.5,1.1,0.1,2.6,'door')
    for t in (0.15,0.85): s.win(C,t,0.95,1.0,2.8)
    for u in (-3.2,0.2): s.dormer(u,-0.4,'S',3.9,w=1.2,h=1.5,depth=1.7)
    for seg in [((-11.6,-6.2),(-4.8,-6.2)),((0.9,-5.2),(7.6,-5.2))]:
        for t in (0.28,0.72): s.win(seg,t,0.95,1.0,2.9)
        s.win(seg,0.5,0.85,4.9,6.3)
    for t in (0.2,0.5,0.8): s.win(((7.6,3.4),(-11.6,3.4)),t,0.95,1.0,2.9)  # rear central-bar windows
    for t in (0.3,0.7): s.win(((-11.6,-1.2),(-11.6,3.4)),t,0.9,1.0,2.8); s.win(((7.6,-1.2),(7.6,3.4)),t,0.9,1.0,2.8)
    s.box(-12.5,8.5,-7.6,-6.6,0,0.85,mat='accent')  # low stone terrace wall SE (stone grey accent)
    s.box(-12.5,8.5,-6.6,-5.0,0,0.25,mat='accent')  # stone terrace
    s.box(-12.6,8.6,-7.7,-6.5,0.85,0.97,mat='roof')  # terrace wall cap
    s.chimney(-8.2,0.5,6.6,8.4,w=0.8,mat='accent'); s.chimney(4.2,0.5,6.2,8.0,w=0.8,mat='accent')
    s.steps(C,0.5,w=1.6,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 7.6m from nomination description/photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
