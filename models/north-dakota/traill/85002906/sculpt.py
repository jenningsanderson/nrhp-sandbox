#!/usr/bin/env python3
"""First National Bank (85002906), 22 W. Main St., Mayville.
Evidence read/viewed 2026-12-30: 2-story red brick High Victorian Italianate bank, original 25x60ft + rear/west additions, canted SE corner with pressed-metal peak + wheat bundle, elaborate pressed-metal cornice/brick corbels, buff sandstone lintels/water table, sunrise pediment over corner door, altered storefronts/windows. Photo viewed (from south).
Match: confident: point-in-footprint, score 90; additions included in footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='85002906'; NAME='First National Bank'; GERS='d4b30842-6e61-4275-a725-8cd210b0ef54'
ANG=0; EAVE=7.8; TOTAL=10.6
WALL=[0.56, 0.3, 0.22, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.8, 0.7, 0.54, 1]; TEXTURE='brick'
ANCHOR=(-97.3267678, 47.5002972)
FOOTPRINTS=[
 {"gersId": 'd4b30842-6e61-4275-a725-8cd210b0ef54', "version": 1, "outline": [[-97.3266249, 47.500196], [-97.3267011, 47.5003392], [-97.3267449, 47.5003285], [-97.3267846, 47.5004031], [-97.3269335, 47.5003669], [-97.3268175, 47.5001492], [-97.3266249, 47.500196]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000cbe31f6ce75458c086cb2a6c06c047404d04bbabe85458c012746a1d0bc04740a0e87063e95458c0dd60a8c30ac047408875f409ea5458c094a872350dc04740e09d7c7aec5458c01ec0c7050cc04740ac90f293ea5458c06f8f94e304c04740cbe31f6ce75458c086cb2a6c06c04740',-97.3267678,47.5002972)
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
    s.walls(X(0.05),X(0.95),Y(0.10),Y(0.92),0,7.8)
    s.box(X(0.05),X(0.95),Y(0.10),Y(0.92),7.8,8.6,mat='roof')
    s.box(X(0.82),X(0.99),Y(0.02),Y(0.20),0,8.2,mat='wall')
    s.pyramid(X(0.905),Y(0.11),1.9,1.9,8.2,10.6,mat='accent')

def identity(s):
    s.win(((X(0.95),Y(0.10)),(X(0.05),Y(0.10))),0.100,1.2,0.7,3.6,"rect")
    s.win(((X(0.95),Y(0.10)),(X(0.05),Y(0.10))),0.300,1.2,0.7,3.6,"rect")
    s.win(((X(0.95),Y(0.10)),(X(0.05),Y(0.10))),0.500,1.2,0.7,3.6,"rect")
    s.win(((X(0.95),Y(0.10)),(X(0.05),Y(0.10))),0.700,1.2,0.7,3.6,"rect")
    s.win(((X(0.95),Y(0.10)),(X(0.05),Y(0.10))),0.880,1.2,0.15,3.10,"door")
    s.win(((X(0.95),Y(0.10)),(X(0.05),Y(0.10))),0.100,1.2,4.7,7.0,"rect")
    s.win(((X(0.95),Y(0.10)),(X(0.05),Y(0.10))),0.300,1.2,4.7,7.0,"rect")
    s.win(((X(0.95),Y(0.10)),(X(0.05),Y(0.10))),0.500,1.2,4.7,7.0,"rect")
    s.win(((X(0.95),Y(0.10)),(X(0.05),Y(0.10))),0.700,1.2,4.7,7.0,"rect")
    s.win(((X(0.95),Y(0.10)),(X(0.05),Y(0.10))),0.900,1.2,4.7,7.0,"rect")
    s.win(((X(0.95),Y(0.10)),(X(0.95),Y(0.92))),0.125,1.1,0.9,3.4,"rect")
    s.win(((X(0.95),Y(0.10)),(X(0.95),Y(0.92))),0.375,1.1,0.9,3.4,"rect")
    s.win(((X(0.95),Y(0.10)),(X(0.95),Y(0.92))),0.625,1.1,0.9,3.4,"rect")
    s.win(((X(0.95),Y(0.10)),(X(0.95),Y(0.92))),0.875,1.1,0.9,3.4,"rect")
    s.win(((X(0.95),Y(0.10)),(X(0.95),Y(0.92))),0.125,1.1,4.7,7.0,"rect")
    s.win(((X(0.95),Y(0.10)),(X(0.95),Y(0.92))),0.375,1.1,4.7,7.0,"rect")
    s.win(((X(0.95),Y(0.10)),(X(0.95),Y(0.92))),0.625,1.1,4.7,7.0,"rect")
    s.win(((X(0.95),Y(0.10)),(X(0.95),Y(0.92))),0.875,1.1,4.7,7.0,"rect")
    s.win(((X(0.05),Y(0.92)),(X(0.95),Y(0.92))),0.125,1.0,1.0,3.2,"rect")
    s.win(((X(0.05),Y(0.92)),(X(0.95),Y(0.92))),0.375,1.0,1.0,3.2,"rect")
    s.win(((X(0.05),Y(0.92)),(X(0.95),Y(0.92))),0.625,1.0,1.0,3.2,"rect")
    s.win(((X(0.05),Y(0.92)),(X(0.95),Y(0.92))),0.875,1.0,1.0,3.2,"rect")
    s.win(((X(0.05),Y(0.92)),(X(0.95),Y(0.92))),0.125,1.0,4.7,7.0,"rect")
    s.win(((X(0.05),Y(0.92)),(X(0.95),Y(0.92))),0.375,1.0,4.7,7.0,"rect")
    s.win(((X(0.05),Y(0.92)),(X(0.95),Y(0.92))),0.625,1.0,4.7,7.0,"rect")
    s.win(((X(0.05),Y(0.92)),(X(0.95),Y(0.92))),0.875,1.0,4.7,7.0,"rect")
    s.win(((X(0.05),Y(0.10)),(X(0.95),Y(0.10))),0.5,1.3,5.0,6.6,'disc')

def finish(s):
    s.band(X(0.05),X(0.95),Y(0.10),Y(0.92),7.45,8.05,mat='trim',off=0.14)
    s.band(X(0.05),X(0.95),Y(0.10),Y(0.92),0.55,0.85,mat='accent',off=0.07)

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    s.brackets(((X(0.05),Y(0.08)),(X(0.95),Y(0.08))),7.5,n=18); s.brackets(((X(0.97),Y(0.10)),(X(0.97),Y(0.92))),7.5,n=14)  # corbels under pressed-metal cornice
    s.box(X(0.80),X(1.01),Y(0.0),Y(0.22),8.2,9.0,mat='accent'); s.pyramid(X(0.905),Y(0.11),2.5,2.5,9.0,12.0,mat='accent')  # canted-corner peak enlarged
    s.cyl(X(0.905),Y(0.11),0.16,12.0,12.9,mat='trim',seg=6)  # wheat-bundle finial
    for f in (0.14,0.32,0.50,0.68,0.86): s.box(X(f)-0.55,X(f)+0.55,Y(0.06),Y(0.11),6.55,6.95,mat='accent')  # buff sandstone lintels
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.8m, total 10.6m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
