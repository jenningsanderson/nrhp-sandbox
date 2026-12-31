#!/usr/bin/env python3
"""Renfrow House (84003373), Graves St. and Broadway, Billings.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok4-1. 1900 Renfrow House two-story rock-faced ashlar approx 25x30 ft, convex mansard metal roof, two octagon-shaped bays (N-S and E-W), one-story NE porch on six columns/rusticated pedestals with mansard roof, one-story rear section, round-arch fanlight windows, three rock-faced chimneys, ornate dentil cornice, sandstone fence. Photos viewed.
MATCH: score90 point-in area153m2 14.9x11.1 fits house+porch/rear; margin over neighbour. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.5m at 180deg, v depth 11m, front facade at +v, centre offset (0,0)m from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003373"; NAME="Renfrow House"; GERS="4ddce8a8-a1ab-4dd9-90f3-88407df98989"
ANG=180; EAVE=6.9; TOTAL=8.6; W=13.5; D=11; OU=0; OV=0
WALL=[0.73, 0.63, 0.53, 1]; ROOF=[0.48, 0.46, 0.44, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="ashlar"
ANCHOR=(-97.44551155,36.52765652)
FOOTPRINTS=[{'gersId': '4ddce8a8-a1ab-4dd9-90f3-88407df98989', 'version': 4, 'outline': [[-97.4454719, 36.5277045], [-97.4456131, 36.5277062], [-97.445615, 36.5276062], [-97.4454488, 36.5276041], [-97.4454477, 36.5276589], [-97.4454728, 36.5276592], [-97.4454719, 36.5277045]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000005e72929c825c58c0dcb930d28b434240d4caceec845c58c0be7273e08b434240dae6c6f4845c58c05b15979988434240b702af3b825c58c0255ef9878843424005e51137825c58c0bf78ab538a4342407cd058a0825c58c07eb72f568a4342405e72929c825c58c0dcb930d28b434240",-97.44551155,36.52765652)
T,_th=uv_transform(ANG)
U0=OU-W/2; U1=OU+W/2; V0=OV-D/2; V1=OV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0+1,U1-1,V0,V1-2.2,0,EAVE); s.roof_hip(U0+1,U1-1,V0,V1-2.2,EAVE,TOTAL,2.8,over=0.35)
    s.cyl(U0+2.6,V1-3.2,2.6,0,EAVE,seg=8); s.cyl(U1-2.6,V0+2.6,2.6,0,EAVE,seg=8)
    # Stage 2: openings/features
    for t in (.25,.5,.75): s.win(F,t,1.05,1.05,3.25); s.win(F,t,1.05,4.25,6.45)
    s.win(F,.12,1.15,1.0,3.4,'arch'); s.win(F,.88,1.15,4.2,6.6,'arch')
    for t in (.3,.7):
     s.win(Lf,t,1.0,1.1,3.25); s.win(Lf,t,1.0,4.3,6.45); s.win(Rt,t,1.0,1.1,3.25); s.win(Rt,t,1.0,4.3,6.45)
    # Stage 3: materials/refinement
    s.box(OU-0.5,U1-0.4,V1-2.4,V1+0.35,3.35,3.95,mat='roof')
    for i in range(6): s.column(OU+0.1+i*(W/2-1.2)/5,V1+0.05,0.55,3.35,0.13)
    s.band(U0+1,U1-1,V0,V1-2.2,6.55,6.95,mat='trim',off=0.12)
    for u,v in ((U0+2.6,OV),(OU,OV-2),(U1-2.6,OV+1)): s.chimney(u,v,7.6,9.3,0.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.9m/total 8.6m from nomination dimensions + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
