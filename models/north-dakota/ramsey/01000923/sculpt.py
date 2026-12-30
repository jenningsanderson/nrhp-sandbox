#!/usr/bin/env python3
"""Devils Lake Masonic Temple (01000923), 403 Sixth St., Devils Lake.
Evidence read/viewed 2026-12-30: Devils Lake Masonic Temple 1916 Classical Revival, main block 70ft N-S x 80ft E-W, buff pressed brick, Bedford limestone trim, raised basement+2-story section+cornice, rusticated darker foundation with stone belt course, south facade 9 bays center 3 in pedimented extension/portico, shallow gable roof centered on flat rubber roof, faces south. Section 7 read; Photos PDF fetched.
Match: reassigned: 468m2 23x24m footprint at 403 Sixth St/4th Ave matches 70x80ft temple; GIS point erroneous; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='01000923'; NAME='Devils Lake Masonic Temple'; GERS='4ee06a0d-8bae-4d8b-8612-2768045ff461'
ANG=-3.1; EAVE=10.5; TOTAL=12.2
WALL=[0.76, 0.64, 0.46, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.87, 0.83, 0.72, 1]; TEXTURE='brick'
ANCHOR=(-98.86008047777779,48.11404051111111)
FOOTPRINTS=[
 {"gersId": '4ee06a0d-8bae-4d8b-8612-2768045ff461', "version": 2, "outline": [[-98.860126, 48.1140068], [-98.8601263, 48.1139859], [-98.8600831, 48.1139856], [-98.8600399, 48.1139854], [-98.8600396, 48.1140063], [-98.8599287, 48.1140057], [-98.8599265, 48.11419], [-98.860226, 48.1141916], [-98.8602282, 48.1140073], [-98.860126, 48.1140068]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000a0000001d1cec4d0cb758c0c4c25ac6970e48407d3b2e4f0cb758c0425a0817970e4840e895fc990bb758c0831b8414970e484054f0cae40ab758c0599cd612970e4840f4d088e30ab758c0dc0429c2970e484013d9621209b758c05f8720bd970e4840ae9d280909b758c0dfc325c79d0e4840cf4a5af10db758c02cbd91d49d0e4840348694fa0db758c0ac808cca970e48401d1cec4d0cb758c0c4c25ac6970e4840',-98.86008047777779,48.11404051111111)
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
    s.walls(X(0.05),X(0.95),Y(0.05),Y(0.95),0,10.5)
    s.box(X(0.05),X(0.95),Y(0.05),Y(0.95),10.5,12.2,mat="roof")
    s.box(X(0.32),X(0.6799999999999999),Y(0.0),Y(0.05),0,0.7,mat="accent")
    s.box(X(0.32),X(0.6799999999999999),Y(0.0),Y(0.07),8.8,9.350000000000001,mat="trim")

def identity(s):
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.056,1.05,1.2,3.2,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.167,1.05,1.2,3.2,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.278,1.05,1.2,3.2,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.389,1.05,1.2,3.2,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.611,1.05,1.2,3.2,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.722,1.05,1.2,3.2,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.833,1.05,1.2,3.2,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.944,1.05,1.2,3.2,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.083,1.05,1.2,3.2,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.083,1.05,1.2,3.2,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.250,1.05,1.2,3.2,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.250,1.05,1.2,3.2,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.417,1.05,1.2,3.2,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.417,1.05,1.2,3.2,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.583,1.05,1.2,3.2,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.583,1.05,1.2,3.2,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.750,1.05,1.2,3.2,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.750,1.05,1.2,3.2,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.917,1.05,1.2,3.2,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.917,1.05,1.2,3.2,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.056,1.1,5.2,8.4,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.167,1.1,5.2,8.4,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.278,1.1,5.2,8.4,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.389,1.1,5.2,8.4,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.500,1.1,5.2,8.4,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.611,1.1,5.2,8.4,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.722,1.1,5.2,8.4,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.833,1.1,5.2,8.4,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.944,1.1,5.2,8.4,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.083,1.1,5.2,8.4,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.083,1.1,5.2,8.4,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.250,1.1,5.2,8.4,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.250,1.1,5.2,8.4,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.417,1.1,5.2,8.4,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.417,1.1,5.2,8.4,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.583,1.1,5.2,8.4,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.583,1.1,5.2,8.4,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.750,1.1,5.2,8.4,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.750,1.1,5.2,8.4,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.917,1.1,5.2,8.4,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.917,1.1,5.2,8.4,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.5,1.8,0.15,3.4,"door")

def finish(s):
    s.band(X(0.05),X(0.95),Y(0.05),Y(0.95),9.95,10.5,mat="trim",off=0.09)
    s.band(X(0.05),X(0.95),Y(0.05),Y(0.95),0,0.9,mat="accent",off=0.07)
    s.roof_gable(X(0.3),X(0.7),Y(0.05)-0.25,Y(0.05)+1.6,10.5,12.2,axis="v",over=0.15)
    s.column(X(0.365),Y(0.02),0.7,8.8,0.2)
    s.column(X(0.455),Y(0.02),0.7,8.8,0.2)
    s.column(X(0.545),Y(0.02),0.7,8.8,0.2)
    s.column(X(0.635),Y(0.02),0.7,8.8,0.2)
    s.roof_gable(X(0.32),X(0.6799999999999999),Y(0.0),Y(0.07),9.350000000000001,10.5,axis="v",over=0.18)
    s.steps(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.5,w=2.8,top=0.75,n=3)
    s.box(X(0.050)-0.28,X(0.050)+0.28,Y(0.05)-0.16,Y(0.05)+0.05,0.4,10.1,mat="trim")
    s.box(X(0.162)-0.28,X(0.162)+0.28,Y(0.05)-0.16,Y(0.05)+0.05,0.4,10.1,mat="trim")
    s.box(X(0.275)-0.28,X(0.275)+0.28,Y(0.05)-0.16,Y(0.05)+0.05,0.4,10.1,mat="trim")
    s.box(X(0.387)-0.28,X(0.387)+0.28,Y(0.05)-0.16,Y(0.05)+0.05,0.4,10.1,mat="trim")
    s.box(X(0.500)-0.28,X(0.500)+0.28,Y(0.05)-0.16,Y(0.05)+0.05,0.4,10.1,mat="trim")
    s.box(X(0.613)-0.28,X(0.613)+0.28,Y(0.05)-0.16,Y(0.05)+0.05,0.4,10.1,mat="trim")
    s.box(X(0.725)-0.28,X(0.725)+0.28,Y(0.05)-0.16,Y(0.05)+0.05,0.4,10.1,mat="trim")
    s.box(X(0.837)-0.28,X(0.837)+0.28,Y(0.05)-0.16,Y(0.05)+0.05,0.4,10.1,mat="trim")
    s.box(X(0.950)-0.28,X(0.950)+0.28,Y(0.05)-0.16,Y(0.05)+0.05,0.4,10.1,mat="trim")

def stage5(s):
# shallow gable centred on flat roof, limestone belt/cornice, portico pediment emphasis
    s.roof_gable(X(0.22),X(0.78),Y(0.30),Y(0.80),12.2,13.6,axis="u",over=0.2)
    s.band(X(0.05),X(0.95),Y(0.05),Y(0.95),3.55,3.85,mat="trim",off=0.07)
    s.band(X(0.05),X(0.95),Y(0.05),Y(0.95),0,1.5,mat="accent",off=0.08)
    s.box(X(0.30),X(0.70),Y(0.0)-0.22,Y(0.07),9.35,9.75,mat="trim")
    s.brackets(((X(0.07),Y(0.04)),(X(0.93),Y(0.04))),10.55,n=18)
    for t in (0.111,0.222,0.333,0.667,0.778,0.889):
        s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),t,1.05,5.4,8.6,"rect")

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.5m, total 12.2m from Section 7/photo proportions; Overture height 6.690124988555908.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
