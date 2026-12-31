#!/usr/bin/env python3
"""Hotel Charbonneau (91001718), 207 Wisconsin St., Priest River, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-2).
Three-story 27-room hotel, irregular U plan: 1912 stucco L-shaped original (50x50ft facade/north extension, 30ft remaining depth) + 1920 brick south addition 18x60ft, flat built-up roofs, single-story full-width wooden porch on four boxed posts, recessed double entry, regular sash windows both upper floors. Photos: facade/north wall looking southwest; facade looking west, brick addition at left.
MATCH: Nearest candidate 7.7m (score 32.3, below 34) on Wisconsin St frontage, U-shaped 19.7x19.1m outline area 315m2 matching documented U plan; assumptive flag. Rejected small blocks east across street.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 90deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="91001718"; NAME='Hotel Charbonneau'; GERS="9ac1f805-bdd2-4c49-b9bd-657a9ae532ed"
ANG=90; EAVE=9.6; TOTAL=10.2
x0,x1,y0,y1=(-8.7, 11, -11.5, 7.5)
WALL=[0.55, 0.3, 0.22, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-116.909011175,48.1792307)
FOOTPRINTS=[
 {'gersId': '9ac1f805-bdd2-4c49-b9bd-657a9ae532ed', 'version': 4, 'outline': [[-116.9090769, 48.1793305], [-116.9090769, 48.1792389], [-116.9089998, 48.1792389], [-116.9089998, 48.1792015], [-116.9091124, 48.1792015], [-116.9091124, 48.1791519], [-116.9088556, 48.1791519], [-116.9088556, 48.1793305], [-116.9090769, 48.1793305]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000024c3e0502e3a5dc07156444df416484024c3e0502e3a5dc0e4d5de4cf116484084447f0d2d3a5dc0e4d5de4cf116484084447f0d2d3a5dc073f22213f0164840d698c6e52e3a5dc073f22213f0164840d698c6e52e3a5dc015c20f73ee16484055b2adb02a3a5dc015c20f73ee16484055b2adb02a3a5dc07156444df416484024c3e0502e3a5dc07156444df4164840",-116.909011175,48.1792307)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(1,0))
    # 1912 stucco L (light trim) vs 1920 brick south addition (brick wall texture)
    s.walls(-8.7,11,-11.5,-4.5,0,EAVE,mat='trim')
    s.walls(4,11,-4.5,7.5,0,EAVE,mat='trim')
    s.B.c=tuple(T(-6,1.5)); s.walls(-8.7,-3.2,-4.5,7.5,0,EAVE,mat='wall')
    s.B.c=tuple(T(1,0))
    for r in ((-8.7,11,-11.5,-4.5),(4,11,-4.5,7.5),(-8.7,-3.2,-4.5,7.5)):
     s.band(r[0],r[1],r[2],r[3],EAVE-0.35,EAVE,mat='trim')
     s.roof_shed_v(r[0]+0.3,r[1]-0.3,r[2]+0.3,r[3]-0.3,EAVE-0.3,EAVE-0.08)
    for h in (3.35,6.55): s.band(-8.7,11,-11.5,7.5,h,h+0.22,mat='trim',off=0.08)  # floor bands
    F=((-8.7,-11.5),(11,-11.5))
    s.win(F,0.5,1.9,0.15,2.95,'door')
    for t in (0.1,0.24,0.38,0.62,0.76,0.9): s.win(F,t,1.35,0.75,2.95)
    for h in (4.15,7.35):  # regular multi-bay sash rhythm, both upper floors
     for i in range(9): s.win(F,0.065+i*0.109,0.98,h,h+1.75)
    for seg in (((11,-11.5),(11,7.5)),((-8.7,7.5),(-8.7,-11.5))):  # side elevations, same rhythm
     for h in (1.15,4.15,7.35):
      for t in (0.14,0.32,0.5,0.68,0.86): s.win(seg,t,0.98,h,h+1.7)
    for seg in (((-3.2,-4.5),(-3.2,7.5)),((4,7.5),(4,-4.5))):  # inner U faces
     for h in (4.15,7.35):
      for t in (0.25,0.5,0.75): s.win(seg,t,0.95,h,h+1.7)
    for t in (0.2,0.5,0.8): s.win(((-8.7,7.5),(11,7.5)),t,1.0,4.15,5.9)
    # single-story full-width porch on four boxed posts, deck+beam seated
    s.box(-8.7,11,-13.7,-11.5,0,0.25,mat='trim')
    s.box(-8.9,11.2,-13.85,-11.4,3.2,3.48,mat='roof')
    s.box(-8.7,11,-13.65,-13.35,2.92,3.22,mat='trim')
    for u in (-8.0,-2.0,4.0,10.3): s.box(u-0.22,u+0.22,-13.62,-13.18,0.25,2.95,mat='trim')
    s.steps(F,0.5,2.6,0.35,2)
    s.chimney(8,4,9.3,10.2,0.7,mat='wall')
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.6m/total 10.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
