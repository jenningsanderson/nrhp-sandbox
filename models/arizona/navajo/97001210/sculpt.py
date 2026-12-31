#!/usr/bin/env python3
"""Arizona Rancho (97001210), Jct. of Tovar and Apache Sts., Holbrook.
Evidence: Rambling multistory plastered-adobe hotel/rancho, limestone foundation, steep hipped wood-shake roof + gabled dormers (orig six, 1/1), 2/2 windows Greek Revival lintels, two-story flat-roof parapet wing with canales (L plan), Pueblo Revival stucco/veranda modifications, signage. Photo 6 south front viewed.
MATCH: score90 point-in-footprint area340.5, bbox21.5x24.4m complex L; main hip block + flat wing modelled as subsets, complex flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 21.5m at 0deg, v depth 24.4m. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="97001210"; NAME="Arizona Rancho"; GERS="9a493124-222f-4b37-8e84-9455c3970c63"
ANG=0; EAVE=6.8; TOTAL=10.4; W=21.5; D=24.4
WALL=[0.88, 0.82, 0.72, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.45, 0.3, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-110.16134606,34.89961373)
FOOTPRINTS=[{'gersId': '9a493124-222f-4b37-8e84-9455c3970c63', 'version': 2, 'outline': [[-110.1613682, 34.8996262], [-110.1613544, 34.8997261], [-110.1614683, 34.8997367], [-110.1614958, 34.8995368], [-110.161268, 34.8995158], [-110.1612599, 34.8995744], [-110.1612798, 34.8995763], [-110.1612741, 34.8996175], [-110.1613682, 34.8996262]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000526749db538a5bc0f8cf89f32673414034c467a1538a5bc0c76d8f392a734140cef5227f558a5bc067c17a922a7341403fdc7af2558a5bc035c69805247341400c790437528a5bc01e9e6f5523734140002a0b15528a5bc0cf2802412573414059a08268528a5bc0db60f25025734140474c9a50528a5bc063b48eaa26734140526749db538a5bc0f8cf89f326734140",-110.16134606,34.89961373)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: openings/veranda/sign on the modelled main-block and wing
    # walls (was full complex bbox), six dormers, canales + lintels added.
    s.walls(-10,2,-8,6,0,EAVE)
    s.roof_hip(-10,2,-8,6,EAVE,TOTAL,4.0,over=0.45)
    s.walls(2,10,-8,2,0,6.2)
    s.box(2,10,-8,2,6.2,6.55,mat='roof')  # flat parapet wing
    main_s=((2,-8),(-10,-8)); main_n=((-10,6),(2,6)); main_w=((-10,-8),(-10,6))
    wing_s=((10,-8),(2,-8)); wing_e=((10,2),(10,-8)); wing_n=((2,2),(10,2))
    s.win(main_s,0.5,1.3,0.2,2.9,'door')
    for t in (0.14,0.86): s.win(main_s,t,0.95,1.0,3.0)
    for t in (0.14,0.38,0.62,0.86): s.win(main_s,t,0.95,4.2,6.2)
    for t in (0.25,0.55,0.85):
        s.win(wing_s,t,0.95,1.0,3.0); s.win(wing_s,t,0.95,4.0,5.8)
    for t in (0.3,0.7):
        s.win(main_w,t,0.95,1.0,3.0); s.win(main_w,t,0.95,4.2,6.2)
        s.win(main_n,t,0.95,4.2,6.2); s.win(wing_e,t,0.95,1.0,3.0)
        s.win(wing_e,t,0.95,4.0,5.8); s.win(wing_n,t,0.95,4.0,5.8)
    # Greek Revival lintels over main south windows
    for u in (-8.3,-5.4,-2.6,0.3):
        s.box(u-0.65,u+0.65,-8.14,-8.0,6.2,6.38,mat='trim')
    for u in (-8.3,0.3):
        s.box(u-0.65,u+0.65,-8.14,-8.0,3.0,3.18,mat='trim')
    # six gabled dormers: three south slope, three north slope
    for u in (-8,-4.5,-1):
        s.dormer(u,-6.6,'S',7.2,w=1.15,h=1.5,depth=1.5)
        s.dormer(u,4.6,'N',7.2,w=1.15,h=1.5,depth=1.5)
    # veranda attached along both south walls, with deck and posts
    s.box(-10,10,-9.6,-8,3.25,3.5,mat='roof')
    s.box(-10,10,-9.6,-8,0,0.28,mat='trim')
    for u in (-9.5,-6,-2,2,6,9.5): s.column(u,-9.4,0.28,3.25,0.13)
    # sign band on the main south wall above the veranda
    s.box(-8.2,-0.2,-8.18,-8.0,3.6,4.15,mat='accent')  # between floors, clear of windows
    # canales through the wing parapet
    for u in (3.2,5.2,7.2,9.2):
        s.box(u-0.1,u+0.1,-8.75,-8.0,5.85,6.05,mat='accent')
    s.chimney(-4,2,9.4,11.2,0.85)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 10.4m from nomination form, photo proportion and footprint scale; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
