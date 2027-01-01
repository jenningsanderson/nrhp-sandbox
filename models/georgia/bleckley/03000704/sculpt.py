#!/usr/bin/env python3
"""Cochran Municipal Building and School (03000704), Jct. of Dykes St. and Second St., Cochran.
Evidence: NPS nomination Section 7 + Photos PDF (cache-ga5). 1942 WPA elementary school (one of two contributing buildings; 1928 municipal/auditorium building is the second, not modelled here): one-story rectangular brick-veneer Colonial Revival, asphalt-shingle roof, symmetrical facade, 12/12 sash, gable returns, cupola, recessed arched double-door entry with multi-light transom; secondary SW entry with broken pediment/swag/circular gable window. Photos 1,16-19 viewed.
MATCH: Nearest candidate 15.2m score24.8 area1297.5 L-shaped; second building candidate 17.7m/724.9m2 and named 1986 library rejected for this footprint. Assumptive nearest<=25m, identity_held, one-of-several: only 1942 building modelled. GERS c154c409-9128-49f5-b0ca-1343201fcb59 v2 score 24.8 dist 15.2m area 1297.5m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 44.2deg, front at +v (inferred street side; openings on all elevations).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="03000704"; NAME='Cochran Municipal Building and School'; GERS="c154c409-9128-49f5-b0ca-1343201fcb59"
ANG=44.2; EAVE=4.3; TOTAL=8.2
U0,U1,V0,V1=-38,27,-10.5,5.5
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-83.35436375,32.38721212)
FOOTPRINTS=[{'gersId': 'c154c409-9128-49f5-b0ca-1343201fcb59', 'version': 2, 'outline': [[-83.354605, 32.386859], [-83.35403, 32.387334], [-83.354119, 32.387411], [-83.354216, 32.387331], [-83.354271, 32.387378], [-83.354473, 32.387212], [-83.35446, 32.3872], [-83.354736, 32.386972], [-83.354605, 32.386859]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000e17f2bd9b1d654c0e69480988431404062f3716da8d654c07f501729943140401af9bce2a9d654c02a8e03af9631404013ee9579abd654c00eddec0f94314040f5ba4560acd654c04e98309a95314040299485afafd654c0334fae29903140405feffe78afd654c06f8104c58f314040b0ad9ffeb3d654c0de3b6a4c88314040e17f2bd9b1d654c0e694809884314040",-83.35436375,32.38721212)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # Stage 5 fix: centre is u=-5.5 (midpoint of -38..27); align entry/cupola there,
    # project a central entry bay, enlarge cupola, regular larger 12/12 sash.
    s.walls(U0,U1,V0,V1,0,EAVE); s.walls(-9.0,-2.0,V1,V1+1.6,0,4.7)
    s.roof_gable(U0,U1,V0,V1,EAVE,6.3,axis='u',over=0.4)
    s.roof_gable(-9.0,-2.0,V1-0.4,V1+1.6,4.7,6.1,axis='v',over=0.35)
    for u in (-34,-30,-26,-22,-18,-14,3,7,11,15,19,23):
        s.win(F,(u-U0)/(U1-U0),1.35,1.0,3.6)
    for u in (-34,-29,-24,-19,-14,-9,-2,3,8,13,18,23):
        s.win(Bk,(U1-u)/(U1-U0),1.35,1.0,3.6)
    s.win(((-9.0,V1+1.6),(-2.0,V1+1.6)),0.5,2.3,0.15,3.7,'arch')
    s.win(((-9.0,V1+1.6),(-2.0,V1+1.6)),0.5,0.9,4.85,5.65,'disc')
    s.win(Lf,0.5,1.8,0.15,3.3,'arch'); s.win(Lf,0.5,0.8,3.7,4.4,'disc')
    s.box(U0-0.25,U0+0.05,V0-0.2,V1+0.2,3.85,4.3,mat='trim')
    s.box(U1-0.05,U1+0.25,V0-0.2,V1+0.2,3.85,4.3,mat='trim')
    for t in (0.28,0.72): s.win(Lf,t,1.25,1.0,3.6); s.win(Rt,t,1.25,1.0,3.6)
    for u in (-8.2,-2.8): s.column(u,V1+1.9,0,4.45,0.17)
    s.box(-9.2,-1.8,V1+1.55,V1+2.15,4.45,4.72,mat='trim')
    s.band(U0,U1,V0,V1,4.0,4.3,mat='trim',off=0.08)
    s.box(-7.9,-3.1,-4.9,-0.1,5.85,7.35,mat='trim')
    for seg in (((-7.4,-0.6),(-3.6,-0.6)),((-3.6,-4.4),(-7.4,-4.4))):
        s.win(seg,0.5,1.5,6.15,7.0,'arch')
    s.pyramid(-5.5,-2.5,2.7,2.7,7.35,8.2)
    s.steps(((-9.0,V1+1.6),(-2.0,V1+1.6)),0.5,w=3.4,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 7.4m from nomination form, photo proportion and footprint scale; Overture height 4.644872665405273 noted not blindly used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
