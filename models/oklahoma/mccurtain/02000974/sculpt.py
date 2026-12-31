#!/usr/bin/env python3
"""Rouleau Hotel (02000974), 20 E. Main St., Idabel.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok4-1. 1916-17 three-story red-brick Commercial Style hotel, 50x140 ft, recessed glass first-floor porch between four square brick columns, clerestory band, four paired 6/1 windows per upper front floor between brick piers, cast-stone string course, corbelled parapet, plain east/north/west elevations with single 6/1 windows, rear iron fire escape. Photos 1-2 viewed.
MATCH: score 90 point-in-footprint but footprint 2459m2/81x39m is merged oversize vs 650m2 hotel; model is nomination 15.2x42.7m block offset toward NRHP point within merged polygon, identity_held merged-footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 15.2m at 180deg, v depth 42.7m, front facade at +v, centre offset (-29,-12)m from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02000974"; NAME="Rouleau Hotel"; GERS="2b0f8a3e-fc06-4bcc-ab39-ed37a5c1f6f2"
ANG=180; EAVE=11.0; TOTAL=12.0; W=15.2; D=42.7; OU=-29; OV=-12
WALL=[0.42, 0.18, 0.13, 1]; ROOF=[0.3, 0.29, 0.3, 1]; ACCENT=[0.85, 0.8, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-94.82742561,33.89561138)
FOOTPRINTS=[{'gersId': '2b0f8a3e-fc06-4bcc-ab39-ed37a5c1f6f2', 'version': 2, 'outline': [[-94.826933, 33.8955722], [-94.8271287, 33.8958811], [-94.8273598, 33.8957803], [-94.8272936, 33.8956758], [-94.8274401, 33.8956119], [-94.8274849, 33.8956827], [-94.8275549, 33.8956522], [-94.8275116, 33.8955838], [-94.8278403, 33.8954404], [-94.8277092, 33.8952334], [-94.826933, 33.8955722]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000ecbe6378ecb457c0771a1f1ca2f24040500537adefb457c060cd5c3bacf240409bc18476f3b457c05673caeda8f240402b0cdb60f2b457c0c9682e81a5f24040893952c7f4b457c047342669a3f24040c4db3983f5b457c0e70b10bba5f2404040c9d3a8f6b457c094cb35bba4f24040e1c336f3f5b457c0e8e96d7da2f24040e5b3e155fbb457c032c280ca9df240404b260230f9b457c0b9a40f0297f24040ecbe6378ecb457c0771a1f1ca2f24040",-94.82742561,33.89561138)
T,_th=uv_transform(ANG)
U0=OU-W/2; U1=OU+W/2; V0=OV-D/2; V1=OV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,TOTAL-0.4,mat='roof'); s.band(U0,U1,V0,V1,TOTAL-0.5,TOTAL,mat='wall',off=0.12)
    # Stage 2: openings/features
    for t in (.18,.38,.62,.82):
     s.win(F,t,2.45,4.45,7.15); s.win(F,t,2.45,7.65,10.35)
    for t in (.12,.3,.5,.7,.88):
     s.win(Lf,t,1.1,1.2,3.4); s.win(Lf,t,1.1,4.8,7.0); s.win(Lf,t,1.1,7.9,10.1)
     s.win(Rt,t,1.1,4.8,7.0); s.win(Rt,t,1.1,7.9,10.1)
    s.win(F,.5,2.2,0.2,3.4,'door'); s.win(F,.22,3.4,0.7,3.2); s.win(F,.78,3.4,0.7,3.2)
    # Stage 3: materials/refinement
    s.band(U0,U1,V0,V1,4.15,4.45,mat='trim',off=0.1); s.band(U0,U1,V0,V1,10.45,10.85,mat='wall',off=0.14)
    for u in (U0+0.4,OU-3.8,OU+3.8,U1-0.4): s.box(u-0.5,u+0.5,V1-0.1,V1+0.55,0,4.1,mat='wall')
    s.box(U0,U1,V1,V1+0.18,3.55,4.0,mat='accent')
    s.box(OU-1.6,OU+1.6,V1,V1+0.15,10.9,11.5,mat='trim')
    # Stage 5 fix: deepen red brick (above), paired-window scale, porch piers;
    # clerestory band, corbelled parapet teeth, rear fire-escape platforms/rails.
    s.box(U0,U1,V1,V1+0.28,3.35,4.05,mat='accent')
    for i in range(13):
     u=U0+0.6+i*(W-1.2)/12; s.box(u-0.28,u+0.28,V1-0.05,V1+0.32,10.8,11.45,mat='wall')
    for h in (4.35,7.55):
     s.box(OU-3.2,OU+3.2,V0-1.05,V0-0.05,h,h+0.16,mat='roof')
     s.rail(((OU-3.2,V0-1.0),(OU+3.2,V0-1.0)),h+0.16,h+1.05,n=11)
    s.box(OU-2.4,OU+2.4,V1,V1+0.22,10.85,11.65,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 12.0m from nomination dimensions + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
