#!/usr/bin/env python3
"""Hailey Masonic Lodge (08000869), 100 S. 2nd Ave., Hailey, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-2).
1937 one-story red brick Masonic Lodge with daylight basement, flat roof, 30.5x60.75ft, shaped parapet three-bay facade facing southwest, brick pilasters, medallion and name block, tall narrow multipaned sash side bays, side casements with transoms, basement windows, broad front stairs. Photos: looking northeast (facade/stairs), east and south elevations.
MATCH: REJECTED nearest 74167c00 (12.6m, 26.3x10.4m, long axis NW-SE) as wrong building: documented 9.3x18.5m with SW facade requires long axis NE-SW. Chosen 1c066676 (22.8m, 20.9x9.2m, long axis NE-SW) by dimension/orientation convergence; assumptive flag. Note 74167c00 also appears as a Chase House candidate - not used for either.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 119deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="08000869"; NAME='Hailey Masonic Lodge'; GERS="1c066676-9328-4f85-8ca9-bf55963e8289"
ANG=119; EAVE=6.6; TOTAL=7.3
x0,x1,y0,y1=(-4.7, 4.7, -10.5, 8)
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.3, 0.26, 0.24, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-114.313141125,43.522191325)
FOOTPRINTS=[
 {'gersId': '1c066676-9328-4f85-8ca9-bf55963e8289', 'version': 2, 'outline': [[-114.3130548, 43.5222727], [-114.3132823, 43.5221832], [-114.3132275, 43.5221099], [-114.3129999, 43.5221995], [-114.3130548, 43.5222727]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c6f6ff1609945cc0fc0bf3d4d9c245409a3a34d10c945cc0a4422be6d6c245404d2d5beb0b945cc07bb5487fd4c24540ae89bb3008945cc0683ee76ed7c24540c6f6ff1609945cc0fc0bf3d4d9c24540",-114.313141125,43.522191325)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(x0,x1,y0,y1,0,2.2,mat='accent')
    s.walls(x0,x1,y0,y1,2.2,EAVE)
    s.band(x0,x1,y0,y1,EAVE-0.3,EAVE+0.45,mat='wall')
    s.roof_shed_v(x0+0.3,x1-0.3,y0+0.3,y1-0.3,EAVE-0.25,EAVE-0.05)
    s.box(-2.2,2.2,y0-0.25,y0+0.25,EAVE,EAVE+0.95,mat='wall')
    F=((-4.7,-10.5),(4.7,-10.5))
    s.win(F,0.5,1.7,2.3,5.0,'door')
    for t in (0.16,0.84): s.win(F,t,1.0,3.0,5.9)
    for seg in (((-4.7,8),(-4.7,-10.5)),((4.7,-10.5),(4.7,8))):
     for t in (0.2,0.42,0.64,0.86):
      s.win(seg,t,1.25,3.1,5.7); s.win(seg,t,0.95,0.7,1.9)
    s.steps(F,0.5,4.6,2.3,9)
    for u in (-4.7,-1.6,1.6,4.7): s.box(u-0.32,u+0.32,y0-0.2,y0+0.2,2.2,EAVE,mat='trim')
    s.win(F,0.5,0.95,5.55,6.45,'disc')
    s.band(x0,x1,y0,y1,2.05,2.35,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 7.3m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
