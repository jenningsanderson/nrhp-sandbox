#!/usr/bin/env python3
"""Libby Museum (98000690), Jct. of 109N and Lang Pond Rd., Wolfeboro.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
1912 single-story museum approx 120x40ft, cement foundation, stucco walls to ~20ft roof line, 30 tall 6'6x4'4 translucent windows (10 front,12 back,4 each side), one-bay gable portico south front on 24x12ft slab posts, hip roof asphalt (once Spanish tile), dentil cornice in photo. Photo 1 viewed (SE).
MATCH: Chosen 37eec5be score90 point-in-footprint 598.2m2 38.2m long with S portico notch; confident.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -10.0deg, v depth/rear as noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="98000690"; NAME="Libby Museum"; GERS="37eec5be-8eaa-4192-b6f4-9ca240d565a1"
ANG=-10.0; EAVE=6.1; TOTAL=8.8
WALL=[0.88, 0.83, 0.72, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.45, 0.4, 0.34, 1]; TEXTURE="stucco"
ANCHOR=(-71.2584806,43.6143312)
FOOTPRINTS=[
 {'gersId': '37eec5be-8eaa-4192-b6f4-9ca240d565a1', 'version': 4, 'outline': [[-71.2586928, 43.6144678], [-71.2587241, 43.6143396], [-71.2585453, 43.6143167], [-71.2585532, 43.6142843], [-71.2584252, 43.614268], [-71.2584191, 43.6142928], [-71.258259, 43.6142723], [-71.2582259, 43.614408], [-71.2586928, 43.6144678]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000007ced3e6c8ed051c0f8b880e1a6ce4540f80b87ef8ed051c0a15115aea2ce4540350296018cd051c07ef1fbeda1ce4540ac91b8228cd051c01f7931dea0ce4540969dd9098ad051c05b7d7555a0ce45405aca43f089d051c08a157f25a1ce454073b9c15087d051c05bab8779a0ce4540bbdeecc586d051c04c33ddeba4ce45407ced3e6c8ed051c0f8b880e1a6ce4540",-71.2584806,43.6143312)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing / Stage 2 openings / Stage 3 refinement (final script folds all)
    s.walls(-19.5,18.7,-3.0,11.9,0,6.1); s.roof_hip(-19.5,18.7,-3.0,11.9,6.1,8.8,7.0,over=0.4)
    s.walls(-4.9,5.6,-6.1,-3.0,0,5.2,sides='EW'); s.roof_gable(-4.9,5.6,-6.1,-3.0,5.2,7.4,axis='v',over=0.35)
    s.band(-19.5,18.7,-3.0,11.9,0,1.0,mat='accent',off=0.05)
    # Openings/features
    F=((-19.5,-3.0),(18.7,-3.0))
    for k in range(10):
        t=0.06+k*0.098
        if 0.38<t<0.62: continue
        s.win(F,t,1.3,2.2,5.4)
    s.win(F,0.5,1.6,0.4,3.6,'door')
    Bk=((18.7,11.9),(-19.5,11.9))
    for k in range(12): s.win(Bk,0.05+k*0.082,1.3,2.2,5.4)
    for seg in (((-19.5,11.9),(-19.5,-3.0)),((18.7,-3.0),(18.7,11.9))):
        for t in (0.18,0.4,0.62,0.84): s.win(seg,t,1.3,2.2,5.4)
    # Materials/refinement
    s.band(-19.5,18.7,-3.0,11.9,5.55,6.1,mat='trim',off=0.14)
    for u in (-4.4,5.1): s.column(u,-5.7,0.4,5.2,0.22)
    s.box(-5.2,5.9,-6.4,-2.8,0.15,0.4,mat='trim')
    for u in range(-18,19,4): s.box(u-0.18,u+0.18,-3.18,-3.0,1.0,5.55,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.1m = 20ft wall in nomination; hip ridge 8.8m photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
