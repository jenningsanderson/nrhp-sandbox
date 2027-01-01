#!/usr/bin/env python3
"""Garvin Rock Church (80003275), Love and Williams Sts., Garvin.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok4-1. 1910 Garvin Rock Church, reddish native limestone, approx 44x64 ft overall, full basement, three square crenelated towers (largest 25 ft at principal corner entry), long concrete steps, banks of four long arched sashes south/west (stained glass lost, plain fill), 33x53 ft sanctuary. Photos 1909/current viewed.
MATCH: nearest 40m2 tower-sized footprint rejected; chosen 2nd candidate 28.8m score11.2 area283m2 28.2x13.3 fits 44x64ft/261m2 by size convergence, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 19.5m at 0deg, v depth 13.4m, front facade at +v, centre offset (0,0)m from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80003275"; NAME="Garvin Rock Church"; GERS="97198539-88c4-47b2-a02f-c66a262c13a1"
ANG=0; EAVE=6.2; TOTAL=8.2; W=19.5; D=13.4; OU=0; OV=0
WALL=[0.56, 0.40, 0.31, 1]; ROOF=[0.42, 0.38, 0.35, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="stone"
ANCHOR=(-94.94024595,33.95466593)
FOOTPRINTS=[{'gersId': '97198539-88c4-47b2-a02f-c66a262c13a1', 'version': 2, 'outline': [[-94.940424, 33.9547325], [-94.9404228, 33.9546524], [-94.9402672, 33.954654], [-94.9402666, 33.954614], [-94.9401754, 33.9546149], [-94.9401761, 33.9546616], [-94.9401172, 33.9546623], [-94.9401183, 33.9547357], [-94.940424, 33.9547325]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000e71725e82fbc57c0d3f6afac34fa40406a9a1ce32fbc57c02286c20c32fa404018607a562dbc57c06f7f2e1a32fa40405a21f6532dbc57c0e126a3ca30fa40403de070d52bbc57c01de32fd230fa4040c67e60d82bbc57c09f5fef5932fa40400e1a55e12abc57c0b19cce5f32fa4040c037f2e52abc57c06ee987c734fa4040e71725e82fbc57c0d3f6afac34fa4040",-94.94024595,33.95466593)
T,_th=uv_transform(ANG)
U0=OU-W/2; U1=OU+W/2; V0=OV-D/2; V1=OV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0+2.4,U1-2.4,V0,V1,0,EAVE); s.roof_gable(U0+2.4,U1-2.4,V0,V1,EAVE,TOTAL,axis='u',over=0.35)
    for u,v,h in ((U0+1.7,V1-1.7,7.6),(U1-1.7,V1-1.7,6.6),(U1-1.7,V0+1.7,6.6)):
     s.box(u-1.7,u+1.7,v-1.7,v+1.7,0,h,mat='wall')
    # Stage 2: openings/features
    s.win(F,.5,2.1,0.35,3.9,'arch')
    for t in (.22,.36,.64,.78): s.win(F,t,1.4,1.15,5.45,'arch')
    for t in (.24,.42,.58,.76): s.win(Bk,t,1.3,1.15,5.35,'arch'); s.win(Lf,t,1.25,1.25,5.2,'arch'); s.win(Rt,t,1.25,1.25,5.2,'arch')
    # Stage 3: materials/refinement
    for u,v,h in ((U0+1.7,V1-1.7,7.6),(U1-1.7,V1-1.7,6.6),(U1-1.7,V0+1.7,6.6)):
     for du in (-1.45,0,1.45):
      s.box(u+du-0.32,u+du+0.32,v+1.45,v+1.78,h,h+0.55,mat='wall'); s.box(u+du-0.32,u+du+0.32,v-1.78,v-1.45,h,h+0.55,mat='wall')
    s.steps(F,.5,w=5.2,top=0.95,n=7)
    # Stage 5 fix: banks of four long arched sashes on front/back/sides
    # (above), long concrete steps, deeper reddish limestone; tower caps.
    for u,v,h in ((U0+1.7,V1-1.7,7.6),(U1-1.7,V1-1.7,6.6),(U1-1.7,V0+1.7,6.6)):
     s.box(u-1.95,u+1.95,v-1.95,v+1.95,h-0.28,h,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 8.2m from nomination dimensions + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
