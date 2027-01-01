#!/usr/bin/env python3
"""Sherburn Community Building (100007072), 116 North Main St., Sherburn.
Evidence: 1940 WPA Sherburn Community Building: two-story flat-roofed poured-concrete Art Deco theatre/meeting hall, 140x50 ft, primary facade west to Main Street; four first-story doors around central ticket window, small awning/sign band, second-floor glass-block windows (central rectangular opening flanked by pairs), 'COMMUNITY BUILDING' stamped in concrete above, recessed pilaster-like end panels with poster boxes; blank concrete north/south sides, rear east elevation with small window, corner doors and central firebrick chimney. NPS Text/Photos PDFs not digitized (placeholder); evidence from Minnesota SHPO registration form (mn.gov) Section 7 read via web, labelled substitute.
MATCH: Score 90.0 point-in-footprint, area 571.3 m2, Overture name 'Sherburn Theatre'; footprint 38.8x16.8 m on axes vs documented 140x50 ft (42.7x15.2 m), attached neighbours north/south explain outline jogs.
Frame: u width 16.8 m at 102.8 deg, v depth 38.8 m, front facade at +v; bounds U0..U1/V0..V1 are projected footprint extents about the anchor.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100007072"; NAME="Sherburn Community Building"; GERS="4f031d43-ecf0-492a-b2d1-f0008f2aa5ab"
ANG=102.8; EAVE=8.4; TOTAL=9.1
U0=-8.4; U1=8.4; V0=-19.6; V1=19.2; CU=(U0+U1)/2; CV=(V0+V1)/2
WALL=[0.78, 0.74, 0.68, 1]; ROOF=[0.35, 0.34, 0.33, 1]; ACCENT=[0.45, 0.62, 0.62, 1]; TEXTURE="concrete"
ANCHOR=(-94.72722653, 43.65406038)
FOOTPRINTS=[
 {'gersId': '4f031d43-ecf0-492a-b2d1-f0008f2aa5ab', 'version': 1, 'outline': [[-94.7271982, 43.6541323], [-94.7274732, 43.6540974], [-94.7274411, 43.6539649], [-94.7272656, 43.6539871], [-94.7269745, 43.654024], [-94.7270066, 43.6541566], [-94.7271982, 43.6541323]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000072ad516a8aae57c0eee0719bbad34540dbadc0eb8eae57c006b3ae76b9d345400a911d658eae57c0af1d311fb5d345405fe003858bae57c0c1406bd9b5d34540a9a10dc086ae57c04966f50eb7d3454079beb04687ae57c035bb4967bbd3454072ad516a8aae57c0eee0719bbad34540",-94.72722653,43.65406038)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,TOTAL,mat='roof')  # flat roof/parapet
 
    # Stage 2: openings/features
    for t in (0.16,0.38,0.62,0.84):
        s.win(F,t,1.25,0.25,3.3,'door')
    s.win(F,0.5,1.1,1.1,2.7)  # central ticket window
    s.win(F,0.5,3.4,4.6,7.0)  # central glass-block opening
    for t in (0.2,0.32,0.68,0.8):
        s.win(F,t,1.1,4.6,7.0)
    s.win(Bk,0.5,0.9,4.8,6.4)
    for t in (0.1,0.9):
        s.win(Bk,t,1.1,0.25,2.7,'door')
 
    # Stage 3: materials/refinement
    s.box(U0+1.2,U1-1.2,V1,V1+0.14,7.25,8.15,mat='accent')  # stamped COMMUNITY BUILDING band (lettering not modelled)
    s.box(CU-4.2,CU+4.2,V1,V1+1.1,3.55,3.8,mat='accent')  # entrance awning/sign band
    for u in (U0+0.7,U1-0.7):
        s.box(u-0.55,u+0.55,V1,V1+0.18,0.3,8.3,mat='trim')  # recessed end pilaster panels
        s.box(u-0.45,u+0.45,V1+0.18,V1+0.3,1.0,2.9,mat='accent')  # poster boxes
    s.chimney(CU,V0+0.4,EAVE,10.6,1.0)  # rear firebrick chimney
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.4 m / parapet total 9.1 m from two-story theatre form; no Overture height.",photo_credit="NRHP nomination Photos PDF / Section 7 (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
