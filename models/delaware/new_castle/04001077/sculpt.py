#!/usr/bin/env python3
"""Holladay--Harrington House (3705 Kennett Pike, Greenville).
Evidence: NPS Text Sec.7 pp.1-3 + Photos viewed (west facade sun porches/oriel, grounds). c.1927 Colonial Revival/European: 'Two and one half stories, stucco with brick detailing, three bays wide, hipped roof, terra cotta tile roof, copper gutters'; 'central block rectangular with matching single story sun rooms projecting at NW/SW corners'; rear library NE 2-storey, kitchen/servants wing projecting farther, glass 2-storey rear vestibule between; three stucco end chimneys (N/S main, N library). West facade: central entry eared surround, narrow flanking windows, French doors flanking bays with blind arches + panelled shutters, oriel above entrance, sun porches five windows across west, entablature/parapet. Irregular multi-pane sash N/S/rear, shutters.
MATCH: top exact-name candidate kept (49.9, 15.1 m, 314.6 m2, 19-pt outline reads sun porches west + library/kitchen east); unnamed 620 m2 candidate at NRHP point rejected as oversize/merged (garage/grounds mass). Frame u ENE (west facade u=-6.2, rear east +u), v NNW.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="04001077"; NAME="Holladay--Harrington House"; GERS="cff35528-a788-43a3-aec1-9311da4999b9"
ANG=17.1; EAVE=7.3; TOTAL=10.4
WALL=[0.86, 0.8, 0.7, 1]; ROOF=[0.55, 0.32, 0.24, 1]; ACCENT=[0.18, 0.24, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-75.59272316111111, 39.774550572222225)
FOOTPRINTS=[
 {'gersId': 'cff35528-a788-43a3-aec1-9311da4999b9', 'version': 2, 'outline': [[-75.592776, 39.7746369], [-75.5928513, 39.7746226], [-75.5928349, 39.7745789], [-75.5928121, 39.7745819], [-75.5927651, 39.7744644], [-75.5927907, 39.7744586], [-75.5927772, 39.7744211], [-75.5927007, 39.7744366], [-75.5927128, 39.7744716], [-75.592576, 39.7744964], [-75.5926016, 39.7745585], [-75.5926484, 39.7745469], [-75.5926551, 39.7745654], [-75.5926244, 39.7745719], [-75.5926526, 39.7746492], [-75.5927384, 39.7746327], [-75.5927331, 39.7746121], [-75.5927665, 39.7746046], [-75.592776, 39.7746369]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000013000000a376bf0af0e552c02de34b4d27e3434008399446f1e552c00adf56d526e343405bdbca01f1e552c0f9d5c16625e34340148b29a2f0e552c06a49ec7f25e3434073ad07ddefe552c048f542a621e34340de776748f0e552c0908d9b7521e3434020f4c70ff0e552c08aea083b20e343403eb4eaceeee552c0a8e90ebd20e34340ebfaaa01efe552c024d7a8e221e343403f19e3c3ece552c0536fb2b222e34340aae3422fede552c05e2ba1bb24e34340b6018ef3ede552c0ed5b525a24e34340b013a80feee552c07cce82f524e34340f233e48eede552c04673092c25e34340ebb82b05eee552c0b0ef79b427e3434056c50a6defe552c0c274102a27e343406ef0cf56efe552c0fe4a427d26e3434085eae6e2efe552c0642a583e26e34340a376bf0af0e552c02de34b4d27e34340",-75.59272316111111,39.774550572222225)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-6.2,6.0,-8.6,6.8,0,7.3)                    # main block 2.5 storeys
    s.roof_hip(-6.2,6.0,-8.6,6.8,7.3,10.4,inset=3.6,over=0.55)  # tile hip, wide eaves
    # Sun porches: full-depth pavilions wrapping NW/SW corners, attached
    # along the main block end walls (footprint east edge u=-1.7, Photos
    # west facade) and projecting forward of the facade line to u=-8.6;
    # not thin strips. Their outer ends flank the main block, per photos.
    s.walls(-8.6,-1.7,5.6,10.9,0,3.5); s.walls(-8.6,-1.7,-12.7,-8.1,0,3.5)
    s.box(-8.6,-1.7,5.6,10.9,3.5,3.75,mat="roof"); s.box(-8.6,-1.7,-12.7,-8.1,3.5,3.75,mat="roof")
    s.walls(6.0,9.0,-0.1,8.7,0,6.6)                     # library NE
    s.roof_hip(6.0,9.0,-0.1,8.7,6.6,8.9,inset=1.6,over=0.4)
    s.walls(6.0,10.2,-9.4,-2.2,0,6.6)                   # kitchen/servants wing SE
    s.roof_hip(6.0,10.2,-9.4,-2.2,6.6,8.9,inset=1.8,over=0.4)
    s.walls(6.0,7.6,-2.2,-0.1,0,6.2,mat="accent")       # glass rear vestibule
    s.chimney(-1.0,6.8,6.8,11.0,w=0.95); s.chimney(-1.0,-8.6,6.8,11.0,w=0.95)
    s.chimney(7.5,8.7,6.2,9.8,w=0.85)

def openings(s):
    # west facade u=-6.2, v-8.6..6.8: centre door + narrow lights, French doors, oriel
    seg=((-6.2,-8.6),(-6.2,6.8))
    s.win(seg,0.5,1.35,0.25,3.1,"door")
    for t in (0.42,0.58):
        s.win(seg,t,0.55,1.2,3.0)
    for t in (0.16,0.84):
        s.win(seg,t,1.9,0.25,3.3,"arch")   # French doors under blind arch
    for t in (0.16,0.34,0.66,0.84):
        s.win(seg,t,1.1,4.4,6.6)
    s.box(-6.95,-6.2,-1.9,0.1,3.6,6.3,mat="trim")       # oriel above entrance
    s.win(((-6.95,-1.9),(-6.95,0.1)),0.5,1.35,4.1,6.0)
    s.steps(seg,0.5,w=2.0,top=0.45,n=3)
    for v0,v1 in ((5.6,10.9),(-12.7,-8.1)):  # sun porches: 5 windows west
        for k in range(5):
            s.win(((-8.6,v0),(-8.6,v1)),(k+0.5)/5,0.78,0.8,3.0)
        # glazed end + east return faces (sun-room wrap), door to terrace
        for k in range(3):
            s.win(((-8.6,v1),(-1.7,v1)),(k+0.5)/3,1.15,0.8,3.0)
        s.win(((-1.7,v0),(-1.7,v1)),0.5,1.15,0.25,2.9,"door")
    # South elevation ~5 bays, irregular fenestration (Sec.7); north end
    # wall largely covered by sun porch/library, two 8/8 sash above porch
    for t,w in ((0.45,0.85),(0.62,1.05),(0.78,1.05),(0.92,0.85)):
        s.win(((-6.2,-8.6),(6.0,-8.6)),t,w,1.1,3.2)
    for t in (0.25,0.55,0.85):  # kitchen wing south face
        s.win(((6.0,-9.4),(10.2,-9.4)),t,1.0,1.1,3.1)
        s.win(((6.0,-9.4),(10.2,-9.4)),t,1.0,4.3,6.2)
    for t in (0.18,0.45,0.68,0.88):
        s.win(((-6.2,-8.6),(6.0,-8.6)),t,1.05,4.5,6.6)
    for t in (0.3,0.55,0.82):
        s.win(((-6.2,6.8),(6.0,6.8)),t,1.05,4.5,6.6)
    s.win(((-6.2,6.8),(6.0,6.8)),0.68,1.05,1.1,3.2)
    for k in range(3):  # rear wings east faces
        t=(k+0.5)/3
        s.win(((9.0,-0.1),(9.0,8.7)),t,1.05,1.1,3.1)
        s.win(((9.0,-0.1),(9.0,8.7)),t,1.05,4.3,6.2)
        s.win(((10.2,-9.4),(10.2,-2.2)),t,1.05,1.1,3.1)
        s.win(((10.2,-9.4),(10.2,-2.2)),t,1.05,4.3,6.2)

def refine(s):
    s.band(-6.2,6.0,-8.6,6.8,6.95,7.3,mat="trim",off=0.16)  # wide eave entablature
    s.band(-8.6,-1.7,5.6,10.9,3.25,3.55,mat="trim",off=0.1)
    s.band(-8.6,-1.7,-12.7,-8.1,3.25,3.55,mat="trim",off=0.1)
    s.band(-6.2,6.0,-8.6,6.8,0,0.7,mat="roof",off=0.08)     # stone foundation course

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"2.5 storeys: main eave 7.3 m, terra-cotta tile hip ridge 10.4 m, sun porches 3.5 m parapet, library/kitchen wings 2 storeys (Sec.7 + Photos); Overture height 7.10 m agrees with eave.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
