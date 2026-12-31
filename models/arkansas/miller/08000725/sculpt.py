#!/usr/bin/env python3
"""Swift Building (08000725), 410 E. Broad St., Texarkana.
Evidence: c1920 two-story vernacular commercial Swift Meat Co building, dark brick, flat roof brick parapet cast-concrete capping stepped rises front, parapet brick panels, second-story band of 3/1 double-hung sets symmetric around center single, first center glass door+transom, window sets one side, recessed loading dock other side, blank SW side, rear dock+windows, two rear chimneys. Section 7 read.
MATCH: score 90.0 point-in-footprint area 1006m2 margin 65.6; 33.5x33.8m deep commercial block.
Frame: u width 33.5m at -150deg, v depth 33.8m, front facade at +v (U0..U1 x V0..V1 extents from footprint outline in metres, offset from vertex-mean anchor).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="08000725"; NAME="Swift Building"; GERS="028abb63-a1ad-4b25-8656-6ec6f3eaf7e8"
ANG=-150; EAVE=7.6; TOTAL=8.4; W=33.5; D=33.8
U0=-11.3; U1=22.2; V0=-18.0; V1=15.8
WALL=[0.42, 0.26, 0.2, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.82, 0.78, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-94.03912595,33.42494457)
FOOTPRINTS=[
 {'gersId': '028abb63-a1ad-4b25-8656-6ec6f3eaf7e8', 'version': 2, 'outline': [[-94.0391101, 33.4251255], [-94.0394178, 33.4249908], [-94.0392549, 33.4247315], [-94.0389492, 33.4248653], [-94.0390131, 33.424967], [-94.0391077, 33.4249256], [-94.0391257, 33.4249543], [-94.0390291, 33.4249966], [-94.0391101, 33.4251255]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000005f1ca6c7808257c00b992b836ab6404056783cd2858257c0ea8c391966b640404cedfb26838257c05f0a0f9a5db64040250dc9247e8257c0455a74fc61b640406627cd307f8257c08b70935165b64040652195bd808257c0d99d49f663b64040b87b1409818257c0b5650ae764b64040e805e9737f8257c0a2f4e04966b640405f1ca6c7808257c00b992b836ab64040",-94.03912595,33.42494457)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(U0,U1,V0,V1,0,7.6)
    s.box(U0,U1,V0,V1,7.6,7.85,mat='roof')
    s.band(U0,U1,V0,V1,7.6,8.4,mat='wall',off=0.05)
# STAGE2
    for t in (0.12,0.24,0.36,0.5,0.64,0.76,0.88): s.win(F,t,1.7,4.5,7.1)
    s.win(F,0.5,1.6,0.2,3.4,'door')
    for t in (0.14,0.24,0.34): s.win(F,t,1.4,1.0,3.6)
    s.win(F,0.82,4.5,0.2,3.8,'door')  # recessed loading dock opening
    for t in (0.3,0.5,0.7): s.win(B,t,1.8,4.5,7.0)
    for t in (0.35,0.65): s.win(B,t,1.8,1.0,3.6)
    s.win(B,0.5,2.2,0.2,3.4,'door')
    for t in (0.3,0.55,0.8): s.win(R,t,1.3,4.5,7.0)
# STAGE3
    s.band(U0,U1,V0,V1,8.25,8.45,mat='trim',off=0.14)
    s.box(U0,U0+4,V1-0.2,V1+0.25,8.4,9.1,mat='wall')
    s.box(U1-4,U1,V1-0.2,V1+0.25,8.4,9.1,mat='wall')
    s.box(-6,17,V1,V1+0.16,3.85,4.15,mat='trim')
    for u in (-7,0,11): s.box(u-2.6,u+2.6,V1,V1+0.12,7.35,8.2,mat='accent')
    s.chimney(18,-15,7.6,9.6,0.9); s.chimney(15,-16,7.6,9.6,0.9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.4m from nomination form, storey count and photo proportion; Overture height 4.19m.",photo_credit="NRHP nomination Text PDF photo sheets / Section 7")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
