#!/usr/bin/env python3
"""Spiegelberg House (73001151), 237 E. Palace St., Santa Fe.
Evidence read/viewed: 1880 two-story adobe house, ten rooms first floor/four second, Territorial exterior doors/windows, carpenter woodwork; photos show pitched shingle roofs with cross gables, front dormer, full-width front porch on piers with parapet detail, front bay window, chimneys - not flat-roof adobe form. Photos 1,3 viewed (front of house).
MATCH: Chosen top GERS, score 90.0 point-in-footprint, named 'Peyton Wright Gallery' (current use), 452m2. No reassignment.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 19.8m at 180deg, v depth 27.9m, centre offset (-1.5,0.2) from anchor; front/entry side per door spec.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='73001151'; NAME='Spiegelberg House'; GERS='314e32fb-f466-4f20-b482-28c6d1e6b98f'
ANG=180; EAVE=4.6; TOTAL=7.6; W=19.8; D=27.9; CU=-1.5; CV=0.2
WALL=[0.84, 0.76, 0.64, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.92, 0.9, 0.84, 1]; TEXTURE='stucco'
ANCHOR=(-105.9340522,35.686938579999996)
FOOTPRINTS=[
 {'gersId': '314e32fb-f466-4f20-b482-28c6d1e6b98f', 'version': 2, 'outline': [[-105.9339522, 35.6870639], [-105.9340566, 35.6870841], [-105.9341036, 35.6869239], [-105.9341502, 35.6869329], [-105.9341634, 35.6868881], [-105.9341168, 35.6868791], [-105.9341335, 35.686822], [-105.9339684, 35.6867901], [-105.9339084, 35.686995], [-105.9339689, 35.6870067], [-105.9339522, 35.6870639]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b000000bec172dfc57b5ac09061bab5f1d741403b675595c77b5ac0018d2d5ff2d74140db44775ac87b5ac09eab521fedd7414052a3eb1dc97b5ac0f205d26aedd74140b1074955c97b5ac07bc102f3ebd741403aa9d491c87b5ac0286783a7ebd741404626e0d7c87b5ac02f1686c8e9d74140d65f6523c67b5ac0b95bedbce8d741406cddbc27c57b5ac0fdc1c073efd74140ca3e7e25c67b5ac00251e6d5efd74140bec172dfc57b5ac09061bab5f1d74140',-105.9340522,35.686938579999996)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2; OU,OV=CU,CV
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing - Two cross-gabled two-story volumes
    s.walls(U0+W*0.0,U0+W*0.62,V0+D*0.02,V0+D*1.0,0,4.6); s.roof_gable(U0+W*0.0,U0+W*0.62,V0+D*0.02,V0+D*1.0,4.6,TOTAL,axis='v',over=0.35)
    s.walls(U0+W*0.55,U0+W*1.0,V0+D*0.02,V0+D*1.0,0,4.4); s.roof_hip(U0+W*0.55,U0+W*1.0,V0+D*0.02,V0+D*1.0,4.4,6.6,3.2,over=0.3)  # stage5: clean hip, no chaotic intersecting cross-gable slabs
    # Stage 2: openings/features - Territorial windows both floors
    for t in (0.1, 0.3, 0.7, 0.9): s.win(F,t,1.05,1.1,2.9,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.05,1.1,2.9,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Lf,t,1.05,1.1,2.9,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Rt,t,1.05,1.1,2.9,'rect')
    s.win(F,0.42,1.3,0.15,3.25,'door')  # principal entry
    # Stage 3: materials/refinement - Front porch, dormer, bay window, chimneys
    s.box(U0+W*0.145,U0+W*0.695,V1,V1+2.0,2.92,3.2,mat='roof')  # portal/portale roof
    for i in range(4): s.column(U0+W*0.145+i*W*0.1833,V1+1.75,0,2.92,0.12)  # portal posts
    s.box(U0+W*0.145,U0+W*0.695,V1,V1+2.0,0,0.16,mat='accent')  # portal floor/banco slab
    s.chimney(U0+W*0.25,V0+D*0.5,7.1,8.2,0.72,mat='wall')
    s.chimney(U0+W*0.8,V0+D*0.5,6.699999999999999,7.8,0.72,mat='wall')
    s.dormer(OU-W*0.18,V1-2.6,'N',4.9,w=1.7,h=1.5,depth=1.6)  # front dormer (photo)
    s.box(U0+W*0.68,U0+W*0.96,V1,V1+0.9,0.6,3.4,mat='wall')  # front bay window mass (photo)
    s.win(((U0+W*0.68,V1+0.9),(U0+W*0.96,V1+0.9)),0.5,1.6,1.0,2.9)

    # Stage 5: clean roof, full-width porch on piers, bay/dormer, upper windows.
    for t in (0.1,0.3,0.5,0.7,0.9): s.win(F,t,1.05,3.35,4.45,'rect',mat='trim')  # second-floor front windows, regular
    for t in (0.1,0.3,0.5,0.7,0.9): s.win(Bk,t,1.05,3.35,4.45,'rect',mat='trim')
    s.box(U0+W*0.02,U0+W*0.98,V1,V1+2.3,2.95,3.28,mat='roof')  # full-width porch roof
    for i in range(6): s.box(U0+W*(0.05+i*0.18)-0.24,U0+W*(0.05+i*0.18)+0.24,V1+1.85,V1+2.25,0,2.95,mat='wall')  # porch piers
    s.box(U0+W*0.02,U0+W*0.98,V1+2.02,V1+2.3,0.75,1.05,mat='accent')  # porch parapet rail band
    s.box(U0+W*0.02,U0+W*0.98,V1,V1+2.3,0,0.22,mat='trim')  # porch floor
    s.box(U0+W*0.66,U0+W*0.98,V1+0.85,V1+1.05,3.35,3.62,mat='roof')  # bay window cap
    for t in (0.25,0.5,0.75): s.win(((U0+W*0.68,V1+0.9),(U0+W*0.96,V1+0.9)),t,0.95,0.95,2.95,'rect',mat='trim')  # bay glazing, regular
    s.dormer(OU+W*0.22,V1-2.8,'N',5.0,w=1.9,h=1.6,depth=1.7)  # second front dormer, paired
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two-story plus pitched roof from nomination/photos; Overture height 4.27m is eave-scale.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage 5: explicit baseColorFactor on every material
if __name__=="__main__":
    main()
