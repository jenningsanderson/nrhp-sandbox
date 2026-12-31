#!/usr/bin/env python3
"""St. Catherine's Church of Lomice, North Dakota (06000249), 4 mi. W and 2 mi. S of jct. ND 35 and Cty Rte 15, Whitman.
Evidence read/viewed 2026-12-30: Late Gothic Revival 1.5-story randomly-coursed granite fieldstone church 1936-38, irregular L plan vestibule/nave north, sanctuary south, sacristy east; stone buttresses, cross-gabled roof with false dormers, bell gable, symmetrical fenestration, granite foundation. Grottos/cemetery excluded. Section 7 read; Photos PDF fetched.
Match: reassigned: 225m2 L-plan footprint dist 31m; top 44m2 outline is grotto/fragment, too small for church; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='06000249'; NAME="St. Catherine's Church of Lomice, North Dakota"; GERS='e3de0a03-5a1b-4761-9cb4-b13f3d89f07b'
ANG=-164.5; EAVE=4.8; TOTAL=8.2
WALL=[0.56, 0.53, 0.49, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.3, 0.34, 0.4, 1]; TEXTURE='stone'
ANCHOR=(-98.21062716666667,48.28122533333334)
FOOTPRINTS=[
 {"gersId": 'e3de0a03-5a1b-4761-9cb4-b13f3d89f07b', "version": 4, "outline": [[-98.2106093, 48.2813295], [-98.21073, 48.2813295], [-98.21073, 48.2811402], [-98.2105422, 48.2811402], [-98.2105422, 48.2812063], [-98.2106093, 48.2812063], [-98.2106093, 48.2813295]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000f1ee6d9f7a8d58c034f3e49a022448404f92ae997c8d58c034f3e49a022448404f92ae997c8d58c0a34bee66fc23484063dbfd85798d58c0a34bee66fc23484063dbfd85798d58c0eff66a91fe234840f1ee6d9f7a8d58c0eff66a91fe234840f1ee6d9f7a8d58c034f3e49a02244840',-98.21062716666667,48.28122533333334)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.22),X(0.78),Y(0.05),Y(0.95),0,4.8)
    s.roof_gable(X(0.22),X(0.78),Y(0.05),Y(0.95),4.8,8.2,axis="v")
    s.walls(X(0.02),X(0.22),Y(0.55),Y(0.85),0,3.6)
    s.roof_gable(X(0.02),X(0.22),Y(0.55),Y(0.85),3.6,5.4,axis="u")

def identity(s):
    s.win(((X(0.78),Y(0.05)),(X(0.78),Y(0.95))),0.125,0.95,1.4,3.8,"gothic")
    s.win(((X(0.22),Y(0.95)),(X(0.22),Y(0.05))),0.125,0.95,1.4,3.8,"gothic")
    s.win(((X(0.78),Y(0.05)),(X(0.78),Y(0.95))),0.375,0.95,1.4,3.8,"gothic")
    s.win(((X(0.22),Y(0.95)),(X(0.22),Y(0.05))),0.375,0.95,1.4,3.8,"gothic")
    s.win(((X(0.78),Y(0.05)),(X(0.78),Y(0.95))),0.625,0.95,1.4,3.8,"gothic")
    s.win(((X(0.22),Y(0.95)),(X(0.22),Y(0.05))),0.625,0.95,1.4,3.8,"gothic")
    s.win(((X(0.78),Y(0.05)),(X(0.78),Y(0.95))),0.875,0.95,1.4,3.8,"gothic")
    s.win(((X(0.22),Y(0.95)),(X(0.22),Y(0.05))),0.875,0.95,1.4,3.8,"gothic")
    s.win(((X(0.22),Y(0.05)),(X(0.78),Y(0.05))),0.5,1.5,0.15,3.2,"door")

def finish(s):
    s.box(X(0.5)-0.8,X(0.5)+0.8,Y(0.06)-0.35,Y(0.06)+0.35,4.8,8.2,mat="wall")
    s.pyramid(X(0.5),Y(0.06),1.0,0.55,8.2,9.299999999999999)
    s.box(X(0.25)-0.4,X(0.25)+0.4,Y(0.05)-0.55,Y(0.05)+0.1,0,3.0,mat="wall")
    s.box(X(0.5)-0.4,X(0.5)+0.4,Y(0.05)-0.55,Y(0.05)+0.1,0,3.0,mat="wall")
    s.box(X(0.75)-0.4,X(0.75)+0.4,Y(0.05)-0.55,Y(0.05)+0.1,0,3.0,mat="wall")
    s.box(X(0.78)-0.1,X(0.78)+0.55,Y(0.3)-0.4,Y(0.3)+0.4,0,3.0,mat="wall")
    s.box(X(0.22)-0.55,X(0.22)+0.1,Y(0.3)-0.4,Y(0.3)+0.4,0,3.0,mat="wall")
    s.box(X(0.78)-0.1,X(0.78)+0.55,Y(0.55)-0.4,Y(0.55)+0.4,0,3.0,mat="wall")
    s.box(X(0.22)-0.55,X(0.22)+0.1,Y(0.55)-0.4,Y(0.55)+0.4,0,3.0,mat="wall")
    s.box(X(0.78)-0.1,X(0.78)+0.55,Y(0.8)-0.4,Y(0.8)+0.4,0,3.0,mat="wall")
    s.box(X(0.22)-0.55,X(0.22)+0.1,Y(0.8)-0.4,Y(0.8)+0.4,0,3.0,mat="wall")
    s.box(X(0.5)-0.09,X(0.5)+0.09,Y(0.06)-0.09,Y(0.06)+0.09,9.6,11.1,mat="trim")
    s.box(X(0.5)-0.5,X(0.5)+0.5,Y(0.06)-0.09,Y(0.06)+0.09,10.549999999999999,10.73,mat="trim")
    s.steps(((X(0.22),Y(0.05)),(X(0.78),Y(0.05))),0.5,w=2.8,top=0.75,n=3)

def stage5(s):
# bell-gable arch opening, buttress stone caps, false dormers, cross-gable trim
    s.win(((X(0.5)-0.8,Y(0.06)-0.35),(X(0.5)+0.8,Y(0.06)-0.35)),0.5,0.85,5.6,7.7,"arch")
    for f in (0.25,0.5,0.75):
        s.box(X(f)-0.48,X(f)+0.48,Y(0.05)-0.62,Y(0.05)+0.08,3.0,3.35,mat="trim")
    for yy in (0.3,0.55,0.8):
        s.box(X(0.78)-0.16,X(0.78)+0.62,Y(yy)-0.48,Y(yy)+0.48,3.0,3.35,mat="trim")
        s.box(X(0.22)-0.62,X(0.22)+0.16,Y(yy)-0.48,Y(yy)+0.48,3.0,3.35,mat="trim")
    s.dormer(X(0.82),Y(0.42),"E",4.5,w=1.3,h=1.5,depth=1.4)
    s.dormer(X(0.18),Y(0.42),"W",4.5,w=1.3,h=1.5,depth=1.4)
    s.dormer(X(0.82),Y(0.68),"E",4.5,w=1.3,h=1.5,depth=1.4)
    s.dormer(X(0.18),Y(0.68),"W",4.5,w=1.3,h=1.5,depth=1.4)
    s.band(X(0.22),X(0.78),Y(0.05),Y(0.95),0,0.8,mat="trim",off=0.06)

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.8m, total 8.2m from Section 7/photo proportions; Overture height 4.843756675720215.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
