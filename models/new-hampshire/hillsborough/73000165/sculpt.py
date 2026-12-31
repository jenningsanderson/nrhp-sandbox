#!/usr/bin/env python3
"""Peterborough Unitarian Church (73000165), Main and Summer Sts., Peterborough.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Brick 53x67ft slate roof, granite base, 5 granite steps across front, 3 doorways with windows above, temple front recessed arcade niches semi-elliptical louvred fans, semi-elliptical pediment fan, modillioned cornice; each side 3 wide two-storied windows semi-round louvred fans in round-head recessed panels; 4-stage steeple/clock tower Wren manner, urn finials, Doric belfry, gold cupola dome + weathervane; 2 chimneys north end; 1926 parish house rear matching materials/style, horse sheds rear. Photo front+side viewed.
MATCH: confident: score43.9 dist10.1 name Unitarian Univeralist Church class church; rejected 1434m2 commercial candidate (no outline, oversize) and Town Hall/Theatre/Fire Dept name candidates. Chosen GERS 574cbec5-267f-46a9-90d0-262317621d8c v2 score 43.9 dist 10.1m area 736.6m2. Anchor = footprint ring vertex-mean, never NRHP point [-71.94963988999996, 42.877857981000034].
Frame: u at -7deg, explicit individual dimensions, no procedural generator."""
import math, sys
from pathlib import Path
REF="73000165"; NAME="Peterborough Unitarian Church"; GERS="574cbec5-267f-46a9-90d0-262317621d8c"
ANG=-7; EAVE=9.0; TOTAL=28.0
WALL=[0.58, 0.3, 0.24, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.1, 0.12, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-71.949399692,42.877968317)
FOOTPRINTS=[{'gersId': '574cbec5-267f-46a9-90d0-262317621d8c', 'version': 2, 'outline': [[-71.9494975, 42.8779539], [-71.9495297, 42.8777576], [-71.9493006, 42.8777346], [-71.9492633, 42.8779338], [-71.9492984, 42.8779373], [-71.9492925, 42.8779688], [-71.9493222, 42.8779718], [-71.9492974, 42.8781038], [-71.9494575, 42.8781199], [-71.9494637, 42.8780868], [-71.9495237, 42.8780928], [-71.9495498, 42.8779587], [-71.9494975, 42.8779539]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000090882991c4fc51c0a5f21bcb607045402a053818c5fc51c061e86c5c5a704540afc44d57c1fc51c0a8c87c9b59704540c132dbbac0fc51c0c9867f22607045404a89134ec1fc51c022b8db3f60704540a3755435c1fc51c045741948617045407997e6b1c1fc51c0b6e743616170454062cbe149c1fc51c025bf8fb46570454048dc63e9c3fc51c0c03b9e3b667045404e0f6503c4fc51c04f86f42565704540b9910dffc4fc51c0316d495865704540183b866cc5fc51c08dde5ff36070454090882991c4fc51c0a5f21bcb60704540",-71.949399692,42.877968317)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.7,11.5,-24.5,-2.5,0,9.0); s.roof_gable(-7.7,11.5,-24.5,-2.5,9.0,12.6,axis='v',over=0.35)
    s.walls(-6.5,6.5,1,16,0,6.0); s.roof_gable(-6.5,6.5,1,16,6.0,8.6,axis='v',over=0.3)
    s.walls(-11.8,-7,-2,12,0,3.5); s.roof_shed_u(-11.8,-7,-2,12,3.9,3.3,over=0.2)
    s.walls(-1,5,-24,-18,9.0,13.0,mat='trim'); s.walls(-0.5,4.5,-23.5,-18.5,13.0,17.0,mat='trim')
    s.walls(0,4,-23,-19,17.0,21.0,mat='trim'); s.cyl(2,-21,1.85,21.0,25.0,mat='trim',seg=8); s.cone(2,-21,2.15,25.0,27.6,mat='trim',seg=8)
    F=((11.5,-24.5),(-7.7,-24.5)); E=((11.5,-2.5),(11.5,-24.5)); W=((-7.7,-24.5),(-7.7,-2.5)); Bk=((-7.7,-2.5),(11.5,-2.5))
    for t in (0.28,0.5,0.72):
     s.win(F,t,1.5,0.7,4.0,'arch'); s.win(F,t,1.5,5.0,8.2,'arch')
    s.win(F,0.5,3.6,9.6,11.4,'arch')
    for t in (0.24,0.5,0.76):
     s.win(E,t,2.0,1.2,8.0,'arch'); s.win(W,t,2.0,1.2,8.0,'arch')
    for t in (0.3,0.7): s.win(Bk,t,1.2,2.0,5.5,'arch')
    PF=((6.5,1),(-6.5,1)); PE=((6.5,16),(6.5,1)); PW=((-6.5,1),(-6.5,16))
    s.win(PF,0.5,1.4,0.3,3.2,'door')
    for t in (0.2,0.8): s.win(PF,t,1.0,1.2,4.6,'arch')
    for t in (0.22,0.5,0.78): s.win(PE,t,1.0,1.2,4.6,'arch'); s.win(PW,t,1.0,1.2,4.6,'arch')
    TF=((4,-23),(0,-23)); TE=((4,-19),(4,-23)); TW=((0,-23),(0,-19))
    s.win(TF,0.5,2.4,17.7,20.4,'disc'); s.win(TE,0.5,2.4,17.7,20.4,'disc'); s.win(TW,0.5,2.4,17.7,20.4,'disc')
    s.win(TF,0.5,1.5,13.8,16.4,'arch'); s.win(TE,0.5,1.5,13.8,16.4,'arch'); s.win(TW,0.5,1.5,13.8,16.4,'arch')
    for a in (0,90,180,270):
     import math as _m; s.win((((2+1.85*_m.cos(_m.radians(a+45))),(-21+1.85*_m.sin(_m.radians(a+45)))),((2+1.85*_m.cos(_m.radians(a-45))),(-21+1.85*_m.sin(_m.radians(a-45))))),0.5,1.1,21.7,24.4,'arch')
    s.band(-7.7,11.5,-24.5,-2.5,0,0.9,mat='trim',off=0.1); s.band(-7.7,11.5,-24.5,-2.5,8.55,9.0,mat='trim',off=0.12)
    s.brackets(F,8.55,n=14)
    for (u,v) in ((-0.8,-23.8),(4.8,-23.8),(-0.8,-18.2),(4.8,-18.2)): s.box(u-0.28,u+0.28,v-0.28,v+0.28,13.0,14.1,mat='trim'); s.cone(u,v,0.34,14.1,14.7,mat='trim',seg=8)
    s.box(1.85,2.15,-21.15,-20.85,27.6,28.0,mat='accent')
    s.chimney(-4,-4,11.0,13.6,0.95); s.chimney(8,-4,11.0,13.6,0.95)
    s.steps(F,0.5,w=13.0,top=0.75,n=5)
    s.band(-6.5,6.5,1,16,5.65,6.0,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 28.0m from nomination form/story count + photo proportion (documented tower heights where stated); no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
