#!/usr/bin/env python3
"""Elmwood (85000339), P.O. Box 654, Grafton.
Evidence read/viewed 2026-12-30: Elmwood 1895 2.5-story wood-frame house, narrow clapboards, hipped asphalt roof pierced on all elevations by gabled dormers with decorative shingles, east/west projecting window bays under gables, facade gable scroll bargeboard, eyebrow dormer, small square 1st/2nd-floor porches at west end of south facade with turned posts/balustrade and pediment, art-glass/Palladian windows, enclosed north porch addition. Section 7 read; Photos PDF fetched.
Match: certain: point-in named Elmwood footprint score 115. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='85000339'; NAME='Elmwood'; GERS='08399caf-cc48-4c1a-b95b-b9a647cbdd11'
ANG=4.3; EAVE=7.0; TOTAL=10.8
WALL=[0.86, 0.8, 0.68, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.45, 0.35, 0.28, 1]; TEXTURE='clapboard'
ANCHOR=(-97.40548512000001,48.422110079999996)
FOOTPRINTS=[
 {"gersId": '08399caf-cc48-4c1a-b95b-b9a647cbdd11', "version": 1, "outline": [[-97.4055566, 48.4221984], [-97.4055581, 48.4220268], [-97.4054465, 48.4220264], [-97.4054006, 48.4221008], [-97.4054638, 48.422198], [-97.4055566, 48.4221984]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000006000000536baba3f45958c03636e0980a3648402f08f6a9f45958c08c0464f904364840c571e0d5f25958c0390609f604364840d7b15b15f25958c0c7ce256607364840902d701ef35958c0e33785950a364840536baba3f45958c03636e0980a364840',-97.40548512000001,48.422110079999996)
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
    s.walls(X(0.1),X(0.9),Y(0.14),Y(0.9),0,7.0)
    s.roof_hip(X(0.1),X(0.9),Y(0.14),Y(0.9),7.0,10.8,3.2)
    s.cyl(X(0.08),Y(0.52),1.5,0,6.4,mat="wall",seg=12)
    s.cyl(X(0.92),Y(0.52),1.5,0,6.4,mat="wall",seg=12)
    s.box(X(0.08),X(0.34),Y(0.0),Y(0.14),0,0.7,mat="accent")
    s.roof_hip(X(0.08),X(0.34),Y(0.0),Y(0.17),3.4,4.3,1.2)

def identity(s):
    s.win(((X(0.1),Y(0.14)),(X(0.9),Y(0.14))),0.125,1.05,1.2,3.2,"rect")
    s.win(((X(0.1),Y(0.14)),(X(0.9),Y(0.14))),0.375,1.05,1.2,3.2,"rect")
    s.win(((X(0.1),Y(0.14)),(X(0.9),Y(0.14))),0.875,1.05,1.2,3.2,"rect")
    s.win(((X(0.9),Y(0.14)),(X(0.9),Y(0.9))),0.167,1.05,1.2,3.2,"rect")
    s.win(((X(0.1),Y(0.9)),(X(0.1),Y(0.14))),0.167,1.05,1.2,3.2,"rect")
    s.win(((X(0.9),Y(0.14)),(X(0.9),Y(0.9))),0.500,1.05,1.2,3.2,"rect")
    s.win(((X(0.1),Y(0.9)),(X(0.1),Y(0.14))),0.500,1.05,1.2,3.2,"rect")
    s.win(((X(0.9),Y(0.14)),(X(0.9),Y(0.9))),0.833,1.05,1.2,3.2,"rect")
    s.win(((X(0.1),Y(0.9)),(X(0.1),Y(0.14))),0.833,1.05,1.2,3.2,"rect")
    s.win(((X(0.1),Y(0.14)),(X(0.9),Y(0.14))),0.125,1.05,4.2,6.2,"rect")
    s.win(((X(0.1),Y(0.14)),(X(0.9),Y(0.14))),0.375,1.05,4.2,6.2,"rect")
    s.win(((X(0.1),Y(0.14)),(X(0.9),Y(0.14))),0.625,1.05,4.2,6.2,"rect")
    s.win(((X(0.1),Y(0.14)),(X(0.9),Y(0.14))),0.875,1.05,4.2,6.2,"rect")
    s.win(((X(0.9),Y(0.14)),(X(0.9),Y(0.9))),0.167,1.05,4.2,6.2,"rect")
    s.win(((X(0.1),Y(0.9)),(X(0.1),Y(0.14))),0.167,1.05,4.2,6.2,"rect")
    s.win(((X(0.9),Y(0.14)),(X(0.9),Y(0.9))),0.500,1.05,4.2,6.2,"rect")
    s.win(((X(0.1),Y(0.9)),(X(0.1),Y(0.14))),0.500,1.05,4.2,6.2,"rect")
    s.win(((X(0.9),Y(0.14)),(X(0.9),Y(0.9))),0.833,1.05,4.2,6.2,"rect")
    s.win(((X(0.1),Y(0.9)),(X(0.1),Y(0.14))),0.833,1.05,4.2,6.2,"rect")
    s.win(((X(0.1),Y(0.14)),(X(0.9),Y(0.14))),0.62,1.4,0.15,3.0,"door")

def finish(s):
    s.dormer(X(0.5),Y(0.18000000000000002),"S",6.6,w=1.7,h=1.7,depth=1.7)
    s.dormer(X(0.5),Y(0.86),"N",6.6,w=1.7,h=1.7,depth=1.7)
    s.cone(X(0.08),Y(0.52),1.68,6.4,7.5,mat="roof",seg=12)
    s.cone(X(0.92),Y(0.52),1.68,6.4,7.5,mat="roof",seg=12)
    s.column(X(0.106),Y(0.02),0.7,3.4,0.14)
    s.column(X(0.158),Y(0.02),0.7,3.4,0.14)
    s.column(X(0.210),Y(0.02),0.7,3.4,0.14)
    s.column(X(0.262),Y(0.02),0.7,3.4,0.14)
    s.column(X(0.314),Y(0.02),0.7,3.4,0.14)
    s.chimney(X(0.65),Y(0.7),9.0,11.2,0.85)

def stage5(s):
# dormers on E/W elevations, eyebrow dormer, stacked porches, bay windows, bargeboard
    s.dormer(X(0.88),Y(0.52),"E",6.6,w=1.7,h=1.7,depth=1.7)
    s.dormer(X(0.12),Y(0.52),"W",6.6,w=1.7,h=1.7,depth=1.7)
    s.dormer(X(0.72),Y(0.18),"S",7.3,w=2.6,h=0.85,depth=1.2)
    s.box(X(0.08),X(0.34),Y(0.0),Y(0.14),3.55,3.8,mat="trim")
    for f in (0.106,0.21,0.314):
        s.column(X(f),Y(0.02),3.8,6.3,0.12)
    s.rail(((X(0.09),Y(0.01)),(X(0.33),Y(0.01))),3.8,4.75,n=11)
    s.roof_hip(X(0.08),X(0.34),Y(0.0),Y(0.17),6.3,7.1,1.2)
    for fx in (0.08,0.92):
        s.win(((X(fx),Y(0.36)),(X(fx),Y(0.68))),0.5,1.5,1.2,3.1,"rect")
        s.win(((X(fx),Y(0.36)),(X(fx),Y(0.68))),0.5,1.5,4.2,6.1,"rect")
    s.brackets(((X(0.30),Y(0.13)),(X(0.70),Y(0.13))),8.55,n=9)
    s.win(((X(0.1),Y(0.14)),(X(0.9),Y(0.14))),0.5,1.6,7.6,9.4,"arch")

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m, total 10.8m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
