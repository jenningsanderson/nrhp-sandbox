#!/usr/bin/env python3
"""Miller County Courthouse (98000578), 400 Laurel St., Texarkana.
Evidence: 1939 four-story WPA Moderne/Art Deco cut-limestone + molded-concrete courthouse, symmetrical plan, central block 11 bays front (SW, Laurel St) with central entry, flanking one-story wings 4 bays, side NW elevation 8-bay central + 3-bay wings, set-back fourth-floor jail, flat built-up roof, stepped pilasters with eagles + MILLER COUNTY COURTHOUSE inscription, 12 stone steps with balustrades/lamps, 1974 east addition matching stone. Section 7 read; entrance photo viewed.
MATCH: NRHP point offset ~1km east (candidates there are 76-117m2 houses, rejected); chosen footprint named 'Miller County Courthouse' 6738d634 area 1594m2 height 14.2m at 400 Laurel (from Adams 08000726 candidate list, dist 14.8m from that point) - exact name/address convergence. Identity high by name, point offset flagged; same footprint rejected for Adams station.
Frame: u width 42.5m at 120deg, v depth 42.8m, front facade at +v (U0..U1 x V0..V1 extents from footprint outline in metres, offset from vertex-mean anchor).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="98000578"; NAME="Miller County Courthouse"; GERS="6738d634-ada8-4239-aafc-3c8b74c91cfa"
ANG=120; EAVE=13.2; TOTAL=15.6; W=42.5; D=42.8
U0=-18.8; U1=23.7; V0=-21.1; V1=21.7
WALL=[0.78, 0.75, 0.69, 1]; ROOF=[0.42, 0.41, 0.39, 1]; ACCENT=[0.55, 0.53, 0.5, 1]; TEXTURE="ashlar"
ANCHOR=(-94.03843320,33.42645268)
FOOTPRINTS=[
 {'gersId': '6738d634-ada8-4239-aafc-3c8b74c91cfa', 'version': 4, 'outline': [[-94.0386909, 33.426573], [-94.0387573, 33.4265421], [-94.0386867, 33.4264364], [-94.0386727, 33.4264429], [-94.0385941, 33.4263253], [-94.0386084, 33.4263186], [-94.0385371, 33.4262118], [-94.0384378, 33.426258], [-94.038446, 33.4262703], [-94.0383539, 33.4263131], [-94.0383221, 33.4263279], [-94.0383143, 33.4263162], [-94.0381996, 33.4263697], [-94.038207, 33.4263808], [-94.0381738, 33.4263963], [-94.038229, 33.4264787], [-94.0382063, 33.4264893], [-94.0382509, 33.4265688], [-94.0383057, 33.4266376], [-94.03835, 33.426617], [-94.0384076, 33.4267028], [-94.038484, 33.4266672], [-94.0384779, 33.4266582], [-94.0386837, 33.4265622], [-94.0386909, 33.426573]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000019000000c88965e9798257c0a52daef199b64040cdfee5ff7a8257c0ffee78ee98b6404092d2c7d7798257c078e9cb7795b64040e06f0f9d798257c0428e52ae95b6404063546353788257c08c7ad2d391b6404075d65d8f788257c098569e9b91b64040b10b5064778257c0ab15b71b8eb64040887bd1c3758257c045d4449f8fb640405e2a36e6758257c0c8e0720690b64040248bea63748257c09e2d7b6d91b64040b38d89de738257c0a9efa1e991b64040065ed2bd738257c0a4607c8791b64040192ebcdc718257c0afc0464893b640409cdec5fb718257c037d263a593b6404019a48570718257c055d1692794b6404090300c58728257c06578a2da96b640401340d6f8718257c006cc8d3397b64040b922e7b3728257c03abf72ce99b640400630c099738257c0399f950f9cb640404df38e53748257c07575c7629bb64040be7a2645758257c04a8e85329eb64040d55a9885768257c05023e3079db640409a87026c768257c0fdc863bc9cb64040da9832cb798257c0db5a159799b64040c88965e9798257c0a52daef199b64040",-94.03843320,33.42645268)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-14,14,-13,15,0,12.6)  # central block, 3 stories
    s.walls(-10,10,-9,11,12.6,15.6)  # set-back fourth floor jail
    s.walls(-20,-14,-10,15,0,4.6); s.walls(14,20,-10,15,0,4.6)  # one-story wings
    s.box(-14,14,-13,15,12.6,12.9,mat='roof'); s.box(-10,10,-9,11,15.6,15.9,mat='roof')
    s.box(-20,-14,-10,15,4.6,4.9,mat='roof'); s.box(14,20,-10,15,4.6,4.9,mat='roof')
# STAGE2
    for i in range(11):
        u=-12.5+i*2.5; t=(u-U0)/(U1-U0)
        if i!=5: s.win(F,t,1.4,1.2,3.9)
        s.win(F,t,1.4,5.2,8.0); s.win(F,t,1.4,9.2,12.0)
    s.win(F,0.5,2.6,0.6,4.6,'door')
    for u in (-18.5,-16.2,16.2,18.5):
        s.win(F,(u-U0)/(U1-U0),1.4,1.2,3.9)
    for seg in (L,R):
        for t in (0.2,0.38,0.56,0.74,0.9):
            s.win(seg,t,1.4,1.2,3.9); s.win(seg,t,1.4,5.2,8.0); s.win(seg,t,1.4,9.2,12.0)
    for t in (0.25,0.4,0.5,0.6,0.75):
        s.win(B,t,1.4,1.2,3.9); s.win(B,t,1.4,5.2,8.0); s.win(B,t,1.4,9.2,12.0)
    for u in (-7.5,-5,-2.5,0,2.5,5,7.5):
        s.win((( -10,11),(10,11)),(u+10)/20,1.2,13.2,15.1)  # jail windows
# STAGE3
    for u in (-3.4,3.4): s.box(u-0.55,u+0.55,15,15.7,0.6,12.6,mat='trim')  # eagle pilasters (eagles simplified)
    s.box(-6,6,15,15.35,10.6,11.7,mat='accent')  # inscription, lettering not modelled
    s.box(-3.2,3.2,15,15.5,4.7,5.9,mat='trim')  # floral lintel panel
    s.band(-14,14,-13,15,12.25,12.65,mat='trim',off=0.14)
    s.band(-20,20,-10,15,4.25,4.65,mat='trim',off=0.12)
    s.steps(F,0.5,w=7,top=0.6,n=6)
    for u in (-4.6,4.6): s.column(u,18.5,0,3.6,0.09,mat='accent')  # lamp poles
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.2m/total 15.6m from nomination form, storey count and photo proportion; Overture height 14.22m.",photo_credit="NRHP nomination Text PDF photo sheets / Section 7")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
