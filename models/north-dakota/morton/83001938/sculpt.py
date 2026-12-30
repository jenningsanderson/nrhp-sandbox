#!/usr/bin/env python3
"""Lewis and Clark Hotel (83001938), 404 W. Main St., Mandan.
Evidence: Four-story brown Hebron brick hotel, 100ft Main St facade, extends 130ft down Third Ave NW, attached 50ft one-story commercial building west; Sullivanesque terra-cotta: projecting cornice above first floor, flower-motif squares, pilasters with stepped capitals, large terra-cotta cornice and parapet pilasters; south ten bays, east thirteen bays, wood double-hung windows divided by vertical muntins, central south entrance with metal canopy, large storefront windows with three-part transoms. Section 7 + Photos read/viewed 2026-12-30.
Match: certain: point-in-footprint score 90.0, 672.5m2; 28.5x34.4m vs 100x130ft nomination. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='83001938'; NAME='Lewis and Clark Hotel'; GERS='33359763-dce2-445a-9852-97a21ab2f7ce'
ANG=-79; EAVE=15.0; TOTAL=16.3
WALL=[0.52, 0.34, 0.24, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.85, 0.78, 0.64, 1]; TEXTURE='brick'
ANCHOR=(-100.8948093333, 46.8260229667)
FOOTPRINTS=[
 {"gersId": '33359763-dce2-445a-9852-97a21ab2f7ce', "version": 1, "outline": [[-100.8949673, 46.8258613], [-100.8947946, 46.825884], [-100.8948296, 46.8260047], [-100.8945599, 46.8260419], [-100.8945941, 46.8261566], [-100.8947624, 46.8261345], [-100.8947671, 46.8261496], [-100.8950417, 46.8261128], [-100.8949673, 46.8258613]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000531fed24473959c01a44b5d2b5694740cbe89150443959c014252191b669474089df5ee3443959c0d06ba285ba69474009b42a78403959c017d0b0bdbb69474074ac9c07413959c0f12fdd7fbf694740316c83c9433959c075cc79c6be6947405a023add433959c03fcd2445bf6947409983fb5c483959c04b677110be694740531fed24473959c01a44b5d2b5694740',-100.8948093333,46.8260229667)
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
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,TOTAL,mat="roof")

def identity(s):
    for h0,h1 in ((5.6,8.0),(9.1,11.5),(12.6,14.6)):
        for i in range(10): s.win(SEG_S,(i+0.5)/10,1.15,h0,h1)
        for i in range(13): s.win(SEG_E,(i+0.5)/13,1.1,h0,h1)
    for i in range(8): s.win(SEG_S,(i+0.5)/8,2.3,0.6,3.9)
    for i in range(10): s.win(SEG_E,(i+0.5)/10,2.1,0.6,3.9)
    s.win(SEG_S,0.5,2.2,0.3,3.8,"door")

def finish(s):
    s.band(U0,U1,V0,V1,4.25,4.85,mat="trim",off=0.14)
    s.band(U0,U1,V0,V1,14.55,15.15,mat="trim",off=0.16)
    for i in range(11):
        u=U0+WD*i/10; s.box(u-0.28,u+0.28,V0-0.16,V0+0.12,4.85,14.55,mat="wall")
    s.box(CU-2.6,CU+2.6,V0-1.5,V0+0.05,3.85,4.08,mat="accent")  # entrance canopy
    s.steps(SEG_S,0.5,w=3.2,top=0.3,n=2)
    # stage-5 fix: terra-cotta pilasters both facades, flower squares, transoms, canopy supports
    for i in range(14):
        v=V0+DP*i/13; s.box(U1-0.14,U1+0.18,v-0.27,v+0.27,4.85,14.55,mat="wall")  # east pilasters
    for i in range(11):
        u=U0+WD*i/10; s.box(u-0.42,u+0.42,V0-0.24,V0+0.1,14.15,14.62,mat="accent")  # stepped capitals
    for h in (8.35,11.85):
        for i in range(10): s.box(U0+WD*(i+0.5)/10-0.3,U0+WD*(i+0.5)/10+0.3,V0-0.2,V0+0.02,h,h+0.6,mat="accent")  # flower squares S
        for i in range(13): s.box(U1-0.02,U1+0.2,V0+DP*(i+0.5)/13-0.3,V0+DP*(i+0.5)/13+0.3,h,h+0.6,mat="accent")  # flower squares E
    s.brackets(SEG_S,14.55,n=20); s.brackets(SEG_E,14.55,n=24)
    for i in range(8):
        u=U0+WD*(i+0.5)/8; s.box(u-1.15,u+1.15,V0-0.18,V0+0.02,3.25,3.85,mat="accent")  # three-part transom S
    for i in range(10):
        v=V0+DP*(i+0.5)/10; s.box(U1-0.02,U1+0.18,v-1.05,v+1.05,3.25,3.85,mat="accent")  # transom E
    for du in (-2.35,2.35): s.column(CU+du,V0-1.35,0,3.85,r=0.09)  # canopy supports
    s.box(CU-2.6,CU+2.6,V0-1.62,V0-1.35,3.7,4.18,mat="accent")  # canopy fascia

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 15.0m four stories; parapet total 16.3m.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
