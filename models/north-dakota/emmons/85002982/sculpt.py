#!/usr/bin/env python3
"""Emmons County Courthouse (85002982), Fifth St., Linton.
Evidence read/viewed 2026-12-30: 1934 Art Deco/Moderne, faces east, two-story original + one-story 1983 north addition, local brick, flat roofs, buff Mankato stone trim, main rectangle 134x51ft, rear/west 72x51ft gymnasium-auditorium bay, north addition 38.5x40.5ft connected by 9.5ft vestibule, colored enamel transom over paired panes, thirteen carved stone spandrels. Photo: central raised entrance bay, vertical window strips, parapet. Section 7 + Photos read/viewed.
Match: certain: point-in-footprint merged courthouse complex outline 1203.7m2; original+gym+north addition volumes modelled, merged footprint flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging). Stage-5 fix round 2026-12-30 addressing the independent judge's largest discrepancy (see README stage-5 note); regression-checked, regular openings kept."""
import math, sys
from pathlib import Path
REF='85002982'; NAME='Emmons County Courthouse'; GERS='69eea802-5f29-4934-b343-ee62cad563ad'
ANG=0; EAVE=8.6; TOTAL=9.6
WALL=[0.62, 0.42, 0.3, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.2, 0.3, 0.34, 1]; TEXTURE='brick'
ANCHOR=(-100.23678000999999,46.26708017)
FOOTPRINTS=[
 {"gersId": '69eea802-5f29-4934-b343-ee62cad563ad', "version": 2, "outline": [[-100.2366064, 46.2668376], [-100.2366091, 46.267205], [-100.2366722, 46.2672048], [-100.2366732, 46.2673497], [-100.2368128, 46.2673492], [-100.2368111, 46.2671268], [-100.2369994, 46.2671262], [-100.2369976, 46.2668824], [-100.2368093, 46.2668831], [-100.236809, 46.2668369], [-100.2366064, 46.2668376]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b0000008e812b8f240f59c0ecab06bc27224740e79b7e9a240f59c0f12900c633224740d5b727a3250f59c0c8aa52c433224740bd7559a7250f59c0360cd583382247408cd1dff0270f59c04e4ea37f382247401b75bee9270f59c04cf1023631224740fc0a88ff2a0f59c0cf73fa3031224740c04efbf72a0f59c062f0d53329224740e0b831e2270f59c0742db539292247408099efe0270f59c0da6e27b6272247408e812b8f240f59c0ecab06bc27224740',-100.23678000999999,46.26708017)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
SEG_S=((U0,V0),(U1,V0)); SEG_N=((U1,V1),(U0,V1))
SEG_E=((U1,V0),(U1,V1)); SEG_W=((U0,V1),(U0,V0))
def make():
    return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(-2.3,13.3,-26.8,13.8,0,EAVE)  # main block, east front x=13.3 (local m)
    s.box(-2.3,13.3,-26.8,13.8,EAVE,EAVE+0.45,mat="roof")
    s.walls(-16.9,-2.3,-21.9,5.1,0,7.4)  # rear/west gymnasium-auditorium bay
    s.box(-16.9,-2.3,-21.9,5.1,7.4,7.85,mat="roof")
    s.walls(-2.4,8.2,5.1,29.8,0,4.6)  # 1983 north addition (one story)
    s.box(-2.4,8.2,5.1,29.8,4.6,5.0,mat="roof")
    s.walls(11.4,14.5,-4.9,3.7,0,TOTAL)  # central raised entrance bay, projecting
    s.box(11.4,14.72,-5.12,3.92,TOTAL-0.35,TOTAL+0.08,mat="trim")  # stone bay cap
    s.box(12.2,14.55,-3.4,2.2,TOTAL+0.08,TOTAL+0.5,mat="wall")  # stepped parapet

def identity(s):
    s.win(((14.5,-4.9),(14.5,3.7)),0.5,2.6,0.25,3.5,"door")
    for y in (-23.5,-19.5,-15.5,-11.5,-7.5,6.5,10.5):
        s.win(((13.3,-26.8),(13.3,13.8)),(y+26.8)/40.6,1.35,1.5,7.9)  # vertical strips
    for y in (-3.1,-0.6,1.9):
        s.win(((14.5,-4.9),(14.5,3.7)),(y+4.9)/8.6,1.25,4.3,8.9)  # bay strips, regular
    for y in (-18,-12,-6,0):
        s.win(((-16.9,5.1),(-16.9,-21.9)),(5.1-y)/27.0,1.5,2.4,6.2)
    for x in (-12,-7,-2,3,8):
        s.win(((13.3,-26.8),(-2.3,-26.8)),(13.3-x)/15.6,1.3,1.5,7.4)
    for y in (10,16,22,27):
        s.win(((8.2,5.1),(8.2,29.8)),(y-5.1)/24.7,1.5,1.2,3.7)
        s.win(((-2.4,29.8),(-2.4,5.1)),(29.8-y)/24.7,1.5,1.2,3.7)

def finish(s):
    s.band(-2.3,13.3,-26.8,13.8,8.05,8.62,mat="trim",off=0.09)  # Mankato stone parapet trim
    s.band(-2.3,13.3,-26.8,13.8,0.0,0.7,mat="trim",off=0.06)
    for i in range(13):  # thirteen carved stone spandrels
        y=-24.5+3.05*i
        s.box(13.28,13.62,y-0.78,y+0.78,4.18,5.22,mat="trim")
        s.box(13.6,13.7,y-0.45,y+0.45,4.45,4.95,mat="accent")  # relief inset
    s.box(14.48,14.78,-2.15,0.95,3.58,4.32,mat="accent")  # enamel transom
    s.box(14.44,14.82,-2.3,1.1,4.32,4.48,mat="trim")
    s.band(-2.3,13.3,-26.8,13.8,4.05,4.28,mat="trim",off=0.08)  # spandrel-line band
    s.steps(((14.5,-4.9),(14.5,3.7)),0.5,w=3.6,top=0.35,n=2)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 8.6m two-story, parapet/entrance bay total 9.6m; Overture height 6.450m mean over merged complex.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
