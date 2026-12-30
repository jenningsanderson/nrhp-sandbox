#!/usr/bin/env python3
"""St. Olaf Lutheran Church (15000106), 601 6th St., NE., Devils Lake.
Evidence read/viewed 2026-12-30: St Olaf Lutheran 1930 Late Gothic Revival brick limestone trim, cruciform 60x115ft plus 16ft front stairs, main body 41ft wide, floor 7ft above grade, pointed-arch stained glass, steeply pitched 10/12 roof, spire copper, stair tower SW corner, faces south. 1954/1987 east additions excluded. Photos placeholder; figures in Text PDF. Section 7 read.
Match: point-in score 90 but 1053m2 outline includes east additions; cruciform 1930 church modeled in west portion, held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='15000106'; NAME='St. Olaf Lutheran Church'; GERS='e1e7b844-401b-43d1-8009-f8df7c00fb3d'
ANG=-8.2; EAVE=8.5; TOTAL=14.5
WALL=[0.58, 0.32, 0.26, 1]; ROOF=[0.36, 0.34, 0.33, 1]; ACCENT=[0.86, 0.82, 0.72, 1]; TEXTURE='brick'
ANCHOR=(-98.85692797,48.11402108)
FOOTPRINTS=[
 {"gersId": 'e1e7b844-401b-43d1-8009-f8df7c00fb3d', "version": 2, "outline": [[-98.8566904, 48.1139328], [-98.8566864, 48.1142679], [-98.8570831, 48.1142701], [-98.8570867, 48.1139797], [-98.857027, 48.1139794], [-98.8570274, 48.1139449], [-98.8569443, 48.1139444], [-98.8569438, 48.113979], [-98.856895, 48.1139787], [-98.8568956, 48.1139339], [-98.8566904, 48.1139328]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b00000005b3f803d4b658c08af89859950e484064bb31f3d3b658c0c6bd9e54a00e4840131d1373dab658c090341367a00e48408a952c82dab658c036f405e3960e48407f32c687d9b658c077b581e0960e4840a9b17389d9b658c0e38519bf950e484097bfe72cd8b658c0fbc7e7ba950e4840a3e0ce2ad8b658c024b726dd960e4840c746205ed7b658c06578a2da960e48408685a460d7b658c0ef33d362950e484005b3f803d4b658c08af89859950e4840',-98.85692797,48.11402108)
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
    s.walls(X(0.08),X(0.62),Y(0.06),Y(0.94),0,8.5)
    s.roof_gable(X(0.08),X(0.62),Y(0.06),Y(0.94),8.5,14.5,axis="v")
    s.walls(X(0.02),X(0.98),Y(0.55),Y(0.72),0,7.0)
    s.roof_gable(X(0.02),X(0.98),Y(0.55),Y(0.72),7.0,10.5,axis="u")
    s.box(X(0.12)-1.7,X(0.12)+1.7,Y(0.12)-1.7,Y(0.12)+1.7,0,11.0,mat="wall")

def identity(s):
    s.win(((X(0.08),Y(0.06)),(X(0.62),Y(0.06))),0.167,1.15,2.6,7.2,"gothic")
    s.win(((X(0.08),Y(0.06)),(X(0.62),Y(0.06))),0.500,1.15,2.6,7.2,"gothic")
    s.win(((X(0.08),Y(0.06)),(X(0.62),Y(0.06))),0.833,1.15,2.6,7.2,"gothic")
    s.win(((X(0.62),Y(0.06)),(X(0.62),Y(0.94))),0.100,1.15,2.6,7.2,"gothic")
    s.win(((X(0.08),Y(0.94)),(X(0.08),Y(0.06))),0.100,1.15,2.6,7.2,"gothic")
    s.win(((X(0.62),Y(0.06)),(X(0.62),Y(0.94))),0.300,1.15,2.6,7.2,"gothic")
    s.win(((X(0.08),Y(0.94)),(X(0.08),Y(0.06))),0.300,1.15,2.6,7.2,"gothic")
    s.win(((X(0.62),Y(0.06)),(X(0.62),Y(0.94))),0.500,1.15,2.6,7.2,"gothic")
    s.win(((X(0.08),Y(0.94)),(X(0.08),Y(0.06))),0.500,1.15,2.6,7.2,"gothic")
    s.win(((X(0.62),Y(0.06)),(X(0.62),Y(0.94))),0.700,1.15,2.6,7.2,"gothic")
    s.win(((X(0.08),Y(0.94)),(X(0.08),Y(0.06))),0.700,1.15,2.6,7.2,"gothic")
    s.win(((X(0.62),Y(0.06)),(X(0.62),Y(0.94))),0.900,1.15,2.6,7.2,"gothic")
    s.win(((X(0.08),Y(0.94)),(X(0.08),Y(0.06))),0.900,1.15,2.6,7.2,"gothic")
    s.win(((X(0.08),Y(0.06)),(X(0.62),Y(0.06))),0.5,1.8,0.15,3.6,"door")

def finish(s):
    s.box(X(0.12)-1.3,X(0.12)+1.3,Y(0.12)-1.3,Y(0.12)+1.3,11.0,13.2,mat="wall")
    s.win(((X(0.12)-1.3,Y(0.12)-1.3),(X(0.12)+1.3,Y(0.12)-1.3)),0.5,0.9,11.4,12.9,"gothic")
    s.cone(X(0.12),Y(0.12),1.65,13.2,19.6,mat="accent",seg=6)
    s.win(((X(0.12)-1.7,Y(0.12)-1.7),(X(0.12)+1.7,Y(0.12)-1.7)),0.5,0.95,7.8,10.3,"gothic")
    s.steps(((X(0.08),Y(0.06)),(X(0.62),Y(0.06))),0.5,w=2.8,top=0.75,n=3)
    s.box(X(0.12)-0.09,X(0.12)+0.09,Y(0.12)-0.09,Y(0.12)+0.09,19.6,21.0,mat="trim")
    s.box(X(0.12)-0.5,X(0.12)+0.5,Y(0.12)-0.09,Y(0.12)+0.09,20.45,20.63,mat="trim")

def stage5(s):
# stair-tower buttresses, raised-floor stair, limestone trim bands
    for fx,fy in ((0.12,0.12),):
        s.box(X(fx)-2.15,X(fx)-1.55,Y(fy)-2.15,Y(fy)-1.55,0,7.5,mat="wall")
        s.box(X(fx)+1.55,X(fx)+2.15,Y(fy)-2.15,Y(fy)-1.55,0,7.5,mat="wall")
    s.band(X(0.08),X(0.62),Y(0.06),Y(0.94),0,2.1,mat="accent",off=0.07)
    s.band(X(0.08),X(0.62),Y(0.06),Y(0.94),2.1,2.38,mat="trim",off=0.09)
    s.steps(((X(0.08),Y(0.06)),(X(0.62),Y(0.06))),0.5,w=5.0,top=2.1,n=8)
    s.win(((X(0.08),Y(0.06)),(X(0.62),Y(0.06))),0.5,2.0,8.6,12.4,"gothic")

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.5m, total 14.5m from Section 7/photo proportions; Overture height 6.024183750152588.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
