#!/usr/bin/env python3
"""Smith, Gov. John Butler, House (02000959), 62 School St., Hillsborough.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (photo 1 viewed).
1866 Italianate house enlarged 1891-92 by 2.5-story Queen Anne front (west) addition: buff brick/granite first story, clapboard above, slate complex roof with front gable + cross gable into conical-roofed 3-story corner turret (north), bow/oriel windows, stepped brick chimney, deep 1-story flat porch across north facade ending in porte-cochere; behind, 1866 block with belcast dormered mansard, gabled dormers, south porch. Photo 1 viewed looking northeast at west facade.
MATCH: confident: point-in-footprint, score 90, 441.5m2; plan shows front porch strip, main block and rear/south extensions matching house complex. Carriage house is separate candidate NE, not modelled.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -41.8deg from east.
Heights eave 8.0m/total 14.5m estimated from story count + photo proportion.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="02000959"; NAME="Smith, Gov. John Butler, House"; GERS="6792f1c4-476b-4e15-ae21-58ace525cec7"
ANG=-41.8; EAVE=8.0; TOTAL=14.5
WALL=[0.82, 0.72, 0.56, 1]; ROOF=[0.28, 0.3, 0.34, 1]; ACCENT=[0.78, 0.76, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-71.89579,43.1164751)
FOOTPRINTS=[
 {'gersId': '6792f1c4-476b-4e15-ae21-58ace525cec7', 'version': 4, 'outline': [[-71.895943, 43.116465], [-71.896013, 43.11651], [-71.896055, 43.116477], [-71.89586, 43.116349], [-71.89572, 43.116463], [-71.895659, 43.116423], [-71.895615, 43.116459], [-71.895652, 43.116484], [-71.895617, 43.116512], [-71.895766, 43.116609], [-71.895943, 43.116465]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000021054f2157f951c077103b53e88e45409df2e84658f951c017d4b7cce98e4540b51a12f758f951c03cdee4b7e88e4540da722ec555f951c00ef62686e48e4540e197fa7953f951c0d7187442e88e45408e57207a52f951c048c0e8f2e68e4540a7b393c151f951c09529e620e88e45403526c45c52f951c0ee409df2e88e4540772ff7c951f951c0b8cb7edde98e454099b7ea3a54f951c0aab5300bed8e454021054f2157f951c077103b53e88e4540",-71.89579,43.1164751)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-8.5,5.1,-9.1,2.8,0,8.0)
    s.roof_gable(-8.5,5.1,-9.1,2.8,8.0,11.8,axis='v',over=0.35)
    s.cyl(-7.2,-7.8,2.9,0,10.5); s.cone(-7.2,-7.8,3.25,10.5,14.5,seg=14)
    s.walls(-8.4,7.8,2.8,12.3,0,7.0)
    # 1866 rear block: belcast mansard (steep lower slope + flat deck), not a plain hip
    s.roof_hip(-8.4,7.8,2.8,12.3,7.0,9.6,2.2,over=0.35); s.box(-6.2,5.6,5.0,10.1,9.6,9.85,mat='roof')
    s.walls(5.1,11.8,2.8,8.2,0,3.2); s.box(5.0,11.9,2.7,8.3,3.2,3.5,mat='roof')
    # deep porch across the front strip, ending in a taller open porte-cochere (west end)
    s.box(-16.0,5.1,-14.2,-9.1,0,0.45,mat='trim')  # porch deck, grounds the slab
    s.box(-8.6,5.2,-14.3,-9.0,3.4,3.75,mat='roof')  # flat porch roof, attached to house
    s.box(-16.1,-8.5,-14.3,-9.0,3.9,4.25,mat='roof'); s.roof_hip(-16.0,-8.5,-14.2,-9.1,4.25,5.3,2.0,over=0.3)  # porte-cochere
    F=((-8.5,-9.1),(5.1,-9.1)); S=((5.1,-9.1),(5.1,12.3)); Bk=((7.8,12.3),(-8.4,12.3))
    s.win(F,0.42,1.5,0.15,3.1,'door')
    for t in (0.18,0.62,0.82):
        s.win(F,t,1.1,1.0,3.0); s.win(F,t,1.0,4.2,6.2); s.win(F,t,0.9,6.9,8.5)
    TS=((-9.6,-10.5),(-4.8,-10.5))
    for h0,h1 in ((1.0,3.0),(4.2,6.2),(7.4,9.4)): s.win(TS,0.5,1.2,h0,h1)
    for t in (0.25,0.5,0.75):
        s.win(S,t,1.0,1.1,2.9); s.win(S,t,1.0,4.3,6.1); s.win(Bk,t,1.0,1.1,2.9); s.win(Bk,t,1.0,4.3,6.1)
    for u in (-5.0,0.0,5.0): s.dormer(u,12.2,'N',7.1,w=1.1,h=1.5,depth=1.4)  # gabled dormers in mansard back slope
    s.dormer(-8.3,7.5,'W',7.1,w=1.1,h=1.5,depth=1.4); s.dormer(7.7,7.5,'E',7.1,w=1.1,h=1.5,depth=1.4)
    s.band(-8.5,5.1,-9.1,2.8,0,3.3,mat='accent',off=0.05)  # granite/buff-brick first story
    s.band(-8.5,5.1,-9.1,2.8,3.3,7.6,mat='trim',off=0.03)  # clapboard upper stories differentiated
    s.band(-8.5,5.1,-9.1,2.8,7.6,8.0,mat='trim',off=0.1)
    s.box(-5.1,-4.0,-10.2,-8.7,0,11.2,mat='wall')
    for u in (-15.6,-12.9,-10.2): s.column(u,-13.9,0.45,3.9,0.16)  # porte-cochere posts
    s.column(-15.6,-9.6,0.45,3.9,0.16)
    for u in (-8.2,-5.4,-2.6,0.2,3.0,4.9): s.column(u,-13.9,0.45,3.4,0.14)  # porch columns
    s.rail(((-8.2,-13.9),(4.9,-13.9)),0.45,1.35,n=18)
    s.steps(((-8.5,-14.2),(5.1,-14.2)),0.42,w=2.4,top=0.45,n=3)
    # stepped brick chimney on the ridge (was a thin ridge box)
    s.box(-2.35,-1.05,-1.65,-0.35,10.8,12.0,mat='wall'); s.box(-2.2,-1.2,-1.5,-0.5,12.0,13.0,mat='wall')
    s.box(-2.3,-1.1,-1.6,-0.4,13.0,13.18,mat='trim')
    # three-sided oriel at second floor (was a plain cylinder)
    s.prism([(1.6,-9.1),(2.0,-10.3),(3.6,-10.3),(4.0,-9.1)],3.4,6.6,mat='wall')
    s.prism([(1.5,-9.05),(1.95,-10.45),(3.65,-10.45),(4.1,-9.05)],6.6,6.9,mat='roof',cap='roof')
    s.win(((2.0,-10.3),(3.6,-10.3)),0.5,1.0,3.9,6.2)
    s.win(((1.6,-9.1),(2.0,-10.3)),0.5,0.6,3.9,6.2); s.win(((3.6,-10.3),(4.0,-9.1)),0.5,0.6,3.9,6.2)
    s.box(2.35,3.25,-10.0,-9.1,2.7,3.4,mat='trim')  # oriel bracket
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 14.5m from nomination story count + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
