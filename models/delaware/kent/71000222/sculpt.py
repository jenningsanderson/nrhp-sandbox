#!/usr/bin/env python3
"""Parson Thorne Mansion (501 N.W. Front St., Milford). Evidence: NPS Text Sec.7 + Photos viewed in cache-K1. Georgian five-bay two-story-and-attic brick main block, central hall; lower one-story-and-attic wing each side joined by covered way; wood lintels simulating marble; two-story frame rear wing is oldest section; 1829 remodel raised roofs to present sharp pitch and added three gables across front (Text Sec.7). Photo p.3 south front: steep main roof, 3 front gables, arched covered ways, wing end chimneys, center door portico. MATCH: Top candidate chosen: score 39.1, dist 0.9m, 208.9m2; stepped outline reads exactly main-center + side wings south + rear wing north-east. Overture height 1.67m bogus, not used. Frame u at 21 deg from east; anchor=footprint ring vertex-mean, never NRHP point. Bespoke, no generator."""
import math, sys
from pathlib import Path
REF="71000222"; NAME="Parson Thorne Mansion"; GERS="4a5401c9-fe76-4f4c-9734-22b9b105b85d"
ANG=21; EAVE=6.6; TOTAL=11.4
WALL=[0.53, 0.31, 0.25, 1]; ROOF=[0.27, 0.26, 0.27, 1]; ACCENT=[0.17, 0.19, 0.23, 1]; TEXTURE="brick"
ANCHOR=(-75.43492383, 38.913768340000004)
FOOTPRINTS=[
 {'gersId': '4a5401c9-fe76-4f4c-9734-22b9b105b85d', 'version': 4, 'outline': [[-75.4350631, 38.9137141], [-75.4350415, 38.9136705], [-75.4347458, 38.913759], [-75.434771, 38.9138099], [-75.4348611, 38.913783], [-75.4348925, 38.9138466], [-75.4349463, 38.9138305], [-75.4349211, 38.9137796], [-75.4350029, 38.9137551], [-75.434993, 38.9137351], [-75.4350631, 38.9137141]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000918ce612d8db52c071b26895f4744340c7b94db8d7db52c0f568aa27f3744340b2440ce0d2db52c07cb60e0ef6744340f38fbe49d3db52c069a109b9f77443405eb3a6c3d4db52c0055262d7f6744340a5315a47d5db52c0c847e6ecf874434009810129d6db52c02ecbd765f8744340c8354fbfd5db52c040e0dcbaf6744340924a6716d7db52c0d08657edf57443404b3fe1ecd6db52c088da9145f5744340918ce612d8db52c071b26895f4744340",-75.43492383,38.913768340000004)
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-6.9,5.7,-6.5,1.1,0,6.6); s.roof_gable(-6.9,5.7,-6.5,1.1,6.6,10.6,axis='u',over=0.35)
    s.walls(-13.4,-7.6,-6.5,-0.5,0,3.6); s.roof_gable(-13.4,-7.6,-6.5,-0.5,3.6,6.2,axis='u',over=0.3)
    s.walls(6.4,14,-6.5,-0.5,0,3.6); s.roof_gable(6.4,14,-6.5,-0.5,3.6,6.2,axis='u',over=0.3)
    s.walls(0.6,5.6,1.1,7.1,0,5.6,mat='trim'); s.roof_gable(0.6,5.6,1.1,7.1,5.6,8.2,axis='v',over=0.3,gable='trim')
def openings(s):
    seg=((-6.9,-6.5),(5.7,-6.5))
    for t in (0.1,0.3,0.7,0.9): s.win(seg,t,0.95,1.15,3.2); s.win(seg,t,0.95,4.2,6.0)
    s.win(seg,0.5,0.95,4.2,6.0); s.win(seg,0.5,1.2,0.3,3.0,'door')
    for u in (-4.4,-0.6,3.2): s.dormer(u,-6.45,'S',6.55,w=1.5,h=1.9,depth=2.1)  # three 1829 front gables
    for a,b in ((-13.4,-7.6),(6.4,14)):
        seg=((a,-6.5),(b,-6.5)); s.win(seg,0.3,0.85,1.1,2.7); s.win(seg,0.72,1.0,0.2,2.6,'door')
    for u in (-13.4,14): s.win(((u,-0.5),(u,-6.5)),0.5,0.75,3.9,5.0)
    seg=((5.7,1.1),(-6.9,1.1))
    for t in (0.15,0.4,0.85): s.win(seg,t,0.9,1.15,3.2); s.win(seg,t,0.9,4.2,6.0)
    s.win(((0.6,7.1),(5.6,7.1)),0.5,0.9,1.2,3.0); s.win(((0.6,7.1),(5.6,7.1)),0.5,0.9,3.9,5.2)
def refine(s):
    s.band(-6.9,5.7,-6.5,1.1,6.3,6.6,off=0.12); s.band(-6.9,5.7,-6.5,1.1,3.65,3.85,off=0.08)
    for a,b in ((-7.6,-6.9),(5.7,6.4)):  # arched covered ways
        s.box(a,b,-6.5,-0.5,3.1,3.45,mat='roof')
        for v in (-6.2,-4.4,-2.6,-0.8): s.column((a+b)/2,v,0,3.1,r=0.09)
    s.column(-1.5,-7.3,0.3,3.25,r=0.1); s.column(0.3,-7.3,0.3,3.25,r=0.1)
    s.roof_gable(-1.8,0.6,-7.6,-6.4,3.25,4.05,axis='v',over=0.12)  # door portico pediment
    s.chimney(-13.0,-3.5,4.5,7.0,w=0.85); s.chimney(13.6,-3.5,4.5,7.0,w=0.85)
    s.chimney(-6.2,-2.7,8.0,11.4,w=0.9); s.chimney(5.0,-2.7,8.0,11.4,w=0.9); s.chimney(3.1,6.6,6.0,8.9,w=0.8)
    s.steps(((-6.9,-6.5),(5.7,-6.5)),0.5,w=2.0,top=0.4,n=3)
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 6.6/ridge 10.6m steep 1829 pitch, wings eave 3.6/ridge 6.2, rear wing eave 5.6/ridge 8.2, chimneys 11.4.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
