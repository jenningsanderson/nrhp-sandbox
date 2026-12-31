#!/usr/bin/env python3
"""Forest River State Bank (100004715), 110 Front St., Forest River.
Evidence read/viewed 2026-12-30: Prairie School tall 1-story rectangular brick bank 1919, 25x50ft, flat/low-slope roof with parapet, board-formed concrete basement, vertical scratch red brick, pilasters with white terra-cotta foliate capitals, corner cantons with escutcheons, symmetrical west facade paired windows flanking entrance, glass-block transom, BANK lettering (sign board only), terra-cotta entablature/cornice/string courses. Photos placeholder; figures in Text PDF. Section 7 read.
Match: point-in score 90 but outline 241m2 is about double the 25x50ft bank; principal bank volume modeled in west portion, held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='100004715'; NAME='Forest River State Bank'; GERS='b50823c4-3922-4c77-8a1f-41398d22b484'
ANG=-91.0; EAVE=5.6; TOTAL=6.3
WALL=[0.55, 0.26, 0.18, 1]; ROOF=[0.38, 0.35, 0.33, 1]; ACCENT=[0.9, 0.87, 0.78, 1]; TEXTURE='brick'
ANCHOR=(-97.46873802500001,48.213777975)
FOOTPRINTS=[
 {"gersId": 'b50823c4-3922-4c77-8a1f-41398d22b484', "version": 4, "outline": [[-97.4688428, 48.2137083], [-97.468635, 48.2137072], [-97.4686332, 48.2138476], [-97.4688411, 48.2138488], [-97.4688428, 48.2137083]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000c43d3b85015e58c01fb127cb5a1b4840b4b0a71dfe5d58c0ba75edc15a1b484078f41a16fe5d58c0ff29b05b5f1b484053e1197e015e58c0f924c1655f1b4840c43d3b85015e58c01fb127cb5a1b4840',-97.46873802500001,48.213777975)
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
    s.walls(X(0.04),X(0.55),Y(0.08),Y(0.92),0,5.6)
    s.box(X(0.04),X(0.55),Y(0.08),Y(0.92),5.6,6.3,mat="roof")

def identity(s):
    s.win(((X(0.04),Y(0.08)),(X(0.55),Y(0.08))),0.125,1.1,1.0,3.6,"rect")
    s.win(((X(0.04),Y(0.08)),(X(0.55),Y(0.08))),0.875,1.1,1.0,3.6,"rect")
    s.win(((X(0.55),Y(0.08)),(X(0.55),Y(0.92))),0.125,1.1,1.0,3.6,"rect")
    s.win(((X(0.04),Y(0.92)),(X(0.04),Y(0.08))),0.125,1.1,1.0,3.6,"rect")
    s.win(((X(0.55),Y(0.08)),(X(0.55),Y(0.92))),0.375,1.1,1.0,3.6,"rect")
    s.win(((X(0.04),Y(0.92)),(X(0.04),Y(0.08))),0.375,1.1,1.0,3.6,"rect")
    s.win(((X(0.55),Y(0.08)),(X(0.55),Y(0.92))),0.625,1.1,1.0,3.6,"rect")
    s.win(((X(0.04),Y(0.92)),(X(0.04),Y(0.08))),0.625,1.1,1.0,3.6,"rect")
    s.win(((X(0.55),Y(0.08)),(X(0.55),Y(0.92))),0.875,1.1,1.0,3.6,"rect")
    s.win(((X(0.04),Y(0.92)),(X(0.04),Y(0.08))),0.875,1.1,1.0,3.6,"rect")
    s.win(((X(0.04),Y(0.08)),(X(0.55),Y(0.08))),0.5,1.3,0.15,3.2,"door")

def finish(s):
    s.band(X(0.04),X(0.55),Y(0.08),Y(0.92),5.05,5.6,mat="trim",off=0.09)
    s.band(X(0.04),X(0.55),Y(0.08),Y(0.92),0,0.9,mat="accent",off=0.07)
    s.box(X(0.33999999999999997),X(0.66),Y(0.08)-0.14,Y(0.08)+0.02,4.25,4.949999999999999,mat="trim")
    s.steps(((X(0.04),Y(0.08)),(X(0.55),Y(0.08))),0.5,w=2.8,top=0.75,n=3)

def stage5(s):
# terra-cotta pilasters+capitals, entablature, glass-block transom/bands, escutcheons
    for f in (0.06,0.20,0.80,0.94):
        s.box(X(f)-0.24,X(f)+0.24,Y(0.08)-0.22,Y(0.08)+0.02,0.5,4.7,mat="wall")
        s.box(X(f)-0.38,X(f)+0.38,Y(0.08)-0.30,Y(0.08)+0.04,4.7,5.15,mat="trim")
    s.box(X(0.04),X(0.55),Y(0.08)-0.28,Y(0.08)+0.06,5.15,5.62,mat="trim")
    s.box(X(0.38),X(0.62),Y(0.08)-0.16,Y(0.08)-0.02,3.35,4.25,mat="accent")
    for t in (0.20,0.80):
        s.win(((X(0.04),Y(0.08)),(X(0.55),Y(0.08))),t,1.5,3.75,4.45,"rect",mat="accent")
    for f in (0.06,0.94):
        s.win(((X(0.04),Y(0.08)),(X(0.55),Y(0.08))),f,0.62,4.55,5.15,"disc")
    s.band(X(0.04),X(0.55),Y(0.08),Y(0.92),3.55,3.78,mat="trim",off=0.05)

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6m, total 6.3m from Section 7/photo proportions; Overture height 4.360393524169922.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
