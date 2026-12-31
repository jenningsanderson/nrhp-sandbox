#!/usr/bin/env python3
"""Pawnee Indian Agency (73001567), E edge of Pawnee, Pawnee.
Evidence read/viewed: Late-1870s Pawnee Indian Agency, gray sandstone, rectangular agency building facing south with narrow porch full width, new roofing/minor additions, leased as pharmacy; two-story stone superintendent house separated by couple hundred feet of lawn at north edge of school grounds (unmodelled). Photo 1 agency viewed: one-story stone, hipped/gabled roof, full-width south porch on posts, paired windows, door at east end; photo 2 superintendent residence.
MATCH: matches candidates: named modern Pawnee Agency complex 240.8m S rejected (1549m2), nearest 11.3x10.8m h4.77 rejected as superintendent residence; rematch in latest Overture file: 15.4x8.7m rotated rectangle 62m E of point, h3.49, pair separation ~75m matches nomination; assumptive identity_held.
Frame: u at -76.43deg from east, u -7.68..7.68m, v -4.33..4.33m about footprint ring vertex-mean anchor; never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="73001567"; NAME="Pawnee Indian Agency"; GERS="4f52cf27-8dc2-4b89-b5ae-db0efed00e49"
ANG=-76.43; EAVE=3.25; TOTAL=5.5; U0=-7.68; U1=7.68; V0=-4.33; V1=4.33; W=U1-U0; D=V1-V0
WALL=[0.54,0.48,0.4,1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.3, 0.28, 0.24, 1]; TEXTURE="stone"
ANCHOR=(-96.78934747,36.33777435)
FOOTPRINTS=[
 {'gersId': '4f52cf27-8dc2-4b89-b5ae-db0efed00e49', 'version': 4, 'outline': [[-96.7892805, 36.337716], [-96.7893206, 36.3378508], [-96.7894144, 36.3378327], [-96.7893744, 36.3376979], [-96.7892805, 36.337716]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b7b75b92833258c000ab23473a2b4240c8c38c3a843258c0b676ecb13e2b424074bff9c3853258c07b02171a3e2b42402d13341c853258c0c5364eaf392b4240b7b75b92833258c000ab23473a2b4240",-96.78934747,36.33777435)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,3.1,over=0.4)
    # Stage 2: openings/features
    for t in (0.16,0.34,0.58,0.74): s.win(Bk,t,1.05,0.95,2.55)
    s.win(Bk,0.90,1.1,0.12,2.6,'door')
    for t in (0.25,0.55,0.82): s.win(F,t,1.0,0.95,2.55)
    s.win(Rt,0.5,0.95,1.0,2.5); s.win(Lf,0.5,0.95,1.0,2.5)
    # Stage 3: materials/refinement
    s.box(U0,U1,V0-1.85,V0+0.1,2.72,2.95,mat='roof')
    for i in range(7):
        uu=U0+0.6+i*(U1-U0-1.2)/6; s.column(uu,V0-1.62,0,2.72,0.075,mat='trim')
    s.box(U0,U1,V0-1.85,V0+0.1,0,0.28,mat='trim')
    s.chimney(U0+3.2,0,4.35,5.45,0.65,mat='wall')
# Stage 5 fix: full-width south porch on posts barely reads under oversized roof (identity_held unchanged)
    s.box(U0-0.25,U1+0.25,V0-2.15,V0+0.1,2.62,2.98,mat='roof')
    s.box(U0-0.25,U1+0.25,V0-2.2,V0-1.95,2.25,2.62,mat='trim')
    for i in range(7):
        uu=U0+0.6+i*(U1-U0-1.2)/6; s.column(uu,V0-1.85,0,2.62,0.16,mat='trim')
    s.box(U0-0.25,U1+0.25,V0-2.15,V0+0.1,0,0.38,mat='trim')
    s.band(U0,U1,V0,V1,3.0,3.3,mat='trim',off=0.16)
    for t in (0.16,0.34,0.58,0.74): s.win(Bk,t,1.3,0.85,2.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.25m/total 5.5m from nomination dimensions/storeys + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-0)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
