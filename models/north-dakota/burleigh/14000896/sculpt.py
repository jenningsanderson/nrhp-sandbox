#!/usr/bin/env python3
"""Depression Era Work Relief Construction Features at Double Ditch Indian Village Site State Historic Site (14000896), ND 1804, Bismarck.
Evidence read/viewed 2026-12-30: WPA stone shelter: 21ft long, 18ft8 wide rectangular portion + half-circle low wall west, 7ft sidewalls sloping outward to base, full east wall with embedded sign frame, centred south opening 5ft, north opening, log-supported gable roof wood shingles, flagstone floor. Photos not digitized (text only). OSM footprint 6x7m at 232m matches shelter dims, reassigned.
Match: reassigned dimension-matching footprint 232m; text-only; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='14000896'; NAME='Depression Era Work Relief Construction Features at Double Ditch Indian Village Site State Historic Site'; GERS='317ce6ea-277b-4ff8-8244-a1e37ae0676c'
ANG=0; EAVE=2.7; TOTAL=4.4
WALL=[0.58, 0.54, 0.5, 1]; ROOF=[0.46, 0.38, 0.3, 1]; ACCENT=[0.38, 0.28, 0.2, 1]; TEXTURE='stone'
ANCHOR=(-100.9009217, 46.9364712)
FOOTPRINTS=[
 {"gersId": '317ce6ea-277b-4ff8-8244-a1e37ae0676c', "version": 1, "outline": [[-100.9008879, 46.936498], [-100.9009562, 46.9364976], [-100.9009555, 46.9364443], [-100.9008872, 46.9364447], [-100.9008879, 46.936498]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000002df7b825a83959c07c629d2adf77474038883144a93959c029644227df774740afe94141a93959c047832568dd774740a458c922a83959c09b81806bdd7747402df7b825a83959c07c629d2adf774740',-100.9009217,46.9364712)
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
    s.walls(X(0.34),X(0.92),Y(0.14),Y(0.86),0,2.7)
    s.roof_gable(X(0.34),X(0.92),Y(0.14),Y(0.86),2.7,4.4,axis='v')
    s.cyl(X(0.30),Y(0.50),2.3,0,1.1,mat='wall',seg=12)

def identity(s):
    s.win(((X(0.92),Y(0.14)),(X(0.34),Y(0.14))),0.500,1.5,0.1,2.5,"door")
    s.win(((X(0.34),Y(0.86)),(X(0.92),Y(0.86))),0.500,1.7,0.1,2.2,"door")
    s.win(((X(0.92),Y(0.14)),(X(0.92),Y(0.86))),0.500,1.8,1.0,2.1,"rect")

def finish(s):
    pass

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    s.box(X(0.32),X(0.94),Y(0.12),Y(0.88),0,0.65,mat='accent')  # battered/sloping stone wall base
    s.box(X(0.32),X(0.94),Y(0.12),Y(0.88),0.65,1.05,mat='wall')
    s.box(X(0.88),X(0.97),Y(0.36),Y(0.64),1.1,2.3,mat='accent')  # embedded sign frame, east wall
    s.win(((X(0.92),Y(0.14)),(X(0.92),Y(0.86))),0.5,1.5,1.25,2.15)
    for f in (0.42,0.58,0.74): s.cyl(X(f),Y(0.16),0.15,2.2,2.85,mat='accent',seg=8); s.cyl(X(f),Y(0.84),0.15,2.2,2.85,mat='accent',seg=8)  # log roof supports
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 2.7m, total 4.4m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
