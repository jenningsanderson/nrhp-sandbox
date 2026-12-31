#!/usr/bin/env python3
"""Palace Station District (76000382), 23 mi. S of Prescott in Prescott National Forest, Prescott.
Evidence: Palace Station: one-story horizontal-log cabin/stage station, gabled shake roof with wide eaves, front (north) door and small windows, log ends at corners, stone foundation. Photos front+northwest corner viewed. District record but single station building modelled.
MATCH: Named 'Palace Station' score 38.1, 118.6m2 at 20.9m, name convergence; identity_held distance. GERS e3f854b4-5842-4daa-a73d-fb0bf5f4ae2c v1 score 38.1 dist 20.9m area 118.6m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=13.3m at -39deg, v depth 9m, front facade at +v, modelled rect centre offset (0,0)m from anchor.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="76000382"; NAME='Palace Station District'; GERS="e3f854b4-5842-4daa-a73d-fb0bf5f4ae2c"
ANG=-39; EAVE=3.2; TOTAL=4.7; W=13.3; D=9; CU=0; CV=0
WALL=[0.4, 0.28, 0.18, 1]; ROOF=[0.34, 0.26, 0.18, 1]; ACCENT=[0.16, 0.14, 0.12, 1]; TEXTURE="log"
ANCHOR=(-112.40985668,34.37670587)
FOOTPRINTS=[{'gersId': 'e3f854b4-5842-4daa-a73d-fb0bf5f4ae2c', 'version': 1, 'outline': [[-112.4097696, 34.3766991], [-112.4098822, 34.3767749], [-112.4099438, 34.3767127], [-112.4098311, 34.3766368], [-112.4097696, 34.3766991]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000048b945aa391a5cc0617715ad373041409a0d8d823b1a5cc012baf0283a304140ab8ceb843c1a5cc0723e2b1f383041408fd838ac3a1a5cc02c3c79a23530414048b945aa391a5cc0617715ad37304140",-112.40985668,34.37670587)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing
    s.walls(u0,u1,v0,v1,0,EAVE); s.roof_gable(u0,u1,v0,v1,EAVE,TOTAL,axis='u',over=0.42)  # pitch/eaves reduced to photo
    # Stage 2 openings/features on modelled walls
    s.win(F,0.42,1.05,0.15,2.4,'door')
    for t in (0.18,0.68,0.88): s.win(F,t,0.95,1.2,2.3)
    for t in (0.3,0.7): s.win(Bk,t,0.95,1.2,2.3); s.win(Lf,t,0.9,1.2,2.3); s.win(Rt,t,0.9,1.2,2.3)
    # Stage 3 materials/refinement
    for z in (0.5,1.1,1.7,2.3,2.9): s.band(u0,u1,v0,v1,z,z+0.10,mat='accent',off=0.05)  # log courses
    s.band(u0,u1,v0,v1,0,0.55,mat='trim',off=0.14)  # stone foundation, proud of log walls
    for cx,cy in ((u0,v0),(u0,v1),(u1,v0),(u1,v1)):
     for i,z in enumerate((0.65,1.25,1.85,2.45,2.95)):
      e=0.34 if i%2 else 0.18; s.box(cx-e,cx+e,cy-e,cy+e,z,z+0.24,mat='accent')  # alternating log-end corners
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 5.4m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
