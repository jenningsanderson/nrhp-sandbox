#!/usr/bin/env python3
"""Our Savior's Scandinavian Lutheran Church (05000060), 1 mi. N of NM 50 and 0.25 mi. W of Ward Cty Hwy 1, Coulee.
Evidence read/viewed 2026-12-30: Our Saviors Scandinavian Lutheran 1907 single-story wood-frame vernacular front-gabled church, vestibule tower front west with pyramidal skirting octagonal steeple eight gable-roofed round-arch openings bell weathervane, slightly narrower hip-roofed east section, cloak-room addition south of vestibule, wood clapboard, wood/asphalt shingle roof, stone perimeter foundation, brick chimney NE gable, tripartite fanlight double doors. Section 7 read; Photos PDF fetched.
Match: reassigned: sole 153m2 23x8m footprint at church/cemetery location; GIS point offset, nearest candidate 258m rejected; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='05000060'; NAME="Our Savior's Scandinavian Lutheran Church"; GERS='5c0a9da0-ce41-476b-ad6d-41b967aa58b6'
ANG=-89.9; EAVE=4.4; TOTAL=7.4
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.35, 0.4, 0.45, 1]; TEXTURE='clapboard'
ANCHOR=(-102.13514766666667,48.560392666666665)
FOOTPRINTS=[
 {"gersId": '5c0a9da0-ce41-476b-ad6d-41b967aa58b6', "version": 4, "outline": [[-102.135201, 48.560424], [-102.135201, 48.560401], [-102.135263, 48.560401], [-102.135263, 48.560353], [-102.134979, 48.560353], [-102.134979, 48.560424], [-102.135201, 48.560424]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000bc581822a78859c05ef23ff9bb474840bc581822a78859c0a6d24f38bb474840f7562426a88859c0a6d24f38bb474840f7562426a88859c0959ba8a5b947484065a9f57ea38859c0959ba8a5b947484065a9f57ea38859c05ef23ff9bb474840bc581822a78859c05ef23ff9bb474840',-102.13514766666667,48.560392666666665)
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
    s.walls(X(0.2),X(0.82),Y(0.18),Y(0.82),0,4.4)
    s.roof_gable(X(0.2),X(0.82),Y(0.18),Y(0.82),4.4,7.4,axis="v")
    s.box(X(0.5)-1.7,X(0.5)+1.7,Y(0.1)-1.7,Y(0.1)+1.7,0,7.0,mat="wall")
    s.walls(X(0.28),X(0.72),Y(0.82),Y(0.98),0,3.6)
    s.roof_hip(X(0.28),X(0.72),Y(0.82),Y(0.98),3.6,5.6,2.0)

def identity(s):
    s.win(((X(0.82),Y(0.18)),(X(0.82),Y(0.82))),0.125,0.9,1.4,3.4,"arch")
    s.win(((X(0.2),Y(0.82)),(X(0.2),Y(0.18))),0.125,0.9,1.4,3.4,"arch")
    s.win(((X(0.82),Y(0.18)),(X(0.82),Y(0.82))),0.375,0.9,1.4,3.4,"arch")
    s.win(((X(0.2),Y(0.82)),(X(0.2),Y(0.18))),0.375,0.9,1.4,3.4,"arch")
    s.win(((X(0.82),Y(0.18)),(X(0.82),Y(0.82))),0.625,0.9,1.4,3.4,"arch")
    s.win(((X(0.2),Y(0.82)),(X(0.2),Y(0.18))),0.625,0.9,1.4,3.4,"arch")
    s.win(((X(0.82),Y(0.18)),(X(0.82),Y(0.82))),0.875,0.9,1.4,3.4,"arch")
    s.win(((X(0.2),Y(0.82)),(X(0.2),Y(0.18))),0.875,0.9,1.4,3.4,"arch")

def finish(s):
    s.pyramid(X(0.5),Y(0.1),1.95,1.95,7.0,7.9)
    s.cyl(X(0.5),Y(0.1),1.45,7.9,10.1,mat="wall",seg=8)
    s.win(((X(0.5)-1.45,Y(0.1)-1.45),(X(0.5)+1.45,Y(0.1)-1.45)),0.5,0.85,8.25,9.95,"arch")
    s.win(((X(0.5)+1.45,Y(0.1)-1.45),(X(0.5)+1.45,Y(0.1)+1.45)),0.5,0.85,8.25,9.95,"arch")
    s.win(((X(0.5)-1.45,Y(0.1)+1.45),(X(0.5)-1.45,Y(0.1)-1.45)),0.5,0.85,8.25,9.95,"arch")
    s.cone(X(0.5),Y(0.1),1.65,10.1,13.4,mat="roof",seg=8)
    s.box(X(0.5)-0.06,X(0.5)+0.06,Y(0.1)-0.06,Y(0.1)+0.06,13.4,14.5,mat="trim")
    s.box(X(0.5)-0.45,X(0.5)+0.45,Y(0.1)-0.06,Y(0.1)+0.06,14.25,14.42,mat="trim")
    s.win(((X(0.5)-1.7,Y(0.1)-1.7),(X(0.5)+1.7,Y(0.1)-1.7)),0.5,0.95,3.8,6.3,"gothic")
    s.chimney(X(0.7),Y(0.85),5.6,7.8,0.85)

def stage5(s):
# fanlight double doors, foundation band, nave arch rhythm
    s.win(((X(0.5)-1.7,Y(0.1)-1.7),(X(0.5)+1.7,Y(0.1)-1.7)),0.5,1.9,0.1,3.4,"door")
    s.win(((X(0.5)-1.7,Y(0.1)-1.7),(X(0.5)+1.7,Y(0.1)-1.7)),0.5,1.9,3.45,4.45,"arch")
    s.band(X(0.2),X(0.82),Y(0.18),Y(0.82),0,0.65,mat="trim",off=0.06)
    s.steps(((X(0.5)-1.7,Y(0.1)-1.7),(X(0.5)+1.7,Y(0.1)-1.7)),0.5,w=3.0,top=0.6,n=3)

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4m, total 7.4m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
