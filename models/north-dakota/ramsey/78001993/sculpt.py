#!/usr/bin/env python3
"""US Post Office and Courthouse (78001993), 502 4th St., Devils Lake.
Evidence read/viewed 2026-12-30: US Post Office and Courthouse 1910 Greek Revival Ionic, 3.5-story steel frame granite/limestone, 84x68ft rectangular, pavilion/stairway north principal facade, rear pavilion south, grey limestone, copper-sheathed hip roof, granite ashlar foundation water table, three horizontal zones, entablature balustrade parapet, 5 bays center 3 pavilion segmental-arch apertures granite stairs light posts. Section 7 read; Photos PDF fetched.
Match: certain: point-in named Lake Region Heritage Center footprint score 90; 84x68ft matches 526m2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='78001993'; NAME='US Post Office and Courthouse'; GERS='14db5235-4972-422c-ae37-95926835b414'
ANG=-135.7; EAVE=12.5; TOTAL=15.5
WALL=[0.8, 0.77, 0.69, 1]; ROOF=[0.36, 0.54, 0.47, 1]; ACCENT=[0.62, 0.6, 0.55, 1]; TEXTURE='ashlar'
ANCHOR=(-98.858559775,48.11153365625)
FOOTPRINTS=[
 {"gersId": '14db5235-4972-422c-ae37-95926835b414', "version": 2, "outline": [[-98.8586497, 48.1115978], [-98.8586498, 48.1115895], [-98.8587337, 48.1115899], [-98.8587356, 48.1114393], [-98.8586789, 48.111439], [-98.8586792, 48.1114133], [-98.8584368, 48.111412], [-98.8584365, 48.1114377], [-98.8583713, 48.1114373], [-98.8583694, 48.1115879], [-98.858479, 48.1115885], [-98.8584789, 48.1115969], [-98.8585126, 48.1115971], [-98.8585125, 48.1116071], [-98.8586162, 48.1116076], [-98.8586163, 48.1115976], [-98.8586497, 48.1115978]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000011000000180edf1df4b658c01ca732d6480e4840e26d4a1ef4b658c0db899290480e4840475e317ef5b658c02e88ed93480e48404d7a2986f5b658c09c7e9aa4430e4840fa505898f4b658c0dd3f16a2430e484059709a99f4b658c073eb7fca420e4840b56be7a0f0b658c0e43098bf420e4840554ca59ff0b658c04f852e97430e4840cd542d8eefb658c0fb86d393430e4840c7383586efb658c08e902683480e48406153e751f1b658c00b0e2f88480e484096f37b51f1b658c0e1eaa5ce480e48400d0dd5def1b658c00a6a53d0480e484043ad69def1b658c02e403624490e484036b45c91f3b658c016fe6728490e48400014c891f3b658c0f32785d4480e4840180edf1df4b658c01ca732d6480e4840',-98.858559775,48.11153365625)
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
    s.walls(X(0.06),X(0.94),Y(0.08),Y(0.92),0,12.5)
    s.roof_hip(X(0.06),X(0.94),Y(0.08),Y(0.92),12.5,15.5,3.2)
    s.box(X(0.28),X(0.72),Y(0.0),Y(0.08),0,0.7,mat="accent")
    s.box(X(0.28),X(0.72),Y(0.0),Y(0.1),11.5,12.05,mat="trim")

def identity(s):
    s.win(((X(0.06),Y(0.08)),(X(0.94),Y(0.08))),0.100,1.25,1.4,4.4,"arch")
    s.win(((X(0.06),Y(0.08)),(X(0.94),Y(0.08))),0.300,1.25,1.4,4.4,"arch")
    s.win(((X(0.06),Y(0.08)),(X(0.94),Y(0.08))),0.700,1.25,1.4,4.4,"arch")
    s.win(((X(0.06),Y(0.08)),(X(0.94),Y(0.08))),0.900,1.25,1.4,4.4,"arch")
    s.win(((X(0.94),Y(0.08)),(X(0.94),Y(0.92))),0.125,1.25,1.4,4.4,"arch")
    s.win(((X(0.06),Y(0.92)),(X(0.06),Y(0.08))),0.125,1.25,1.4,4.4,"arch")
    s.win(((X(0.94),Y(0.08)),(X(0.94),Y(0.92))),0.375,1.25,1.4,4.4,"arch")
    s.win(((X(0.06),Y(0.92)),(X(0.06),Y(0.08))),0.375,1.25,1.4,4.4,"arch")
    s.win(((X(0.94),Y(0.08)),(X(0.94),Y(0.92))),0.625,1.25,1.4,4.4,"arch")
    s.win(((X(0.06),Y(0.92)),(X(0.06),Y(0.08))),0.625,1.25,1.4,4.4,"arch")
    s.win(((X(0.94),Y(0.08)),(X(0.94),Y(0.92))),0.875,1.25,1.4,4.4,"arch")
    s.win(((X(0.06),Y(0.92)),(X(0.06),Y(0.08))),0.875,1.25,1.4,4.4,"arch")
    s.win(((X(0.06),Y(0.08)),(X(0.94),Y(0.08))),0.100,1.2,6.0,9.0,"rect")
    s.win(((X(0.06),Y(0.08)),(X(0.94),Y(0.08))),0.300,1.2,6.0,9.0,"rect")
    s.win(((X(0.06),Y(0.08)),(X(0.94),Y(0.08))),0.500,1.2,6.0,9.0,"rect")
    s.win(((X(0.06),Y(0.08)),(X(0.94),Y(0.08))),0.700,1.2,6.0,9.0,"rect")
    s.win(((X(0.06),Y(0.08)),(X(0.94),Y(0.08))),0.900,1.2,6.0,9.0,"rect")
    s.win(((X(0.94),Y(0.08)),(X(0.94),Y(0.92))),0.125,1.2,6.0,9.0,"rect")
    s.win(((X(0.06),Y(0.92)),(X(0.06),Y(0.08))),0.125,1.2,6.0,9.0,"rect")
    s.win(((X(0.94),Y(0.08)),(X(0.94),Y(0.92))),0.375,1.2,6.0,9.0,"rect")
    s.win(((X(0.06),Y(0.92)),(X(0.06),Y(0.08))),0.375,1.2,6.0,9.0,"rect")
    s.win(((X(0.94),Y(0.08)),(X(0.94),Y(0.92))),0.625,1.2,6.0,9.0,"rect")
    s.win(((X(0.06),Y(0.92)),(X(0.06),Y(0.08))),0.625,1.2,6.0,9.0,"rect")
    s.win(((X(0.94),Y(0.08)),(X(0.94),Y(0.92))),0.875,1.2,6.0,9.0,"rect")
    s.win(((X(0.06),Y(0.92)),(X(0.06),Y(0.08))),0.875,1.2,6.0,9.0,"rect")
    s.win(((X(0.06),Y(0.08)),(X(0.94),Y(0.08))),0.100,1.1,10.0,12.0,"rect")
    s.win(((X(0.06),Y(0.08)),(X(0.94),Y(0.08))),0.300,1.1,10.0,12.0,"rect")
    s.win(((X(0.06),Y(0.08)),(X(0.94),Y(0.08))),0.500,1.1,10.0,12.0,"rect")
    s.win(((X(0.06),Y(0.08)),(X(0.94),Y(0.08))),0.700,1.1,10.0,12.0,"rect")
    s.win(((X(0.06),Y(0.08)),(X(0.94),Y(0.08))),0.900,1.1,10.0,12.0,"rect")
    s.win(((X(0.94),Y(0.08)),(X(0.94),Y(0.92))),0.125,1.1,10.0,12.0,"rect")
    s.win(((X(0.06),Y(0.92)),(X(0.06),Y(0.08))),0.125,1.1,10.0,12.0,"rect")
    s.win(((X(0.94),Y(0.08)),(X(0.94),Y(0.92))),0.375,1.1,10.0,12.0,"rect")
    s.win(((X(0.06),Y(0.92)),(X(0.06),Y(0.08))),0.375,1.1,10.0,12.0,"rect")
    s.win(((X(0.94),Y(0.08)),(X(0.94),Y(0.92))),0.625,1.1,10.0,12.0,"rect")
    s.win(((X(0.06),Y(0.92)),(X(0.06),Y(0.08))),0.625,1.1,10.0,12.0,"rect")
    s.win(((X(0.94),Y(0.08)),(X(0.94),Y(0.92))),0.875,1.1,10.0,12.0,"rect")
    s.win(((X(0.06),Y(0.92)),(X(0.06),Y(0.08))),0.875,1.1,10.0,12.0,"rect")
    s.win(((X(0.06),Y(0.08)),(X(0.94),Y(0.08))),0.5,1.9,0.15,3.8,"door")

def finish(s):
    s.band(X(0.06),X(0.94),Y(0.08),Y(0.92),11.95,12.5,mat="trim",off=0.09)
    s.band(X(0.06),X(0.94),Y(0.08),Y(0.92),0,0.9,mat="accent",off=0.07)
    s.column(X(0.335),Y(0.02),0.7,11.5,0.2)
    s.column(X(0.445),Y(0.02),0.7,11.5,0.2)
    s.column(X(0.555),Y(0.02),0.7,11.5,0.2)
    s.column(X(0.665),Y(0.02),0.7,11.5,0.2)
    s.roof_gable(X(0.28),X(0.72),Y(0.0),Y(0.1),12.05,13.2,axis="v",over=0.18)
    s.steps(((X(0.06),Y(0.08)),(X(0.94),Y(0.08))),0.5,w=2.8,top=0.75,n=3)
    s.box(X(0.060)-0.28,X(0.060)+0.28,Y(0.08)-0.16,Y(0.08)+0.05,0.4,12.1,mat="trim")
    s.box(X(0.236)-0.28,X(0.236)+0.28,Y(0.08)-0.16,Y(0.08)+0.05,0.4,12.1,mat="trim")
    s.box(X(0.412)-0.28,X(0.412)+0.28,Y(0.08)-0.16,Y(0.08)+0.05,0.4,12.1,mat="trim")
    s.box(X(0.588)-0.28,X(0.588)+0.28,Y(0.08)-0.16,Y(0.08)+0.05,0.4,12.1,mat="trim")
    s.box(X(0.764)-0.28,X(0.764)+0.28,Y(0.08)-0.16,Y(0.08)+0.05,0.4,12.1,mat="trim")
    s.box(X(0.940)-0.28,X(0.940)+0.28,Y(0.08)-0.16,Y(0.08)+0.05,0.4,12.1,mat="trim")

def stage5(s):
# entablature + balustrade parapet, segmental-arch pavilion bays, granite stair, rear windows
    s.rail(((X(0.07),Y(0.07)),(X(0.93),Y(0.07))),12.55,13.55,n=25)
    s.rail(((X(0.07),Y(0.93)),(X(0.93),Y(0.93))),12.55,13.55,n=25)
    s.rail(((X(0.93),Y(0.07)),(X(0.93),Y(0.93))),12.55,13.55,n=21)
    s.rail(((X(0.07),Y(0.93)),(X(0.07),Y(0.07))),12.55,13.55,n=21)
    for t in (0.3,0.5,0.7):
        s.win(((X(0.06),Y(0.08)),(X(0.94),Y(0.08))),t,1.7,8.6,11.6,"arch")
        s.win(((X(0.94),Y(0.92)),(X(0.06),Y(0.92))),t,1.5,1.6,5.2,"arch")
        s.win(((X(0.94),Y(0.92)),(X(0.06),Y(0.92))),t,1.3,6.2,9.4,"rect")
    s.band(X(0.06),X(0.94),Y(0.08),Y(0.92),5.55,5.9,mat="trim",off=0.07)
    s.band(X(0.06),X(0.94),Y(0.08),Y(0.92),9.75,10.1,mat="trim",off=0.07)
    s.steps(((X(0.06),Y(0.08)),(X(0.94),Y(0.08))),0.5,w=7.0,top=1.6,n=7)

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 12.5m, total 15.5m from Section 7/photo proportions; Overture height 14.174325942993164.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
