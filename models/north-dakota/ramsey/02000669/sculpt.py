#!/usr/bin/env python3
"""Episcopal Church of the Advent--Guild Hall (02000669), 501 6th St. E., Devil's Lake.
Evidence read/viewed 2026-12-30: Episcopal Church of the Advent 1886 stone church, nave/chancel 24.5x61ft N-S, bell tower 10x9ft offset SW corner serving as entrance, chapel/sacristy 26.5x17ft east of chancel, Gothic pointed-arch stained-glass windows, rose window, asphalt-shingle roof, bell tower double-pitched spire. Guild Hall 1912 north excluded. Section 7 read; Photos PDF fetched.
Match: point-in score 90; complex with Guild Hall north, principal stone church modeled, held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='02000669'; NAME='Episcopal Church of the Advent--Guild Hall'; GERS='f6c4e5f9-e20c-40b3-b367-0c4796da730c'
ANG=-17.7; EAVE=5.2; TOTAL=9.0
WALL=[0.58, 0.54, 0.48, 1]; ROOF=[0.38, 0.35, 0.33, 1]; ACCENT=[0.35, 0.4, 0.48, 1]; TEXTURE='stone'
ANCHOR=(-98.85855521666667,48.1140901)
FOOTPRINTS=[
 {"gersId": 'f6c4e5f9-e20c-40b3-b367-0c4796da730c', "version": 1, "outline": [[-98.8586234, 48.1141485], [-98.8586236, 48.1141335], [-98.8586444, 48.1141336], [-98.8586451, 48.1140776], [-98.8586243, 48.1140775], [-98.8586256, 48.1139724], [-98.8585151, 48.1139718], [-98.8585138, 48.1140769], [-98.858411, 48.1140763], [-98.8584103, 48.1141323], [-98.8585131, 48.1141329], [-98.8585129, 48.1141479], [-98.8586234, 48.1141485]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d00000024a58faff3b658c09831056b9c0e4840b96466b0f3b658c063f030ed9b0e48403039a407f4b658c0f8af07ee9b0e4840b9d7930af4b658c0649a44189a0e4840420356b3f3b658c0cfda6d179a0e484089e0c9b8f3b658c0c552c9a5960e4840d26751e9f1b658c048d5c0a0960e48408a8adde3f1b658c0525d65129a0e4840b5e1b034f0b658c0d5df5c0d9a0e48402c43c131f0b658c069f51fe39b0e484001ecede0f1b658c0e67228e89b0e48406c2c17e0f1b658c01bb4fc659c0e484024a58faff3b658c09831056b9c0e4840',-98.85855521666667,48.1140901)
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
    s.walls(X(0.3),X(0.7),Y(0.08),Y(0.92),0,5.2)
    s.roof_gable(X(0.3),X(0.7),Y(0.08),Y(0.92),5.2,9.0,axis="v")
    s.box(X(0.3)-1.6,X(0.3)+1.6,Y(0.12)-1.6,Y(0.12)+1.6,0,8.0,mat="wall")
    s.walls(X(0.7),X(0.95),Y(0.62),Y(0.9),0,3.8)
    s.roof_gable(X(0.7),X(0.95),Y(0.62),Y(0.9),3.8,6.0,axis="u")

def identity(s):
    s.win(((X(0.3),Y(0.08)),(X(0.7),Y(0.08))),0.500,0.95,1.6,4.0,"gothic")
    s.win(((X(0.7),Y(0.08)),(X(0.7),Y(0.92))),0.125,0.95,1.6,4.0,"gothic")
    s.win(((X(0.3),Y(0.92)),(X(0.3),Y(0.08))),0.125,0.95,1.6,4.0,"gothic")
    s.win(((X(0.7),Y(0.08)),(X(0.7),Y(0.92))),0.375,0.95,1.6,4.0,"gothic")
    s.win(((X(0.3),Y(0.92)),(X(0.3),Y(0.08))),0.375,0.95,1.6,4.0,"gothic")
    s.win(((X(0.7),Y(0.08)),(X(0.7),Y(0.92))),0.625,0.95,1.6,4.0,"gothic")
    s.win(((X(0.3),Y(0.92)),(X(0.3),Y(0.08))),0.625,0.95,1.6,4.0,"gothic")
    s.win(((X(0.7),Y(0.08)),(X(0.7),Y(0.92))),0.875,0.95,1.6,4.0,"gothic")
    s.win(((X(0.3),Y(0.92)),(X(0.3),Y(0.08))),0.875,0.95,1.6,4.0,"gothic")

def finish(s):
    s.roof_gable(X(0.3)-1.7,X(0.3)+1.7,Y(0.12)-1.7,Y(0.12)+1.7,8.0,13.2,axis="v",over=0.15)
    s.win(((X(0.3)-1.6,Y(0.12)-1.6),(X(0.3)+1.6,Y(0.12)-1.6)),0.5,0.95,4.8,7.3,"gothic")
    s.box(X(0.5)-0.09,X(0.5)+0.09,Y(0.08)-0.09,Y(0.08)+0.09,9.4,10.9,mat="trim")
    s.box(X(0.5)-0.5,X(0.5)+0.5,Y(0.08)-0.09,Y(0.08)+0.09,10.35,10.530000000000001,mat="trim")

def stage5(s):
# rose window, buttresses with caps, stone base band
    s.win(((X(0.3),Y(0.08)),(X(0.7),Y(0.08))),0.5,1.7,5.5,7.3,"disc")
    for yy in (0.28,0.5,0.72):
        s.box(X(0.7)-0.08,X(0.7)+0.55,Y(yy)-0.38,Y(yy)+0.38,0,3.6,mat="wall")
        s.box(X(0.7)-0.14,X(0.7)+0.62,Y(yy)-0.45,Y(yy)+0.45,3.6,3.92,mat="trim")
        s.box(X(0.3)-0.55,X(0.3)+0.08,Y(yy)-0.38,Y(yy)+0.38,0,3.6,mat="wall")
        s.box(X(0.3)-0.62,X(0.3)+0.14,Y(yy)-0.45,Y(yy)+0.45,3.6,3.92,mat="trim")
    s.band(X(0.3),X(0.7),Y(0.08),Y(0.92),0,0.75,mat="trim",off=0.06)

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2m, total 9.0m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
