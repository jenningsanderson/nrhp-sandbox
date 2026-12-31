#!/usr/bin/env python3
"""United Lutheran Church (91001906), 324 Chestnut St., Grand Forks.
Evidence read/viewed 2026-12-30: United Lutheran Church Art Deco wood/brick flat asphalt roof, L-shaped sanctuary+education wing joined by tower, 1965 additions; text read.
Match: score 29.5 dist 10.5m area 1885m2 evidence ['dist 10.5m']. Held: held: L-shaped church plus 1965 additions in 1885m2 footprint, tower modelled
Anchor = footprint ring vertex-mean, never NRHP point. Frame u along longest
footprint edge (-90.0 deg), v across; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-n); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='91001906'; NAME='United Lutheran Church'; GERS='699389ef-19d9-48b4-9ff8-084a3440db14'
ANG=-90.0; EAVE=9.0; TOTAL=16.0
WALL=[0.80, 0.74, 0.62, 1]; ROOF=[0.32, 0.31, 0.3, 1]; ACCENT=[0.24, 0.34, 0.40, 1]; TEXTURE='brick'
ANCHOR=(-97.03071492, 47.91879397)
FOOTPRINTS=[{'gersId': '699389ef-19d9-48b4-9ff8-084a3440db14', 'version': 5, 'outline': [[-97.0307136, 47.9189126], [-97.0307136, 47.9190241], [-97.0310408, 47.9190241], [-97.0310408, 47.9185351], [-97.0307082, 47.9185351], [-97.0307082, 47.9187041], [-97.0303971, 47.9187041], [-97.0303971, 47.9189126], [-97.0307136, 47.9189126]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000b7e22c36f74158c0f07096ed9ef54740b7e22c36f74158c030deea94a2f54740de358d92fc4158c030deea94a2f54740de358d92fc4158c0325de38e92f5474005ae861ff74158c0325de38e92f5474005ae861ff74158c0be19901898f547402b99ad06f24158c0be19901898f547402b99ad06f24158c0f07096ed9ef54740b7e22c36f74158c0f07096ed9ef54740',-97.03071492,47.91879397)
T,_th=uv_transform(ANG)
UV=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.04),X(0.96),Y(0.04),Y(0.96),0,EAVE)
    s.box(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE,EAVE+0.5,mat='roof')
    s.walls(X(0.44),X(0.56),Y(0.02),Y(0.20),0,14); s.pyramid(X(0.5),Y(0.11),WD*0.07,DP*0.10,14,TOTAL,mat='roof')
def identity(s):
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.062,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.188,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.312,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.438,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.688,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.812,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.938,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.062,1.1,3.50,5.40,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.188,1.1,3.50,5.40,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.312,1.1,3.50,5.40,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.438,1.1,3.50,5.40,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.562,1.1,3.50,5.40,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.688,1.1,3.50,5.40,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.812,1.1,3.50,5.40,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.938,1.1,3.50,5.40,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.062,1.1,6.10,8.00,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.188,1.1,6.10,8.00,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.312,1.1,6.10,8.00,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.438,1.1,6.10,8.00,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.562,1.1,6.10,8.00,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.688,1.1,6.10,8.00,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.812,1.1,6.10,8.00,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.938,1.1,6.10,8.00,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.062,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.188,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.312,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.438,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.562,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.688,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.812,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.938,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.062,1.1,3.50,5.40,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.188,1.1,3.50,5.40,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.312,1.1,3.50,5.40,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.438,1.1,3.50,5.40,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.562,1.1,3.50,5.40,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.688,1.1,3.50,5.40,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.812,1.1,3.50,5.40,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.938,1.1,3.50,5.40,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.062,1.1,6.10,8.00,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.188,1.1,6.10,8.00,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.312,1.1,6.10,8.00,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.438,1.1,6.10,8.00,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.562,1.1,6.10,8.00,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.688,1.1,6.10,8.00,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.812,1.1,6.10,8.00,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.938,1.1,6.10,8.00,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.083,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.250,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.417,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.583,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.750,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.917,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.083,1.1,3.50,5.40,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.250,1.1,3.50,5.40,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.417,1.1,3.50,5.40,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.583,1.1,3.50,5.40,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.750,1.1,3.50,5.40,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.917,1.1,3.50,5.40,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.083,1.1,6.10,8.00,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.250,1.1,6.10,8.00,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.417,1.1,6.10,8.00,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.583,1.1,6.10,8.00,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.750,1.1,6.10,8.00,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.917,1.1,6.10,8.00,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.083,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.250,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.417,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.583,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.750,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.917,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.083,1.1,3.50,5.40,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.250,1.1,3.50,5.40,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.417,1.1,3.50,5.40,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.583,1.1,3.50,5.40,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.750,1.1,3.50,5.40,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.917,1.1,3.50,5.40,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.083,1.1,6.10,8.00,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.250,1.1,6.10,8.00,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.417,1.1,6.10,8.00,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.583,1.1,6.10,8.00,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.750,1.1,6.10,8.00,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.917,1.1,6.10,8.00,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,3.0,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.85,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    s.brackets(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),EAVE-0.1,n=16)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-n largest discrepancy): light stone palette and vertical Art Deco massing raised over the additions footprint: tall sanctuary with seven tall arched windows between fins, 21m tower with vertical slit window and pyramid cap, and a lower education wing with regular windows (L-shaped/additions footprint unchanged, still flagged; accent now glass).

    # Art Deco verticality over additions slab: tall sanctuary, tower with fins, education wing
    s.walls(X(0.56),X(0.96),Y(0.10),Y(0.90),EAVE,15.5)
    s.box(X(0.56),X(0.96),Y(0.10),Y(0.90),15.5,16.1,mat='roof')
    for i in range(7):
        t=(i+0.5)/7
        s.win(((X(0.56),Y(0.10)-0.20),(X(0.96),Y(0.10)-0.20)),t,1.15,2.0,13.8,'arch')
        s.box(X(0.56+0.40*i/7)-0.28,X(0.56+0.40*i/7)+0.28,Y(0.10)-0.42,Y(0.10),0,16.1,mat='trim')
    s.walls(X(0.44),X(0.56),Y(0.02),Y(0.34),0,21.0)
    s.pyramid(X(0.5),Y(0.18),WD*0.065,DP*0.17,21.0,24.5,mat='roof')
    s.win(((X(0.44),Y(0.02)-0.20),(X(0.56),Y(0.02)-0.20)),0.5,1.0,3.0,19.5,'arch')
    for f in (0.455,0.545): s.box(X(f)-0.22,X(f)+0.22,Y(0.02)-0.40,Y(0.02),0,21.0,mat='trim')
    s.walls(X(0.04),X(0.42),Y(0.30),Y(0.96),EAVE,11.5)
    s.box(X(0.04),X(0.42),Y(0.30),Y(0.96),11.5,12.0,mat='roof')
    for i in range(6):
        t=(i+0.5)/6
        for h in (2.0,5.6,9.0): s.win(((X(0.04),Y(0.30)-0.20),(X(0.42),Y(0.30)-0.20)),t,1.5,h,h+2.4,'rect')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.0m total 16.0m from Section 7/photo proportions; Overture height 7.0977091789245605.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
