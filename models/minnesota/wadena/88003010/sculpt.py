#!/usr/bin/env python3
"""Commercial Hotel (88003010), Jefferson St. South, Wadena, Minnesota.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. ca.1885 three-story five-bay red-brick Commercial Queen Anne hotel, stone foundation, recessed central entry with fanlight/sidelights, display windows with transoms, wooden HOTEL marquee, 1/1 sash (four 2nd-floor, five 3rd-floor front), corbeled cornice/pilasters, central gable projection with HOTEL stone, ca.1925 three-story rear brick addition, many side sash (10-14/floor). Photos p.1 viewed (front, fire-escape balcony).
MATCH: score 90.0 point-in-footprint, dist 0.0m, area 562.0m2, margin 63.3 over 2231m2 neighbour; L-shaped footprint = 14.9m five-bay front block + set-back east/rear addition, fits text. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 65.5deg from east. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="88003010"; NAME='Commercial Hotel'; GERS="614aafbe-a1b4-4867-99f4-13622c9b00fc"
ANG=65.5; EAVE=11.0; TOTAL=12.6
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-95.13786342,46.43938338)
FOOTPRINTS=[
 {'gersId': '614aafbe-a1b4-4867-99f4-13622c9b00fc', 'version': 4, 'outline': [[-95.1377315, 46.4393643], [-95.1377849, 46.439381], [-95.1377405, 46.4394485], [-95.1379931, 46.4395274], [-95.1381183, 46.4393374], [-95.1378122, 46.4392417], [-95.1377315, 46.4393643]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000004208c897d0c857c0d5c3e1163d3847407dd8c177d1c857c0ecbdf8a23d3847406cb587bdd0c857c05ce333d93f384740b7e402e1d4c857c01459106f42384740aa5e23eed6c857c070743a353c38474059ff42ead1c857c00c457012393847404208c897d0c857c0d5c3e1163d384740",-95.13786342,46.43938338)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # Stage 1: L-shaped footprint lock (front block A + east addition B), 3 storeys
    s.walls(-12.6,2.3,-10.1,15.7,0,EAVE); s.walls(2.3,10.5,-5.6,15.7,0,EAVE)
    s.box(-12.6,10.5,-10.1,15.7,EAVE,EAVE+0.25,mat='roof')
    # STAGE2
    F=((-12.6,-10.1),(2.3,-10.1)); Bk=((10.5,15.7),(-12.6,15.7))
    Lf=((-12.6,15.7),(-12.6,-10.1)); Rt=((10.5,-5.6),(10.5,15.7)); St=((2.3,-5.6),(10.5,-5.6))
    for t in (0.1,0.3,0.7,0.9):
        s.win(F,t,1.0,4.4,6.9); s.win(F,t,1.0,7.9,10.3)
    s.win(F,0.5,1.1,4.4,6.9,'door'); s.win(F,0.5,1.0,7.9,10.3)
    s.win(F,0.5,1.8,0.2,3.4,'door')
    for t in (0.22,0.78): s.win(F,t,3.2,0.5,3.5)
    for seg in (Lf,Rt):
        for i in range(9):
            t=0.07+i*0.107
            s.win(seg,t,0.9,1.0,3.2); s.win(seg,t,0.9,4.4,6.9); s.win(seg,t,0.9,7.9,10.3)
    for t in (0.2,0.5,0.8):
        s.win(Bk,t,0.95,1.0,3.2); s.win(Bk,t,0.95,4.4,6.9); s.win(Bk,t,0.95,7.9,10.3)
        s.win(St,t,0.95,4.4,6.9); s.win(St,t,0.95,7.9,10.3)
    # STAGE3
    s.band(-12.6,2.3,-10.1,15.7,10.55,11.0,mat='trim',off=0.09)
    s.band(-12.6,2.3,-10.1,15.7,7.35,7.6,mat='trim',off=0.06)
    s.box(-7.6,-2.7,-10.35,-10.05,11.0,12.6,mat='wall')  # central gable projection
    s.pyramid(-5.15,-10.2,2.45,0.35,12.6,13.1,mat='wall')
    s.box(-11.8,1.5,-11.15,-10.1,3.55,3.85,mat='accent')  # HOTEL marquee (lettering not modelled)
    s.box(-6.6,-3.7,-10.95,-10.1,4.15,4.32,mat='accent')  # fire-escape balcony deck
    s.rail(((-6.6,-10.9),(-3.7,-10.9)),4.32,5.15,n=7)
    for u in (-12.6,-9.6,-6.6,-3.6,-0.6,2.3):
        s.box(u-0.28,u+0.28,-10.28,-10.05,0,11.0,mat='wall')  # front pilasters
    s.steps(F,0.5,w=2.6,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 12.6m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
