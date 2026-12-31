#!/usr/bin/env python3
"""Gordon--Nash Library (88001437), Main St., New Hampton.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (photo 1 viewed). Renaissance Revival gold-brick library (1895) south side Main St: 1 story over high basement (2 at rear), hip-roof main block parallel street, shallow wide entry pavilion centre north facade (semicircular arched entry, sandstone arch/pilasters, 1895 frieze, tall 1/1+stained-transom side windows), east north facade 3 tall windows, west 3 high single-pane, 3-bay ends, sandstone watertable/entablature + copper cornice, slate hips, wide gold chimney on south slope, 1962+1977 flat-roof 2-story rear additions covering rear facade. Photo 1 (north front) viewed.
MATCH: ASSUMPTIVE identity_held: nearest candidate 12.2m, score27.8, 267.0m2 23.6x12.0m E-W rectangle immediately south of NRHP point/Main St - width, axis and south-of-Main position converge; unnamed ML footprint, no name convergence, flagged. Larger candidates W/S rejected as wrong scale/position for street-front block.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 180deg, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88001437"; NAME="Gordon--Nash Library"; GERS="0f34fd01-ce6c-490a-9fc0-762a662ec8f4"
ANG=180; EAVE=7.0; TOTAL=9.6
WALL=[0.72, 0.58, 0.38, 1]; ROOF=[0.34, 0.37, 0.41, 1]; ACCENT=[0.17, 0.21, 0.25, 1]; TEXTURE="brick"
ANCHOR=(-71.651878950,43.605309250)
FOOTPRINTS=[
 {'gersId': '0f34fd01-ce6c-490a-9fc0-762a662ec8f4', 'version': 4, 'outline': [[-71.6520254, 43.6052599], [-71.6517359, 43.605255], [-71.6517325, 43.6053586], [-71.652022, 43.6053635], [-71.6520254, 43.6052599]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000534abec8bae951c0450a0a2879cd454044087e0ab6e951c0c85eeffe78cd4540614f3bfcb5e951c01aadfe637ccd454071917bbabae951c09758198d7ccd4540534abec8bae951c0450a0a2879cd4540",-71.651878950,43.605309250)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # --- stage 1 massing
    # stage5: deepen original block + pavilion within footprint (v -6..6);
    # assumptive unnamed match remains flagged -- geometry cannot verify identity.
    s.walls(-11.8,11.8,-2.4,4.8,0,EAVE)  # original main block, 7.2m deep
    s.roof_hip(-11.8,11.8,-2.4,4.8,EAVE,9.6,3.4,over=0.35)
    s.walls(-4.7,4.7,3.7,6.0,0,7.5)  # entry pavilion, 2.3m deep (projects 1.2)
    s.roof_hip(-4.7,4.7,3.7,6.0,7.5,9.6,1.3,over=0.25)
    s.walls(-11.4,11.4,-6.0,-2.4,0,6.6,mat='wall')  # rear additions
    s.box(-11.6,11.6,-6.2,-2.2,6.6,6.95,mat='roof')
    # --- stage 2 openings
    F=((-11.8,4.8),(11.8,4.8))
    for u in (6.2,8.4,10.6): s.win(F,(u+11.8)/23.6,1.25,2.0,6.6)
    for u in (-10.6,-8.4,-6.2): s.win(F,(u+11.8)/23.6,1.5,3.6,6.6)
    s.win(((-4.7,6.0),(4.7,6.0)),0.5,2.3,1.1,5.6,'arch')
    for u in (-3.2,3.2): s.win(((-4.7,6.0),(4.7,6.0)),(u+4.7)/9.4,1.25,2.0,6.9)
    for seg in (((-11.8,-2.4),(-11.8,4.8)),((11.8,4.8),(11.8,-2.4))):
        for t in (0.22,0.5,0.78): s.win(seg,t,1.2,2.2,6.5); s.win(seg,t,0.95,0.4,1.7)
    for t in (0.18,0.5,0.82):
        s.win(((11.4,-6.0),(-11.4,-6.0)),t,2.0,3.8,6.2); s.win(((11.4,-6.0),(-11.4,-6.0)),t,1.8,0.8,3.0)
    # --- stage 3 refinement
    s.band(-11.8,11.8,-2.4,4.8,0,1.7,mat='trim',off=0.08)  # sandstone watertable
    s.band(-11.8,11.8,-2.4,4.8,6.35,6.8,mat='trim',off=0.14)  # entablature
    s.band(-11.8,11.8,-2.4,4.8,6.8,7.05,mat='roof',off=0.2)  # copper cornice
    s.band(-4.7,4.7,3.7,6.0,6.35,6.9,mat='trim',off=0.14)  # 1895 frieze band (date not modelled)
    s.band(-4.7,4.7,3.7,6.0,6.9,7.5,mat='roof',off=0.18)
    s.brackets(((-11.8,4.8),(11.8,4.8)),6.35,n=28)  # dentils, regular
    s.brackets(((-4.7,6.0),(4.7,6.0)),6.35,n=12)
    s.steps(((-4.7,6.0),(4.7,6.0)),0.5,w=2.6,top=1.1,n=5)
    s.chimney(6.5,-0.9,8.0,10.0,1.15)  # wide chimney on south slope of deepened hip
    for u in (-1.55,1.55): s.box(u-0.3,u+0.3,5.95,6.18,1.1,6.4,mat='trim')  # sandstone pilasters
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 9.6m from nomination form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
