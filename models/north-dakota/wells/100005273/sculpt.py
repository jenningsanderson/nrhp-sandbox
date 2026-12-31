#!/usr/bin/env python3
"""Harvey Power Plant (100005273), SE corner of US 52 Bus. and Judy Blvd., Harvey.
Evidence read/viewed 2026-12-30: 1930 former power plant, first/only substantial Harvey generation facility, served to 1954, 1 contributing building+1 structure. NPS not digitized; SHPO/search substitute evidence, form inferred from industrial footprint/photo descriptions, gaps flagged.
Match: certain identity point-in-footprint score 90; evidence not digitized, held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
judge gate), stage-5 fix of judge largest discrepancy; re-judge pending, no self-judging."""
import math, sys
from pathlib import Path
REF='100005273'; NAME='Harvey Power Plant'; GERS='a4eaf0d4-534a-4f2c-9b82-7182d6c33453'
ANG=40; EAVE=7.2; TOTAL=10.5
WALL=[0.6, 0.36, 0.28, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.8, 0.72, 0.6, 1]; TEXTURE='brick'
ANCHOR=(-99.92064175,47.76556695)
FOOTPRINTS=[
 {"gersId": 'a4eaf0d4-534a-4f2c-9b82-7182d6c33453', "version": 1, "outline": [[-99.9204093, 47.7655602], [-99.9206167, 47.7657225], [-99.9208742, 47.7655737], [-99.9206668, 47.7654114], [-99.9204093, 47.7655602]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000cb9b68fce7fa58c0430f6be0fde14740b1a94e62ebfa58c0dba7e33103e24740bb2e579aeffa58c0bf16aa51fee14740d5207134ecfa58c0277e3100f9e14740cb9b68fce7fa58c0430f6be0fde14740',-99.92064175,47.76556695)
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
    s.walls(X(0.06),X(0.94),Y(0.08),Y(0.92),0,EAVE)
    s.box(X(0.06),X(0.94),Y(0.08),Y(0.92),EAVE,EAVE+0.45,mat='roof')
    s.walls(X(0.30),X(0.72),Y(0.34),Y(0.68),EAVE,8.8)
    s.box(X(0.30),X(0.72),Y(0.34),Y(0.68),8.8,9.1,mat='roof')

def identity(s):
    s.win(((X(0.06),Y(0.08)),(X(0.94),Y(0.08))),0.083,1.6,1.6,5.6,"arch",mat='roof')
    s.win(((X(0.06),Y(0.08)),(X(0.94),Y(0.08))),0.250,1.6,1.6,5.6,"arch",mat='roof')
    s.win(((X(0.06),Y(0.08)),(X(0.94),Y(0.08))),0.417,1.6,1.6,5.6,"arch",mat='roof')
    s.win(((X(0.06),Y(0.08)),(X(0.94),Y(0.08))),0.583,1.6,1.6,5.6,"arch",mat='roof')
    s.win(((X(0.06),Y(0.08)),(X(0.94),Y(0.08))),0.750,1.6,1.6,5.6,"arch",mat='roof')
    s.win(((X(0.06),Y(0.08)),(X(0.94),Y(0.08))),0.917,1.6,1.6,5.6,"arch",mat='roof')
    s.win(((X(0.94),Y(0.92)),(X(0.06),Y(0.92))),0.083,1.6,1.6,5.6,"arch",mat='roof')
    s.win(((X(0.94),Y(0.92)),(X(0.06),Y(0.92))),0.250,1.6,1.6,5.6,"arch",mat='roof')
    s.win(((X(0.94),Y(0.92)),(X(0.06),Y(0.92))),0.417,1.6,1.6,5.6,"arch",mat='roof')
    s.win(((X(0.94),Y(0.92)),(X(0.06),Y(0.92))),0.583,1.6,1.6,5.6,"arch",mat='roof')
    s.win(((X(0.94),Y(0.92)),(X(0.06),Y(0.92))),0.750,1.6,1.6,5.6,"arch",mat='roof')
    s.win(((X(0.94),Y(0.92)),(X(0.06),Y(0.92))),0.917,1.6,1.6,5.6,"arch",mat='roof')
    s.win(((X(0.94),Y(0.08)),(X(0.94),Y(0.92))),0.100,1.6,1.6,5.6,"arch",mat='roof')
    s.win(((X(0.94),Y(0.08)),(X(0.94),Y(0.92))),0.300,1.6,1.6,5.6,"arch",mat='roof')
    s.win(((X(0.94),Y(0.08)),(X(0.94),Y(0.92))),0.500,1.6,1.6,5.6,"arch",mat='roof')
    s.win(((X(0.94),Y(0.08)),(X(0.94),Y(0.92))),0.700,1.6,1.6,5.6,"arch",mat='roof')
    s.win(((X(0.94),Y(0.08)),(X(0.94),Y(0.92))),0.900,1.6,1.6,5.6,"arch",mat='roof')
    s.win(((X(0.06),Y(0.08)),(X(0.94),Y(0.08))),0.5,2.2,0.15,3.8,"door")

def finish(s):
    s.band(X(0.06),X(0.94),Y(0.08),Y(0.92),6.6,7.25,mat='trim',off=0.09)
    s.cyl(X(0.88),Y(0.84),1.05,0,TOTAL,mat='accent',seg=12)
    s.cone(X(0.88),Y(0.84),1.2,TOTAL,TOTAL+0.4,mat='trim',seg=12)

def stage5_fix(s):
    # Stage-5 fix: legible monitor/clerestory + arched industrial openings; form still inferred (NPS not digitized), structure still omitted
    s.roof_gable(X(0.30),X(0.72),Y(0.34),Y(0.68),8.8,9.7,axis='u')
    for seg in (((X(0.30),Y(0.34)),(X(0.72),Y(0.34))),((X(0.72),Y(0.68)),(X(0.30),Y(0.68)))):
        for t in (0.17,0.5,0.83):
            s.win(seg,t,1.7,7.55,8.55,"rect",mat='roof')
    for seg,ts in ((((X(0.06),Y(0.08)),(X(0.94),Y(0.08))),(0.083,0.25,0.417,0.583,0.75,0.917)),
                   (((X(0.94),Y(0.92)),(X(0.06),Y(0.92))),(0.083,0.25,0.417,0.583,0.75,0.917)),
                   (((X(0.94),Y(0.08)),(X(0.94),Y(0.92))),(0.1,0.3,0.5,0.7,0.9))):
        for t in ts: s.win(seg,t,1.9,1.5,5.8,"arch",mat='roof')
    for f in (0.16,0.33,0.50,0.67,0.84):
        s.box(X(f)-0.3,X(f)+0.3,Y(0.055),Y(0.10),0,7.2,mat='accent')
    s.win(((X(0.06),Y(0.08)),(X(0.94),Y(0.08))),0.5,2.7,0.1,4.2,"arch",mat='roof')
    s.band(X(0.06),X(0.94),Y(0.08),Y(0.92),0,0.8,mat='trim',off=0.07)

def build():
    s=make(); massing(s); identity(s); finish(s); stage5_fix(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m, total 10.5m from Section 7/photo proportions; Overture height null.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
