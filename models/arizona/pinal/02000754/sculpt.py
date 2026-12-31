#!/usr/bin/env python3
"""Kilcrease, V.W., Building (02000754), 139 W. First St., Casa Grande.
Evidence: Two-storey Commercial Style rusticated concrete block; first storey full lot depth, second only front half; flat roof, parapets, stepped side parapets; large single-light storefront windows, two adjacent central entry doors with transoms plus offset hardboard door, second-floor steel casements with recessed triangular pediments; no porch/canopy.
MATCH: point-in-footprint score 90; rotated rectangle fits full-frontage commercial block. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along longest footprint edge at -124.4deg, modelled rect fractions (0.01, 0.99, 0.01, 0.99) of footprint extents; openings on modelled walls only.
No procedural generator; explicit dimensions/features from nomination text/photos viewed in cache-az4-1."""
import math, sys
from pathlib import Path
REF="02000754"; NAME="Kilcrease, V.W., Building"; GERS="d2f1e262-8437-4805-aa09-5da2ff3bd020"
ANG=-124.37; EAVE=7.0; TOTAL=7.4
WALL=[0.63, 0.56, 0.48, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="ashlar"
ANCHOR=(-111.75515240,32.87668535)
FOOTPRINTS=[{'gersId': 'd2f1e262-8437-4805-aa09-5da2ff3bd020', 'version': 1, 'outline': [[-111.7549933, 32.8767603], [-111.7551281, 32.8768372], [-111.7553115, 32.8766104], [-111.7551767, 32.8765335], [-111.7549933, 32.8767603]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000be0c6bcf51f05bc0307777ae397040409972cf0454f05bc046f58c333c704040bcb20b0657f05bc0afaa03c534704040e14ca7d054f05bc0992cee3f32704040be0c6bcf51f05bc0307777ae39704040",-111.75515240,32.87668535)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=(-15.24, 15.24, -7.6, 7.6)
a=U0+(U1-U0)*0.01; b=U0+(U1-U0)*0.99; c=V0+(V1-V0)*0.01; d=V0+(V1-V0)*0.99
cx=(a+b)/2; cy=(c+d)/2; W=b-a; D=d-c
F=((a,d),(b,d)); Bk=((b,c),(a,c)); Lf=((a,c),(a,d)); Rt=((b,d),(b,c))
F2=F; B2=Bk; L2=Lf; R2=Rt
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: footprint (30x15 m) cannot reach documented 100x100 ft lot depth
    # without overshooting the Overture footprint, so massing stays footprint-rooted;
    # triangular pediments, legible stepped side parapets and transoms added.
    s.walls(a,b,c,d,0,3.6); s.walls(a,b,cy-0.5,d,0,EAVE)
    s.box(a,b,c,d,3.45,3.62,mat='roof'); s.box(a,b,cy-0.5,d,EAVE-0.15,EAVE,mat='roof')
    for t in (0.14,0.30,0.70,0.86):
        s.win(F,t,3.2,0.55,2.62); s.win(F,t,3.2,2.72,3.18)  # storefront + transom
    s.win(F,0.465,1.05,0.1,2.55,'door'); s.win(F,0.535,1.05,0.1,2.55,'door')
    s.win(F,0.465,1.05,2.65,3.18); s.win(F,0.535,1.05,2.65,3.18)  # door transoms
    s.win(F,0.06,0.95,0.1,2.6,'door')
    for t in (0.12,0.28,0.44,0.60,0.76,0.90): s.win(F,t,1.25,4.35,6.25)
    for t in (0.25,0.5,0.75): s.win(Bk,t,1.2,0.9,2.8); s.win(Lf,t,1.1,0.9,2.8); s.win(Rt,t,1.1,0.9,2.8)
    s.band(a,b,cy-0.5,d,6.65,7.05,mat='trim',off=0.09)
    for t in (0.12,0.28,0.44,0.60,0.76,0.90):
        u=a+(b-a)*t
        s.box(u-0.85,u+0.85,d-0.02,d+0.18,6.25,6.36,mat='trim')
        s.roof_gable(u-0.85,u+0.85,d-0.02,d+0.18,6.36,6.80,axis='v',over=0.0,mat='trim',gable='trim')
    # stepped side parapets: three descending steps each side of upper storey
    for (v0,v1,h) in ((d-2.6,d,7.40),(d-5.2,d-2.6,7.18),(cy-0.5,d-5.2,6.96)):
        s.box(a-0.20,a+0.04,v0,v1,6.55,h,mat='wall'); s.box(b-0.04,b+0.20,v0,v1,6.55,h,mat='wall')
    s.box(a,b,d-0.04,d+0.20,7.05,7.40,mat='wall')  # front parapet cap
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 7.4m from nomination storeys/ceilings + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
