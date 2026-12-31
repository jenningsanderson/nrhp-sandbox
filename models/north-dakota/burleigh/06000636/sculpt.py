#!/usr/bin/env python3
"""Grady, Fred and Gladys, House (06000636), 414 East Avenue F, Bismarck.
Evidence read/viewed 2026-12-30: Craftsman bungalow 1.5-story, lapped siding ground + wood shingles upper, side-facing gable, gabled wall dormers front (south, paired windows) + rear, gabled porch on square posts/knee wall with diamond shingles, exposed rafter tails/knee braces, oriel window east with shed roof, tripartite front window, rear flat-roof ell + attached garage. Photo viewed (south+east).
Match: score 36.0 but margin over 2nd candidate only 1.0; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='06000636'; NAME='Grady, Fred and Gladys, House'; GERS='25a10c4e-4b92-4076-901f-83784ac92c58'
ANG=0; EAVE=4.7; TOTAL=7.6
WALL=[0.82, 0.76, 0.66, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.4, 0.3, 0.22, 1]; TEXTURE='clapboard'
ANCHOR=(-100.785338, 46.8154725)
FOOTPRINTS=[
 {"gersId": '25a10c4e-4b92-4076-901f-83784ac92c58', "version": 1, "outline": [[-100.785433, 46.815512], [-100.785433, 46.815433], [-100.785243, 46.815433], [-100.785243, 46.815512], [-100.785433, 46.815512]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000bf0cc688443259c06ebf7cb262684740bf0cc688443259c0228ac91b606847406d1adb6b413259c0228ac91b606847406d1adb6b413259c06ebf7cb262684740bf0cc688443259c06ebf7cb262684740',-100.785338,46.8154725)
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
    s.walls(X(0.12),X(0.88),Y(0.22),Y(0.86),0,4.7)
    s.roof_gable(X(0.12),X(0.88),Y(0.22),Y(0.86),4.7,7.6,axis='u')
    s.walls(X(0.28),X(0.72),Y(0.04),Y(0.22),0,3.2)
    s.roof_gable(X(0.28),X(0.72),Y(0.04),Y(0.22),3.2,4.8,axis='v')
    s.walls(X(0.12),X(0.45),Y(0.86),Y(0.98),0,3.0)
    s.box(X(0.12),X(0.45),Y(0.86),Y(0.98),3.0,3.4,mat='roof')

def identity(s):
    s.win(((X(0.88),Y(0.22)),(X(0.12),Y(0.22))),0.300,1.2,0.15,2.90,"door")
    s.win(((X(0.88),Y(0.22)),(X(0.12),Y(0.22))),0.500,1.2,1.0,2.9,"rect")
    s.win(((X(0.88),Y(0.22)),(X(0.12),Y(0.22))),0.833,1.2,1.0,2.9,"rect")
    s.win(((X(0.88),Y(0.22)),(X(0.88),Y(0.86))),0.250,1.0,1.0,2.9,"rect")
    s.win(((X(0.88),Y(0.22)),(X(0.88),Y(0.86))),0.750,1.0,1.0,2.9,"rect")
    s.win(((X(0.12),Y(0.86)),(X(0.12),Y(0.22))),0.500,1.15,0.15,2.90,"door")
    s.win(((X(0.12),Y(0.86)),(X(0.12),Y(0.22))),0.500,1.15,0.15,2.90,"door")
    s.win(((X(0.12),Y(0.86)),(X(0.88),Y(0.86))),0.167,1.0,1.0,2.9,"rect")
    s.win(((X(0.12),Y(0.86)),(X(0.88),Y(0.86))),0.500,1.0,1.0,2.9,"rect")
    s.win(((X(0.12),Y(0.86)),(X(0.88),Y(0.86))),0.833,1.0,1.0,2.9,"rect")
    s.dormer(X(0.50),Y(0.34),'S',4.5,w=2.2,h=1.7)
    s.dormer(X(0.42),Y(0.74),'N',4.5,w=1.6,h=1.6)
    s.box(X(0.88),X(0.96),Y(0.42),Y(0.62),1.2,3.1,mat='wall')

def finish(s):
    s.band(X(0.12),X(0.88),Y(0.22),Y(0.86),3.15,3.4,mat='trim',off=0.07)
    s.chimney(X(0.55),Y(0.62),6.6,8.4,0.7)
    s.steps(((X(0.28),Y(0.04)),(X(0.72),Y(0.04))),0.5,w=1.8,top=0.7,n=4)

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    for f in (0.34,0.50,0.66): s.column(X(f),Y(0.06),0.25,3.3,r=0.17)  # porch square posts
    s.box(X(0.27),X(0.73),Y(0.03),Y(0.23),0,0.55,mat='accent')  # porch knee wall
    s.brackets(((X(0.12),Y(0.20)),(X(0.88),Y(0.20))),4.75,n=12); s.brackets(((X(0.12),Y(0.88)),(X(0.88),Y(0.88))),4.75,n=12)  # rafter tails
    for f in (0.20,0.80): s.box(X(f)-0.14,X(f)+0.14,Y(0.16),Y(0.24),3.9,4.7,mat='accent')  # knee braces
    s.box(X(0.87),X(0.98),Y(0.38),Y(0.66),1.0,3.3,mat='wall'); s.roof_shed_u(X(0.87),X(0.98),Y(0.38),Y(0.66),3.7,3.3)  # oriel enlarged
    s.win(((X(0.98),Y(0.38)),(X(0.98),Y(0.66))),0.5,1.5,1.3,3.0)
    for f in (0.44,0.50,0.56): s.win(((X(0.88),Y(0.22)),(X(0.12),Y(0.22))),f,0.62,1.0,2.9)  # tripartite front window
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.7m, total 7.6m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
