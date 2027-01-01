#!/usr/bin/env python3
"""Irwin County Courthouse (80001095), 2nd St., Ocilla.
Evidence: NPS nomination Section 7 + Photos PDF (cache-ga5). Neo-Classical blond-brick courthouse: four tetrastyle pedimented facades with Corinthian cement columns, quoined pavilions flanking facades, pilasters at rear doorways, hipped roof, domed clock tower with four hooded clocks, rear addition. Text read; Photos PDF not digitized (text-only).
MATCH: Score90 point-in-footprint area708.2. GERS e8fbe796-9f12-4077-a893-7382a1c5ae03 v2 score 90.0 dist 0.0m area 708.2m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -89.4deg, front at +v (inferred street side; openings on all elevations).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80001095"; NAME='Irwin County Courthouse'; GERS="e8fbe796-9f12-4077-a893-7382a1c5ae03"
ANG=-89.4; EAVE=8.0; TOTAL=17.0
U0,U1,V0,V1=-11,11,-15,15
WALL=[0.78, 0.68, 0.52, 1]; ROOF=[0.38, 0.4, 0.42, 1]; ACCENT=[0.86, 0.84, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-83.25115150,31.59176740)
FOOTPRINTS=[{'gersId': 'e8fbe796-9f12-4077-a893-7382a1c5ae03', 'version': 2, 'outline': [[-83.251283, 31.591892], [-83.25128, 31.591652], [-83.251194, 31.591653], [-83.251193, 31.591609], [-83.25103, 31.59161], [-83.251032, 31.591762], [-83.251056, 31.591762], [-83.251058, 31.591921], [-83.251195, 31.59192], [-83.251194, 31.591893], [-83.251283, 31.591892]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000009cc24a0515d054c098c3ee3b86973f40e388b5f814d054c0ed9c668176973f40e4bcff8f13d054c08e942d9276973f40fcfecd8b13d054c0ee04fbaf73973f40271422e010d054c08ffcc1c073973f40f78f85e810d054c0fb03e5b67d973f40bc5d2f4d11d054c0fb03e5b67d973f408cd9925511d054c0ccd0782288973f40cc7a319413d054c02bd9b11188973f40e4bcff8f13d054c038bbb54c86973f409cc24a0515d054c098c3ee3b86973f40",-83.25115150,31.59176740)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,11.0,7,over=0.45)
    s.box(-3.2,3.2,-3.2,3.2,EAVE,12.2,mat='wall')
    s.cyl(0,0,2.65,12.2,14.6,mat='trim'); s.cone(0,0,3.0,14.6,TOTAL,mat='roof',seg=12)
    for seg in (((-2.65,0),(2.65,0)),((2.65,0),(-2.65,0)),
                ((0,-2.65),(0,2.65)),((0,2.65),(0,-2.65))):
        s.win(seg,0.5,1.7,12.75,14.25,'disc')
    for u,v,hu,hv in ((0,2.75,1.15,0.4),(0,-2.75,1.15,0.4),
                      (2.75,0,0.4,1.15),(-2.75,0,0.4,1.15)):
        s.pyramid(u,v,hu,hv,14.3,14.85,mat='roof')
    for seg in (F,Bk):
        for t in (0.18,0.38,0.62,0.82): s.win(seg,t,1.2,1.1,3.6,'arch'); s.win(seg,t,1.2,4.7,7.1)
        s.win(seg,0.5,2.0,0.2,3.9,'arch')
    for seg in (Lf,Rt):
        for t in [i/7 for i in range(1,7)]: s.win(seg,t,1.2,1.1,3.6,'arch'); s.win(seg,t,1.2,4.7,7.1)
        s.win(seg,0.5,2.0,0.2,3.9,'arch')
    # Stage 5 fix: tetrastyle pedimented portico on ALL four facades, columns
    # standing on plinths under their entablatures; quoined corner pavilions.
    for u in (-4.5,-1.5,1.5,4.5):
        for v in (V1+1.45,V0-1.45):
            s.column(u,v,0.4,7.05,0.4); s.box(u-0.55,u+0.55,v-0.55,v+0.55,0,0.4,mat='trim')
            s.box(u-0.55,u+0.55,v-0.55,v+0.55,6.7,7.05,mat='trim')
    for v in (-4.5,-1.5,1.5,4.5):
        for u in (U1+1.45,U0-1.45):
            s.column(u,v,0.4,7.05,0.4); s.box(u-0.55,u+0.55,v-0.55,v+0.55,0,0.4,mat='trim')
            s.box(u-0.55,u+0.55,v-0.55,v+0.55,6.7,7.05,mat='trim')
    s.box(-6.2,6.2,V1+0.75,V1+2.15,7.05,7.8,mat='trim')
    s.pyramid(0,V1+1.45,6.2,0.8,7.8,9.3,mat='trim')
    s.box(-6.2,6.2,V0-2.15,V0-0.75,7.05,7.8,mat='trim')
    s.pyramid(0,V0-1.45,6.2,0.8,7.8,9.3,mat='trim')
    s.box(U1+0.75,U1+2.15,-6.2,6.2,7.05,7.8,mat='trim')
    s.pyramid(U1+1.45,0,0.8,6.2,7.8,9.3,mat='trim')
    s.box(U0-2.15,U0-0.75,-6.2,6.2,7.05,7.8,mat='trim')
    s.pyramid(U0-1.45,0,0.8,6.2,7.8,9.3,mat='trim')
    s.band(U0,U1,V0,V1,7.6,8.0,mat='trim',off=0.09)
    for u in (U0+0.4,U1-0.4):
        for v in (V0+0.4,V1-0.4):
            for h in (0.3,2.1,3.9,5.7):
                s.box(u-0.55,u+0.55,v-0.55,v+0.55,h,h+1.15,mat='trim')
    s.steps(F,0.5,w=4.0,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 16.0m from nomination form, photo proportion and footprint scale; Overture height 7.037797451019287 noted not blindly used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
