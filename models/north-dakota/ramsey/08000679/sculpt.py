#!/usr/bin/env python3
"""Westminster Presbyterian Church (08000679), 501 5th St. NE., Devils Lake.
Evidence read/viewed 2026-12-30: Westminster Presbyterian 1915 brick church limestone trim, 43ft front/49ft rear x 86ft long, sanctuary+entry tower+north offices, charcoal rusticated base below stone water table, lighter Flemish-bond upper brick red stretchers/charcoal headers, 2.5-story dominated by 3-story 12x12ft bell tower SW corner with buttresses stone caps, arched main entrance double doors stained-glass half-circle transom, faces south. Photos placeholder; figures in Text PDF. Section 7 read.
Match: reassigned: 323m2 14x26m footprint at 501 5th St NE matches 43x86ft church; top candidate is Lake Region Public Library, rejected; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='08000679'; NAME='Westminster Presbyterian Church'; GERS='c94e1ae9-51af-4d65-93ba-2ed616f267b8'
ANG=-0.5; EAVE=7.6; TOTAL=11.4
WALL=[0.6, 0.36, 0.28, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.85, 0.8, 0.68, 1]; TEXTURE='brick'
ANCHOR=(-98.85858465,48.11312135)
FOOTPRINTS=[
 {"gersId": 'c94e1ae9-51af-4d65-93ba-2ed616f267b8', "version": 2, "outline": [[-98.8584967, 48.1132346], [-98.8586698, 48.1132355], [-98.8586726, 48.1130081], [-98.8584995, 48.1130072], [-98.8584967, 48.1132346]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000558e249cf1b658c048e3ab787e0e484006442d72f4b658c0849f38807e0e48402abeeb7df4b658c070d7a60c770e48407808e3a7f1b658c0341b1a05770e4840558e249cf1b658c048e3ab787e0e4840',-98.85858465,48.11312135)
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
    s.walls(X(0.08),X(0.92),Y(0.06),Y(0.94),0,7.6)
    s.roof_gable(X(0.08),X(0.92),Y(0.06),Y(0.94),7.6,11.4,axis="v")
    s.box(X(0.14)-1.9,X(0.14)+1.9,Y(0.12)-1.9,Y(0.12)+1.9,0,10.5,mat="wall")

def identity(s):
    s.win(((X(0.08),Y(0.06)),(X(0.92),Y(0.06))),0.250,1.05,1.8,5.4,"gothic")
    s.win(((X(0.08),Y(0.06)),(X(0.92),Y(0.06))),0.750,1.05,1.8,5.4,"gothic")
    s.win(((X(0.92),Y(0.06)),(X(0.92),Y(0.94))),0.100,1.05,1.8,5.4,"gothic")
    s.win(((X(0.08),Y(0.94)),(X(0.08),Y(0.06))),0.100,1.05,1.8,5.4,"gothic")
    s.win(((X(0.92),Y(0.06)),(X(0.92),Y(0.94))),0.300,1.05,1.8,5.4,"gothic")
    s.win(((X(0.08),Y(0.94)),(X(0.08),Y(0.06))),0.300,1.05,1.8,5.4,"gothic")
    s.win(((X(0.92),Y(0.06)),(X(0.92),Y(0.94))),0.500,1.05,1.8,5.4,"gothic")
    s.win(((X(0.08),Y(0.94)),(X(0.08),Y(0.06))),0.500,1.05,1.8,5.4,"gothic")
    s.win(((X(0.92),Y(0.06)),(X(0.92),Y(0.94))),0.700,1.05,1.8,5.4,"gothic")
    s.win(((X(0.08),Y(0.94)),(X(0.08),Y(0.06))),0.700,1.05,1.8,5.4,"gothic")
    s.win(((X(0.92),Y(0.06)),(X(0.92),Y(0.94))),0.900,1.05,1.8,5.4,"gothic")
    s.win(((X(0.08),Y(0.94)),(X(0.08),Y(0.06))),0.900,1.05,1.8,5.4,"gothic")

def finish(s):
    s.win(((X(0.14)-1.9,Y(0.12)-1.9),(X(0.14)+1.9,Y(0.12)-1.9)),0.5,0.95,7.3,9.8,"gothic")
    s.box(X(0.11)-0.4,X(0.11)+0.4,Y(0.06)-0.55,Y(0.06)+0.1,0,4.7,mat="wall")
    s.box(X(0.5)-0.4,X(0.5)+0.4,Y(0.06)-0.55,Y(0.06)+0.1,0,4.7,mat="wall")
    s.box(X(0.89)-0.4,X(0.89)+0.4,Y(0.06)-0.55,Y(0.06)+0.1,0,4.7,mat="wall")
    s.box(X(0.92)-0.1,X(0.92)+0.55,Y(0.3)-0.4,Y(0.3)+0.4,0,4.7,mat="wall")
    s.box(X(0.08)-0.55,X(0.08)+0.1,Y(0.3)-0.4,Y(0.3)+0.4,0,4.7,mat="wall")
    s.box(X(0.92)-0.1,X(0.92)+0.55,Y(0.55)-0.4,Y(0.55)+0.4,0,4.7,mat="wall")
    s.box(X(0.08)-0.55,X(0.08)+0.1,Y(0.55)-0.4,Y(0.55)+0.4,0,4.7,mat="wall")
    s.box(X(0.92)-0.1,X(0.92)+0.55,Y(0.8)-0.4,Y(0.8)+0.4,0,4.7,mat="wall")
    s.box(X(0.08)-0.55,X(0.08)+0.1,Y(0.8)-0.4,Y(0.8)+0.4,0,4.7,mat="wall")
    s.box(X(0.5)-0.09,X(0.5)+0.09,Y(0.06)-0.09,Y(0.06)+0.09,11.8,13.3,mat="trim")
    s.box(X(0.5)-0.5,X(0.5)+0.5,Y(0.06)-0.09,Y(0.06)+0.09,12.75,12.93,mat="trim")

def stage5(s):
# crenellated square tower top, stone caps, arched stained-glass facade
    s.box(X(0.14)-2.05,X(0.14)+2.05,Y(0.12)-2.05,Y(0.12)+2.05,10.5,11.0,mat="trim")
    for i in range(5):
        u=X(0.14)-1.8+i*0.9
        s.box(u-0.28,u+0.28,Y(0.12)-2.05,Y(0.12)-1.55,11.0,11.85,mat="wall")
        s.box(u-0.28,u+0.28,Y(0.12)+1.55,Y(0.12)+2.05,11.0,11.85,mat="wall")
        v=Y(0.12)-1.8+i*0.9
        s.box(X(0.14)-2.05,X(0.14)-1.55,v-0.28,v+0.28,11.0,11.85,mat="wall")
        s.box(X(0.14)+1.55,X(0.14)+2.05,v-0.28,v+0.28,11.0,11.85,mat="wall")
    s.win(((X(0.08),Y(0.06)),(X(0.92),Y(0.06))),0.5,2.3,2.0,6.8,"arch")
    s.band(X(0.08),X(0.92),Y(0.06),Y(0.94),0,1.35,mat="accent",off=0.07)
    s.band(X(0.08),X(0.92),Y(0.06),Y(0.94),1.35,1.62,mat="trim",off=0.09)

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m, total 11.4m from Section 7/photo proportions; Overture height 7.200071334838867.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
