#!/usr/bin/env python3
"""Old Armory (85000787), 320 1st Ave., E., Williston.
Evidence read/viewed 2026-12-30: 1915-16 solid brick armory 50x130ft two stories+basement, castle antecedents, two brick shades, prominent round turret NW corner, concrete west entrance, enlarged piers, semicircular arches over entrances/windows, crenelated parapet removed, 18-pane auditorium windows sides, 12-pane front/turret. Photo viewed.
Match: certain: point-in-footprint score 90, outline incl. turret fits 50x130ft. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
judge gate), stage-5 fix of judge largest discrepancy; re-judge pending, no self-judging."""
import math, sys
from pathlib import Path
REF='85000787'; NAME='Old Armory'; GERS='3a69b749-4be5-4715-8b77-cd9b8c806244'
ANG=7; EAVE=9.6; TOTAL=12.4
WALL=[0.55, 0.36, 0.28, 1]; ROOF=[0.38, 0.35, 0.33, 1]; ACCENT=[0.38, 0.24, 0.2, 1]; TEXTURE='brick'
ANCHOR=(-103.62014805,48.14752744166666)
FOOTPRINTS=[
 {"gersId": '3a69b749-4be5-4715-8b77-cd9b8c806244', "version": 2, "outline": [[-103.6202568, 48.1475147], [-103.6202304, 48.1475115], [-103.6202081, 48.1473932], [-103.6196873, 48.147437], [-103.6197161, 48.1475894], [-103.6201848, 48.14755], [-103.6201944, 48.1475628], [-103.6202184, 48.1475724], [-103.6202472, 48.1475692], [-103.6202713, 48.1475612], [-103.6202833, 48.1475436], [-103.6202785, 48.1475243], [-103.6202568, 48.1475147]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d000000c9c79349b2e759c0f216fec2e11248400affd8dab1e759c0572426a8e1124840b78d507db1e759c08fd3c6c7dd124840c7cfebf4a8e759c0349c3237df1248408093b76da9e759c03e1e9f35e41248407c5e961bb1e759c02d431cebe2124840644ada43b1e759c0980d7c56e3124840281884a8b1e759c068e503a7e3124840e0db4f21b2e759c0cdf22b8ce31248406f096586b2e759c04a141049e312484051f0b9b8b2e759c0f75d6cb5e21248405dfa97a4b2e759c0c2ee8513e2124840c9c79349b2e759c0f216fec2e1124840',-103.62014805,48.14752744166666)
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
    s.walls(X(0.14),X(0.98),Y(0.10),Y(0.86),0,EAVE)
    s.box(X(0.14),X(0.98),Y(0.10),Y(0.86),EAVE,EAVE+0.45,mat='roof')
    s.cyl(X(0.10),Y(0.72),3.6,0,11.6,mat='wall',seg=16)

def identity(s):
    s.win(((X(0.14),Y(0.86)),(X(0.14),Y(0.1))),0.167,1.2,4.6,7.6,"rect",mat='roof')
    s.win(((X(0.14),Y(0.86)),(X(0.14),Y(0.1))),0.500,1.2,4.6,7.6,"rect",mat='roof')
    s.win(((X(0.14),Y(0.86)),(X(0.14),Y(0.1))),0.833,1.2,4.6,7.6,"rect",mat='roof')
    s.win(((X(0.14),Y(0.86)),(X(0.14),Y(0.1))),0.167,1.2,1.2,3.6,"rect",mat='roof')
    s.win(((X(0.14),Y(0.86)),(X(0.14),Y(0.1))),0.500,1.2,1.2,3.6,"rect",mat='roof')
    s.win(((X(0.14),Y(0.86)),(X(0.14),Y(0.1))),0.833,1.2,1.2,3.6,"rect",mat='roof')
    s.win(((X(0.98),Y(0.86)),(X(0.14),Y(0.86))),0.071,1.4,3.4,7.4,"rect",mat='roof')
    s.win(((X(0.98),Y(0.86)),(X(0.14),Y(0.86))),0.214,1.4,3.4,7.4,"rect",mat='roof')
    s.win(((X(0.98),Y(0.86)),(X(0.14),Y(0.86))),0.357,1.4,3.4,7.4,"rect",mat='roof')
    s.win(((X(0.98),Y(0.86)),(X(0.14),Y(0.86))),0.500,1.4,3.4,7.4,"rect",mat='roof')
    s.win(((X(0.98),Y(0.86)),(X(0.14),Y(0.86))),0.643,1.4,3.4,7.4,"rect",mat='roof')
    s.win(((X(0.98),Y(0.86)),(X(0.14),Y(0.86))),0.786,1.4,3.4,7.4,"rect",mat='roof')
    s.win(((X(0.98),Y(0.86)),(X(0.14),Y(0.86))),0.929,1.4,3.4,7.4,"rect",mat='roof')
    s.win(((X(0.14),Y(0.1)),(X(0.98),Y(0.1))),0.071,1.4,3.4,7.4,"rect",mat='roof')
    s.win(((X(0.14),Y(0.1)),(X(0.98),Y(0.1))),0.214,1.4,3.4,7.4,"rect",mat='roof')
    s.win(((X(0.14),Y(0.1)),(X(0.98),Y(0.1))),0.357,1.4,3.4,7.4,"rect",mat='roof')
    s.win(((X(0.14),Y(0.1)),(X(0.98),Y(0.1))),0.500,1.4,3.4,7.4,"rect",mat='roof')
    s.win(((X(0.14),Y(0.1)),(X(0.98),Y(0.1))),0.643,1.4,3.4,7.4,"rect",mat='roof')
    s.win(((X(0.14),Y(0.1)),(X(0.98),Y(0.1))),0.786,1.4,3.4,7.4,"rect",mat='roof')
    s.win(((X(0.14),Y(0.1)),(X(0.98),Y(0.1))),0.929,1.4,3.4,7.4,"rect",mat='roof')
    s.win(((X(0.14),Y(0.86)),(X(0.14),Y(0.1))),0.5,1.7,0.4,3.8,"door")

def finish(s):
    s.cyl(X(0.10),Y(0.72),3.8,11.6,12.0,mat='accent',seg=16)
    s.cone(X(0.10),Y(0.72),3.85,12.0,TOTAL,mat='accent',seg=16)
    s.band(X(0.14),X(0.98),Y(0.10),Y(0.86),8.9,9.65,mat='accent',off=0.09)
    s.box(X(0.13),X(0.17),Y(0.12)-0.35,Y(0.12)+0.35,0,TOTAL,mat='accent')
    s.box(X(0.13),X(0.17),Y(0.84)-0.35,Y(0.84)+0.35,0,TOTAL,mat='accent')
    s.steps(((X(0.14),Y(0.86)),(X(0.14),Y(0.1))),0.5,w=3.4,top=0.9,n=4)

def stage5_fix(s):
    # Stage-5 fix: prominent turret with arched 12-pane windows; tall arched 18-pane auditorium windows; piers
    for h0,h1 in ((1.2,3.5),(4.6,7.5),(8.3,10.4)):
        for t in (0.22,0.5,0.78):
            s.win(((X(0.10)-3.68,Y(0.585)),(X(0.10)-3.68,Y(0.855))),t,0.95,h0,h1,"arch",mat='roof')
    for seg in (((X(0.98),Y(0.86)),(X(0.14),Y(0.86))),((X(0.14),Y(0.1)),(X(0.98),Y(0.1)))):
        for t in (0.071,0.214,0.357,0.5,0.643,0.786,0.929):
            s.win(seg,t,1.65,3.1,7.9,"arch",mat='roof')
    for f in (0.20,0.32,0.44,0.56,0.68,0.80,0.92):
        s.box(X(f)-0.32,X(f)+0.32,Y(0.845),Y(0.885),0,9.6,mat='accent')
        s.box(X(f)-0.32,X(f)+0.32,Y(0.075),Y(0.115),0,9.6,mat='accent')
    s.win(((X(0.14),Y(0.86)),(X(0.14),Y(0.1))),0.5,2.0,0.3,4.0,"arch",mat='roof')
    s.band(X(0.14),X(0.98),Y(0.10),Y(0.86),7.95,8.3,mat='trim',off=0.08)

def build():
    s=make(); massing(s); identity(s); finish(s); stage5_fix(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.6m, total 11.8m from Section 7/photo proportions; Overture height 7.55m.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
