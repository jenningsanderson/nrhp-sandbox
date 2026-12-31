#!/usr/bin/env python3
"""Sulphur Armory (94000487), 500 W. Wynnewood Ave., Sulphur.
Evidence: Section 7 + 3 photos viewed: WPA 1935-37 single-story native (grey limestone, grey brick inserts) stone armory, barrel-roofed drill hall axis parallel Wynnewood Ave (north portion) + slightly narrower flat-roofed administrative/garage section south, rolled asphalt roofs, concrete coping, Art Deco geometric/vertical detailing, fortress-like corner pilasters, narrow multi-light windows, garage doors south. Barrel approximated as low gable.
MATCH: score 90 point-in-footprint, margin 75.9; footprint 38.3x25.4m/972m2 vs nomination 145x122ft (44.2x37.2m) - footprint smaller than nomination, flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, u -23.0..15.3m, v -10.2..15.2m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="94000487"; NAME='Sulphur Armory'; GERS="1ad674f6-fdf3-48c2-8b55-eaa4af1f9686"
ANG=0; EAVE=5.6; TOTAL=8.4
U0=-22.96; U1=15.31; V0=-10.16; V1=15.23
WALL=[0.7, 0.62, 0.5, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE="stone"
ANCHOR=(-96.97274948,34.51037788)
FOOTPRINTS=[{'gersId': '1ad674f6-fdf3-48c2-8b55-eaa4af1f9686', 'version': 2, 'outline': [[-96.9725826, 34.510286], [-96.9725826, 34.5105157], [-96.9729998, 34.5105157], [-96.9729998, 34.510286], [-96.9725826, 34.510286]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000027ea16cb3e3e58c0a7cd380d5141414027ea16cb3e3e58c01acc159458414140ee00f4a0453e58c01acc159458414140ee00f4a0453e58c0a7cd380d5141414027ea16cb3e3e58c0a7cd380d51414140",-96.97274948,34.51037788)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,1.5,V1,0,6.2)
    for i in range(10):  # segmented barrel roof, drill hall (axis u)
        fa,fb=i/10,(i+1)/10; va,vb=1.5+(V1-1.5)*fa,1.5+(V1-1.5)*fb
        ha=6.2+(TOTAL-6.2)*(math.sin(math.pi*fa)**0.75); hb=6.2+(TOTAL-6.2)*(math.sin(math.pi*fb)**0.75)
        s.B.roof_quad('roof',(T(U0-0.25,va),ha),(T(U0-0.25,vb),hb),(T(U1+0.25,vb),hb),(T(U1+0.25,va),ha))
        for uu in (U0,U1): s.B.roof_quad('wall',(T(uu,va),ha),(T(uu,vb),hb),(T(uu,(1.5+V1)/2),6.2),(T(uu,(1.5+V1)/2),6.2))
    s.walls(U0,U1,V0,1.5,0,4.9); s.box(U0,U1,V0,1.5,4.75,5.0,mat='roof')
    for t in (0.1,0.24,0.38,0.52,0.66,0.8,0.93): s.win(((U0,V1),(U1,V1)),t,1.1,2.0,5.4)
    for t in (0.55,0.7,0.85): s.win(Bk,t,1.2,1.5,3.9)
    s.win(Bk,0.18,3.4,0.15,3.3,'door'); s.win(Bk,0.34,3.4,0.15,3.3,'door')  # garage doors SW
    s.win(Bk,0.95,1.6,0.15,3.2,'arch')
    for seg in (Lf,Rt):
        for t in (0.3,0.6,0.85): s.win(seg,t,1.0,1.8,4.4)
    for u,v in ((U0,V0),(U1,V0),(U0,V1),(U1,V1)): s.box(u-0.65,u+0.65,v-0.65,v+0.65,0,6.4,mat='wall')
    s.band(U0,U1,V0,1.5,4.55,4.9,mat='trim',off=0.1)
    s.box(U1-4.5,U1,V0-0.5,V0+0.1,0,5.6,mat='wall')  # SE entry bay
    #STAGE5 fix: Art Deco verticals, stepped parapet, coping
    for i in range(8):  # vertical pilaster strips, north drill-hall front
        u=U0+2.4+i*(U1-U0-4.8)/7; s.box(u-0.34,u+0.34,V1-0.05,V1+0.4,0,6.5,mat='wall'); s.box(u-0.48,u+0.48,V1-0.05,V1+0.52,6.5,6.9,mat='trim')
    for i in range(6):  # stepped Deco fins, south admin front
        u=U0+3+i*(U1-U0-6)/5; s.box(u-0.3,u+0.3,V0-0.42,V0+0.05,0,5.5,mat='wall'); s.box(u-0.44,u+0.44,V0-0.52,V0+0.05,5.5,5.9,mat='trim')
    s.band(U0,U1,1.5,V1,5.95,6.3,mat='trim',off=0.18)  # concrete coping line
    for u,v in ((U0,V0),(U1,V0),(U0,V1),(U1,V1)): s.box(u-0.85,u+0.85,v-0.85,v+0.85,6.4,6.8,mat='trim')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.4m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok2-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
