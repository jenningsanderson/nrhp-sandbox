#!/usr/bin/env python3
"""Martin County Courthouse (77000755), 201 Lake Ave., Fairmont.
Evidence: Martin County Courthouse: three stories, first story Marquette rain-drop sandstone, second/third Buff-Bedford limestone, concrete foundation, dentiled cornice and balustrade concealing low-pitched roof, windows/doors flanked by pilasters with entabulatures over main doors, central metal domed tower; documented 79x116 ft, 50 ft to roof top, dome 58 ft above roof, 108 ft ground to dome ball. Section 7 read; Photos PDF viewed (front with dome, modern security building to side).
MATCH: Score 37.6, dist 2.4 m, area 933.0 m2; footprint 39.8x26.8 m on axes vs documented 116x79 ft (35.4x24.1 m). Larger north-western candidate (1006 m2, score 29.1) rejected as the 1972 Security Building west of the courthouse described in the nomination.
Frame: u width 39.9 m at -48.4 deg, v depth 26.8 m, front facade at +v; bounds U0..U1/V0..V1 are projected footprint extents about the anchor.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="77000755"; NAME="Martin County Courthouse"; GERS="781a09ed-f8e3-4ab5-886c-24a9a4ce9f5c"
ANG=-48.4; EAVE=13.0; TOTAL=32.9
U0=-26.6; U1=13.3; V0=-13.1; V1=13.7; CU=(U0+U1)/2; CV=(V0+V1)/2
WALL=[0.82, 0.76, 0.64, 1]; ROOF=[0.42, 0.48, 0.46, 1]; ACCENT=[0.62, 0.52, 0.42, 1]; TEXTURE="stone"
ANCHOR=(-94.46488412, 43.65293128)
FOOTPRINTS=[
 {'gersId': '781a09ed-f8e3-4ab5-886c-24a9a4ce9f5c', 'version': 1, 'outline': [[-94.4652231, 43.653031], [-94.4649496, 43.6528128], [-94.4648746, 43.652862], [-94.4648158, 43.6528151], [-94.4647393, 43.6528654], [-94.464791, 43.6529067], [-94.4646995, 43.6529667], [-94.4649801, 43.6531905], [-94.4652231, 43.653031]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000000f61b37c69d57c01823128596d345407392f7bbc19d57c08134ad5e8fd345406eef6481c09d57c08c6665fb90d3454080eac48abf9d57c0e06af8718fd345409faae749be9d57c051d8ea1791d34540691ec022bf9d57c06eeb5d7292d34540ecbdf8a2bd9d57c043f0ae6994d345409db2e43bc29d57c069c70dbf9bd3454000f61b37c69d57c01823128596d34540",-94.46488412,43.65293128)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,15.2,4.5,over=0.3)
    s.box(CU-5.2,CU+5.2,CV-5.2,CV+5.2,14.6,17.2,mat='wall')  # dome drum base
    s.cyl(CU,CV,5.3,17.2,20.8,mat='wall',seg=16)
    s.cone(CU,CV,5.8,20.8,27.8,mat='roof',seg=16)  # metal dome (conical approximation)
    s.cyl(CU,CV,1.35,27.8,30.4,mat='trim',seg=10)  # lantern
    s.cone(CU,CV,1.7,30.4,32.2,mat='roof',seg=10)
    s.column(CU,CV,32.2,TOTAL,0.09,mat='trim')  # finial/ball stem
 
    # Stage 2: openings/features
    for t in (0.12,0.26,0.4,0.6,0.74,0.88):
        s.win(F,t,1.15,1.5,4.4); s.win(F,t,1.15,5.3,8.4); s.win(F,t,1.15,9.3,12.2)
    s.win(F,0.5,1.9,0.35,4.2,'door')
    s.win(F,0.5,1.15,5.3,8.4); s.win(F,0.5,1.15,9.3,12.2)
    for seg in (Lf,Rt):
        for t in (0.18,0.38,0.58,0.78):
            s.win(seg,t,1.1,1.5,4.4); s.win(seg,t,1.1,5.3,8.4); s.win(seg,t,1.1,9.3,12.2)
    for t in (0.25,0.5,0.75):
        s.win(Bk,t,1.1,1.6,4.4); s.win(Bk,t,1.1,5.4,8.4); s.win(Bk,t,1.1,9.4,12.2)
    for t in (0.2,0.4,0.6,0.8):
        s.win(((CU-5.2,CV+5.2),(CU+5.2,CV+5.2)),t,0.85,15.0,16.9,'arch')
 
    # Stage 3: materials/refinement
    s.band(U0,U1,V0,V1,12.45,13.15,mat='trim',off=0.16)  # dentiled cornice + balustrade
    s.band(U0,U1,V0,V1,0,4.7,mat='accent',off=0.07)  # sandstone first story
    s.band(U0,U1,V0,V1,4.7,5.05,mat='trim',off=0.1)
    s.box(CU-2.0,CU+2.0,V1,V1+0.5,4.35,4.85,mat='trim')  # main-door entablature
    s.steps(F,0.5,w=3.6,top=0.5,n=4)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Documented heights: roof top 50 ft (15.2 m), dome ball 108 ft (32.9 m); eave/cornice 13.0 m.",photo_credit="NRHP nomination Photos PDF / Section 7 (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
