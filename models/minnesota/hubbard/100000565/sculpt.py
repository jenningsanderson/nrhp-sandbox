#!/usr/bin/env python3
"""Consolidated School District No. 22 (100000565), 25895 Cty. Rd. 9, Helga Township.
Evidence: 1918 two-story 70x50ft Prairie School, Kragstone stucco now painted white, hipped asphalt roof, concrete foundation, west main entrance with concrete steps, double doors, shingle vestibule and 'Nary School' sign, two tall stair windows above, banks of large 44x102in windows flanking entrance, east single-door entrance with later wood porch, north/south single tall windows per floor (south extra pair + 1944 fire-exit door), chimneys/vents removed above roof by 2016. NPS Text PDF (57pp) read; Photos PDF not digitized (1965-byte placeholder), photo descriptions in text used.
MATCH: score 90.0 point-in-footprint, margin 71.8 over 97.4m2 neighbour; 24.0x17.5m footprint vs documented 70x50ft (21.3x15.2m) - somewhat larger, orientation (long N-S, west front) converges. Identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 95.1deg, U (-12, 12), V (-8.75, 8.75) (m rel. anchor). No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100000565"; NAME="Consolidated School District No. 22"; GERS="41011045-376f-400a-af42-263c284fa60d"
ANG=95.1; EAVE=7.0; TOTAL=9.2; U0,U1=(-12, 12); V0,V1=(-8.75, 8.75); W=U1-U0; D=V1-V0
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.28, 0.27, 0.26, 1]; ACCENT=[0.16, 0.22, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-94.82258329999999, 47.36642235)
FOOTPRINTS=[{'gersId': '41011045-376f-400a-af42-263c284fa60d', 'version': 2, 'outline': [[-94.8224534, 47.366321], [-94.8224815, 47.3665375], [-94.8227132, 47.3665237], [-94.8226851, 47.3663072], [-94.8224534, 47.366321]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fade9513a3b457c0446b459be3ae474029047289a3b457c0f9a067b3eaae474033ff4355a7b457c0be5aa43feaae474004da67dfa6b457c009258227e3ae4740fade9513a3b457c0446b459be3ae4740",-94.82258329999999,47.36642235)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,inset=6.0,over=0.45)
    s.box(U0,U1,V0,V1,0,0.55,mat='trim')  # concrete foundation band
    # Stage 2: openings/features
    # west front (+v): center double door, stair windows, window banks
    s.win(F,0.5,1.8,0.55,3.1,'door')
    for t in (0.47,0.53): s.win(F,t,0.75,4.4,6.7)
    for t in (0.08,0.16,0.24,0.32,0.68,0.76,0.84,0.92):
        s.win(F,t,1.15,1.0,3.6); s.win(F,t,1.15,4.1,6.6)
    # east rear: single door + three assembly windows above, ADA door offset
    s.win(Bk,0.5,1.1,0.55,2.9,'door'); s.win(Bk,0.38,1.0,0.55,2.7,'door')
    for t in (0.42,0.5,0.58): s.win(Bk,t,1.15,4.1,6.6)
    for t in (0.14,0.86): s.win(Bk,t,1.15,1.0,3.6); s.win(Bk,t,1.15,4.1,6.6)
    # north (Rt, u=U1) / south (Lf) single tall window per floor; south extra pair
    s.win(Rt,0.5,1.3,1.1,3.3); s.win(Rt,0.5,1.3,4.2,6.4)
    s.win(Lf,0.55,1.3,1.1,3.3); s.win(Lf,0.55,1.3,4.2,6.4)
    s.win(Lf,0.28,1.3,1.1,3.3); s.win(Lf,0.38,1.3,1.1,3.3)
    s.win(Lf,0.78,1.0,3.9,6.1,'door')  # 1944 assembly fire-exit door
    # Stage 3: materials/refinement
    s.box(-1.5,1.5,V1,V1+1.1,3.25,3.45,mat='roof')  # entrance vestibule canopy
    s.box(-1.7,1.7,V1,V1+0.12,3.55,4.15,mat='accent')  # 'Nary School' sign band, lettering not modelled
    s.steps(F,0.5,w=3.0,top=0.55,n=3)
    for u in (-1.3,1.3): s.column(u,V1+0.95,0,3.25,0.09)
    s.box(-1.6,1.6,V0-1.6,V0,2.85,3.05,mat='roof')  # later east wood porch roof
    for u in (-1.4,1.4): s.column(u,V0-1.45,0,2.85,0.08)
    s.band(U0,U1,V0,V1,6.72,7.0,mat='trim',off=0.08)  # eave/gutter band; chimneys removed, none modelled
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0/total 9.2m from two-story form + Overture height 6.92m (eave approx).",photo_credit="NRHP nomination Text/Photos PDFs (see README evidence quality)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
