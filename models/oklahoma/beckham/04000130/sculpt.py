#!/usr/bin/env python3
"""Sayre Champlin Service Station (04000130), 126 West Main, Sayre.
Evidence read/viewed: 1934 Art Moderne oblong box service station, single-story flat roof, concrete walls, large plate glass + metal multi-light windows deeply recessed, streamlined horizontal ornament: stepped pilasters at each corner painted burgundy/off-white, long horizontal ovals high above windows between pilasters, clipped NW corner entrance glazed wood door between pilasters with square band above, north elevation restroom door east + multi-light office window west, west elevation plate glass office, boarded original door, tall multi-light window, pair of service bays with original wood paneled overhead doors (lights in two of five rows), south elevation centred multi-light window, rounded SW corner pilaster. Photos 1-3 viewed.
MATCH: score 31.0, dist 9.0m, area 629.1m2; nearest <=25m with Main St frontage but 14.5x43.4m footprint is far longer than the documented/photo station (~25m) and evidently merged with adjacent building to east/south; west duplicate candidate rejected as across Fifth St. Assumptive match, identity_held, model at north end.
Frame: u at 89.83deg from east, u -21.7..21.7m, v -7.25..7.25m about footprint ring vertex-mean anchor; never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="04000130"; NAME="Sayre Champlin Service Station"; GERS="f96f6234-0d43-4ec5-a2f4-eb21c022bb40"
ANG=89.83; EAVE=4.6; TOTAL=5.05; U0=-21.7; U1=21.7; V0=-7.25; V1=7.25; W=U1-U0; D=V1-V0
WALL=[0.92, 0.89, 0.84, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.38, 0.1, 0.14, 1]; TEXTURE="stucco"
ANCHOR=(-99.64097302,35.29094883)
FOOTPRINTS=[
 {'gersId': 'f96f6234-0d43-4ec5-a2f4-eb21c022bb40', 'version': 1, 'outline': [[-99.6410535, 35.2907527], [-99.6408939, 35.2907524], [-99.6408926, 35.2911449], [-99.6410521, 35.2911453], [-99.6410535, 35.2907527]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000205f420507e958c0a2dc6c6237a541402d2dd96704e958c0e49de85f37a54140e64f656204e958c0d7f26f3c44a541400e2263ff06e958c02af1ca3f44a54140205f420507e958c0a2dc6c6237a54140",-99.64097302,35.29094883)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(2.0,U1,V0,V1,0,EAVE)
    s.box(2.0,U1,V0,V1,EAVE-0.18,EAVE,mat='roof')
    # Stage 2: openings/features
    s.win(F,0.82,4.6,0.75,3.15)
    s.win(F,0.66,1.1,0.1,2.9,'door'); s.win(F,0.57,1.25,0.9,3.15)
    s.win(F,0.38,3.4,0.05,3.25,'door'); s.win(F,0.16,3.4,0.05,3.25,'door')
    s.win(Rt,0.78,2.6,1.0,3.0); s.win(Rt,0.14,1.05,0.1,2.75,'door')
    s.win(Lf,0.5,2.6,1.0,3.0)
    # Stage 3: materials/refinement
    for uu in (2.35,U1-0.35):
        s.box(uu-0.42,uu+0.42,V1-0.25,V1+0.28,0,4.85,mat='accent')
        s.box(uu-0.42,uu+0.42,V0-0.28,V0+0.25,0,4.85,mat='accent')
    for t0,t1 in ((5.5,11.5),(14.5,20.0)):
        s.box(t0,t1,V1+0.02,V1+0.10,3.62,4.12,mat='accent')
    s.box(U1-8.6,U1-2.2,V1+0.02,V1+0.10,3.62,4.12,mat='accent')
    s.box(11.9,13.5,V1+0.02,V1+0.10,3.55,4.25,mat='accent')
    s.band(2.0,U1,V0,V1,0,0.42,mat='accent',off=0.07)
    s.box(U1-0.9,U1+0.15,V1-1.7,V1+0.15,0,4.6,mat='wall')
    s.win(((U1+0.16,V1-1.7),(U1+0.16,V1+0.15)),0.5,1.15,0.1,2.95,'door')
# Stage 5 fix: plain box, no readable service bays/ovals/clipped-corner entrance (merged identity_held unchanged)
    s.win(F,0.38,4.2,0.05,3.5,'door'); s.win(F,0.16,4.2,0.05,3.5,'door')
    for t in (0.16,0.38,0.82): s.win(F,t,1.15,3.55,4.35,'disc')
    s.box(2.0,U1,V1,V1+0.9,3.45,3.72,mat='roof')
    for uu in (4.5,9.0,13.5,18.0): s.box(uu-0.3,uu+0.3,V1,V1+0.35,0,4.6,mat='accent')
    s.box(U1-1.25,U1+0.35,V1-2.1,V1+0.35,0,4.85,mat='accent')
    s.win(((U1+0.36,V1-2.1),(U1+0.36,V1+0.35)),0.5,1.45,0.1,3.2,'door')
    s.band(2.0,U1,V0,V1,4.15,4.6,mat='accent',off=0.14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 5.05m from nomination dimensions/storeys + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-0)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
