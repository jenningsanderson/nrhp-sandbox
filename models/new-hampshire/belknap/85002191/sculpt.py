#!/usr/bin/env python3
"""Belmont Public Library (85002191), Main St., Belmont.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (photo 1 viewed). 1-story brick library, long SE facade to Main St, basement exposed at rear, 3-bay front with central semicircular-arched entry (sidelights, fanlight) behind pedimented portico on 4 tapered columns, large 15/15 sash side windows with panels + iron balconets, slate gable roof, wide projecting brick chimneys centered on both gable ends flanked by tall 6/6 windows, rear 3 large windows + 6-bay basement + small entry porch. Photo 1 (SE front) viewed.
MATCH: REASSIGNED confident: rejected top 242d1b86 (11.3m, unnamed, NE of point across Main/Mill); chosen 47c34cb2 named 'Belmont Library', name-sim0.81, class library, 120.1m2 15.1x8.0m rectangle with long SE facade axis NE-SW matching nomination, 33.2m from offset NRHP point.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -125deg, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85002191"; NAME="Belmont Public Library"; GERS="47c34cb2-e28d-44e2-b5b1-d189f6d0eed1"
ANG=-125; EAVE=4.2; TOTAL=7.4
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="brick"
ANCHOR=(-71.482169750,43.443248100)
FOOTPRINTS=[
 {'gersId': '47c34cb2-e28d-44e2-b5b1-d189f6d0eed1', 'version': 2, 'outline': [[-71.482157, 43.4433246], [-71.482264, 43.4432126], [-71.482182, 43.4431716], [-71.482076, 43.4432836], [-71.482157, 43.4433246]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000066a208a9dbde51c0924149dcbeb845407102d369ddde51c06b16c330bbb84540122ee411dcde51c00c42d4d8b9b84540f08b4b55dade51c0346d5a84bdb8454066a208a9dbde51c0924149dcbeb84540",-71.482169750,43.443248100)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # --- stage 1 massing
    s.walls(-7.6,7.6,-4,2.6,0,EAVE)
    s.roof_gable(-7.6,7.6,-4,2.6,EAVE,7.0,axis="u",over=0.35)
    s.walls(-2.2,2.2,2.6,4.0,0,3.9)  # portico block (open front modelled solid sides)
    s.roof_gable(-2.4,2.4,2.5,4.2,3.9,5.3,axis="v",over=0.15)
    # --- stage 2 openings
    F=((-7.6,2.6),(7.6,2.6)); Bk=((7.6,-4),(-7.6,-4))
    for u in (-4.9,4.9): s.win(F,(u+7.6)/15.2,1.7,0.9,3.6)
    s.win(((-2.2,4.0),(2.2,4.0)),0.5,1.9,0.35,3.5,'arch')
    for u in (-4.9,0,4.9): s.win(Bk,(7.6-u)/15.2,1.6,0.9,3.6)
    for t in (0.16,0.36,0.64,0.84): s.win(Bk,t,0.9,-0.1,0.8)
    for seg in (((-7.6,-4),(-7.6,2.6)),((7.6,2.6),(7.6,-4))):
        s.win(seg,0.24,0.95,1.1,3.7); s.win(seg,0.76,0.95,1.1,3.7)
    # --- stage 3 refinement
    s.band(-7.6,7.6,-4,2.6,0,0.55,mat='accent',off=0.07)
    s.band(-7.6,7.6,-4,2.6,3.85,EAVE,mat='trim',off=0.12)
    for u in (-1.85,-1.25,1.25,1.85): s.column(u,3.95,0.35,3.9,0.16)
    s.box(-2.4,2.4,3.85,4.15,3.55,3.95,mat='trim')
    s.steps(((-2.2,4.0),(2.2,4.0)),0.5,w=2.0,top=0.35,n=3)
    s.chimney(-7.6,-0.7,3.4,TOTAL,1.15); s.chimney(7.6,-0.7,3.4,TOTAL,1.15)
    for u in (-4.9,4.9): s.rail(((u-0.95,2.75),(u+0.95,2.75)),0.55,1.15,n=7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 7.4m from nomination form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
