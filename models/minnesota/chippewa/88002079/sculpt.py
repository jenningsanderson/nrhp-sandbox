#!/usr/bin/env python3
"""Chicago, Milwaukee and St. Paul Depot (88002079), S. First St. at Park Ave., Montevideo.
Evidence: 1901 Chicago, Milwaukee and St. Paul passenger depot, Montevideo: one-story wood-frame standard-plan depot, hipped roof originally with decorative metal cresting, clapboard siding, bay window on south (trackside) facade, rectangular 1/1 and 2/2 sash, red brick platform on south side, enclosed entrance addition on south facade, basically intact exterior. Section 7 read; Photos PDF viewed (looking northwest, hip roof, bay, platform).
MATCH: Score 43.3, dist 9.8 m, area 311.3 m2, Overture name 'Milwaukee Road Heritage Center' (depot's current use), margin 22.8; elongated 27.2x11.7 m footprint on NW-SE axes fits depot plan. Casey's/Topper's neighbours rejected by name/distance.
Frame: u width 27.2 m at 149 deg, v depth 11.7 m, front facade at +v; bounds U0..U1/V0..V1 are projected footprint extents about the anchor.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88002079"; NAME="Chicago, Milwaukee and St. Paul Depot"; GERS="226ed86d-c4ea-46a2-8fc3-559c45c6d946"
ANG=149; EAVE=3.9; TOTAL=6.1
U0=-13.5; U1=13.7; V0=-5.9; V1=5.8; CU=(U0+U1)/2; CV=(V0+V1)/2
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.52, 0.32, 0.26, 1]; TEXTURE="wood"
ANCHOR=(-95.72270105, 44.94152865)
FOOTPRINTS=[
 {'gersId': '226ed86d-c4ea-46a2-8fc3-559c45c6d946', 'version': 2, 'outline': [[-95.7228139, 44.9416362], [-95.7228813, 44.9415457], [-95.7225931, 44.9414213], [-95.7225159, 44.9415114], [-95.7228139, 44.9416362]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000008663b9542ee57c067ddf58887784640f598edaf43ee57c03f98ca91847846402d3421f73eee57c000a13f7e80784640c35554b33dee57c0d5e70f728378464008663b9542ee57c067ddf58887784640",-95.72270105,44.94152865)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,4.2,over=0.55)
 
    # Stage 2: openings/features
    for t in (0.14,0.3,0.7,0.86):
        s.win(F,t,0.95,1.25,3.15)
        s.win(Bk,t,0.95,1.25,3.15)
    s.win(F,0.58,1.2,0.3,2.9,'door')
    s.win(Bk,0.5,1.2,0.3,2.9,'door')
    for seg in (Lf,Rt):
        s.win(seg,0.5,0.95,1.3,3.1)
 
    # Stage 3: materials/refinement
    s.box(CU-2.0,CU+2.0,V1,V1+1.15,0.35,3.55,mat='wall')  # trackside bay window projection
    s.win(((CU-2.0,V1+1.15),(CU+2.0,V1+1.15)),0.5,2.4,1.25,3.15)
    s.roof_shed_v(CU-2.2,CU+2.2,V1-0.1,V1+1.35,4.05,3.6)
    s.box(U0+1.5,U1-1.5,V1,V1+2.6,0,0.32,mat='accent')  # red brick platform
    s.box(CU-6.5,CU+6.5,CV-0.12,CV+0.12,TOTAL-0.05,TOTAL+0.22,mat='accent')  # ridge cresting remnant
    s.chimney(U0+4.0,CV,5.0,7.0,0.65)
    s.band(U0,U1,V0,V1,3.55,3.85,mat='trim',off=0.08)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9 m / hip ridge 6.1 m from one-story depot form and photo proportion; Overture height 3.39 m is eave-like.",photo_credit="NRHP nomination Photos PDF / Section 7 (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
