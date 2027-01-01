#!/usr/bin/env python3
"""Cook County Courthouse (95000714), 212 N. Hutchinson Ave., Adel.
Evidence: NPS nomination Section 7 + Photos PDF (cache-ga5). 1939 Stripped Classical courthouse: two-story white brick/finished limestone, flat gravel roof, originally symmetrical massive central block + identical side wings, 1973 south extension + east rear wing, central limestone curved triangular parapet, COOK COUNTY COURT HOUSE carved cornice (band only), fluted pilasters, decorative panels between floors, tall geometric aluminum windows, granite steps, globe lights. Photos 1-2 viewed.
MATCH: REJECT nearest 1.3m/535.6m2 unnamed west block; chosen exact-name 'Cook County Courthouse' candidate 103.3m score25 area825.8 on Hutchinson Ave alignment (NRHP point offset). Identity by name/address convergence, identity_held. GERS 3153652f-3b47-4199-8d64-81a5fcd47ae0 v2 score 25.0 dist 103.3m area 825.8m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -72.2deg, front at +v (inferred street side; openings on all elevations).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="95000714"; NAME='Cook County Courthouse'; GERS="3153652f-3b47-4199-8d64-81a5fcd47ae0"
ANG=-72.2; EAVE=8.2; TOTAL=9.9
U0,U1,V0,V1=-21,21,-11,11
WALL=[0.86, 0.84, 0.8, 1]; ROOF=[0.45, 0.45, 0.44, 1]; ACCENT=[0.25, 0.28, 0.32, 1]; TEXTURE="brick"
ANCHOR=(-83.42375447,31.13921542)
FOOTPRINTS=[{'gersId': '3153652f-3b47-4199-8d64-81a5fcd47ae0', 'version': 2, 'outline': [[-83.4237706, 31.1392416], [-83.4238417, 31.1394328], [-83.4239812, 31.1393948], [-83.4238323, 31.1389943], [-83.4236835, 31.1390348], [-83.4237268, 31.1391513], [-83.4235826, 31.1391905], [-83.4236171, 31.1392833], [-83.4237706, 31.1392416]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000006700b90e1fdb54c0223e6656a5233f40960bf03820db54c05efd33deb1233f409b070b8222db54c0833bab60af233f4043df821120db54c096d4642195233f40b51666a11ddb54c08301dfc897233f40141c03571edb54c026b26a6b9f233f40e68931fa1bdb54c0f56915fda1233f40b0a1e58a1cdb54c003610212a8233f406700b90e1fdb54c0223e6656a5233f40",-83.42375447,31.13921542)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # Stage 5 fix: massive central limestone block (taller, projecting) with
    # identical lower side wings, differentiated rear/south extensions, and
    # the curved triangular parapet on the central front plane.
    s.walls(-8,8,-9,11.5,0,EAVE+0.8)
    s.walls(-19,-8,-8,9,0,EAVE-0.7); s.walls(8,19,-8,9,0,EAVE-0.7)
    s.walls(8,16,-13,-8,0,6.8)
    s.box(-8.25,8.25,-9.25,11.75,EAVE+0.8,EAVE+1.05,mat='roof')
    s.box(-19.25,-7.75,-8.25,9.25,EAVE-0.7,EAVE-0.45,mat='roof')
    s.box(7.75,19.25,-8.25,9.25,EAVE-0.7,EAVE-0.45,mat='roof')
    CF=((-8,11.5),(8,11.5))
    for t in (0.16,0.84):
        s.win(CF,t,1.7,1.15,3.7); s.win(CF,t,1.7,4.8,7.9)
    s.win(CF,0.5,2.4,0.2,3.9,'door'); s.win(CF,0.5,1.7,4.8,7.9)
    for seg in (((-19,9),(-8,9)),((8,9),(19,9))):
        for t in (0.2,0.5,0.8):
            s.win(seg,t,1.55,1.15,3.6); s.win(seg,t,1.55,4.7,7.1)
    for t in [i/9 for i in range(1,9)]:
        s.win(Bk,t,1.5,1.15,3.6); s.win(Bk,t,1.5,4.7,7.1)
    for seg in (((-19,-8),(-19,9)),((19,9),(19,-8))):
        for t in (0.25,0.5,0.75):
            s.win(seg,t,1.5,1.15,3.6); s.win(seg,t,1.5,4.7,7.1)
    s.box(-7.6,7.6,11.15,11.95,EAVE+0.8,9.35,mat='trim')
    s.pyramid(0,11.55,7.6,0.45,9.35,9.9,mat='trim')
    s.box(-6,6,11.72,11.92,8.35,8.85,mat='accent')
    for u in (-6.4,-3.2,3.2,6.4): s.box(u-0.3,u+0.3,11.5,11.85,0.4,EAVE+0.8,mat='trim')
    s.band(-19,19,-8,9,4.05,4.45,mat='trim',off=0.08)
    for u in (-2.8,2.8): s.column(u,12.6,0,3.2,0.12); s.cyl(u,12.6,0.34,3.2,3.9,mat='trim')
    s.steps(CF,0.5,w=4.8,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 9.4m from nomination form, photo proportion and footprint scale; Overture height 5.796669006347656 noted not blindly used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
