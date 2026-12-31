#!/usr/bin/env python3
"""Gilmanton Academy (83001127), Province Rd., Gilmanton.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-belknap-1).
Colonial Revival wooden academy, near-cruciform: hip-roof main block 2 stories, lower gable pavilion west, hip rear wing east 3 stories same height, open octagonal belfry on low square base center, 2-story projections flanking pavilion with low hip roofs + balustrades; clapboard, granite/brick foundation, box cornice/frieze; west pedimented entry monumental pilasters 3 bays, recessed glazed double doors Queen Anne transom, round window above, 12/2 first + 12/12 second side bays; main north/south 4 windows/story; 2 tall brick chimneys west roof slope. Photo 1 west viewed.
MATCH: CONFIDENT candidate 87458a7c score105.4 point-in-footprint dist0 area388.7m2 named Gilmanton Town Offices (academy reuse); church candidate rejected (83001125).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 110deg from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001127"; NAME="Gilmanton Academy"; GERS="87458a7c-941c-447b-99ce-17c76f959276"
ANG=110; EAVE=7.5; TOTAL=13.0
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.32, 0.31, 0.3, 1]; ACCENT=[0.5, 0.3, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-71.41346744166667, 43.425135391666664)
FOOTPRINTS=[{'gersId': '87458a7c-941c-447b-99ce-17c76f959276', 'version': 2, 'outline': [[-71.4136413, 43.4251677], [-71.413577, 43.4250381], [-71.4135017, 43.4250578], [-71.4134903, 43.4250347], [-71.4133478, 43.425072], [-71.4133652, 43.4251072], [-71.4133067, 43.4251225], [-71.4133511, 43.4252119], [-71.4134188, 43.4251943], [-71.4134399, 43.425237], [-71.4135884, 43.4251981], [-71.4135811, 43.4251834], [-71.4136413, 43.4251677]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000098f15b1979da51c064682be56bb645402e58aa0b78da51c0e98601a667b64540c995d5cf76da51c071f4424b68b64540a6ed04a076da51c024157c8967b64540e8b7544a74da51c0003961c268b645407dd34f9374da51c0a6a5a8e969b64540efedf19d73da51c09a25016a6ab6454000112c5874da51c05d2ff2576db645404d63207475da51c00a794ec46cb645402357a0cc75da51c04b06802a6eb6454051007b3b78da51c022e92ee46cb6454099afdc1c78da51c0abe6de686cb6454098f15b1979da51c064682be56bb64540",-71.41346744166667,43.425135391666664)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-9.9,9.8,-6.7,6.8,0,7.5)
    s.roof_hip(-9.9,9.8,-6.7,6.8,7.5,10.6,5.5,over=0.35)
    s.walls(-5.8,4.7,-11.7,-6.7,0,7.8)
    s.roof_gable(-5.8,4.7,-11.7,-6.7,7.8,10.8,axis='v',over=0.3)
    s.walls(-7.1,8.1,6.8,12.0,0,7.5)
    s.roof_hip(-7.1,8.1,6.8,12.0,7.5,10.2,3.4,over=0.3)
    for t in (0.22,0.78):
        s.win(((-5.8,-11.7),(4.7,-11.7)),t,1.25,1.2,3.6); s.win(((-5.8,-11.7),(4.7,-11.7)),t,1.25,4.6,7.0)
    s.win(((-5.8,-11.7),(4.7,-11.7)),0.5,1.9,0.4,3.4,'door')
    s.win(((-5.8,-11.7),(4.7,-11.7)),0.5,1.55,5.0,6.7,'disc')
    for seg in [((-9.9,-6.7),(-9.9,6.8)),((9.8,-6.7),(9.8,6.8))]:
        for t in (0.2,0.42,0.64,0.86):
            s.win(seg,t,1.15,1.2,3.6); s.win(seg,t,1.15,4.6,7.0)
    for t in (0.25,0.5,0.75):
        s.win(((-7.1,12),(8.1,12)),t,1.15,1.0,3.2); s.win(((-7.1,12),(8.1,12)),t,1.15,4.2,6.4); s.win(((-7.1,12),(8.1,12)),t,1.0,6.7,7.4)
    s.band(-9.9,9.8,-6.7,6.8,7.15,7.55,mat='trim',off=0.12)
    s.band(-5.8,4.7,-11.7,-6.7,3.95,4.25,mat='trim',off=0.08)
    for u in (-8.2,7.4): s.chimney(u,-4.6,7.2,11.2,w=1.25,mat='accent')
    # octagonal open belfry: square base, columns, dome cone
    s.walls(-1.7,1.7,-1.7,1.7,10.0,10.7)
    for a in range(8):
        import math as _m; s.column(1.45*_m.cos(a*_m.pi/4),1.45*_m.sin(a*_m.pi/4),10.7,12.0,r=0.11)
    s.cone(0,0,1.95,12.0,13.0,mat='roof',seg=8)
    s.steps(((-5.8,-11.7),(4.7,-11.7)),0.5,w=3.0,top=0.5,n=3)
    for seg in [((-9.9,-6.7),(-5.8,-6.7)),((4.7,-6.7),(9.8,-6.7))]: s.rail(seg,7.55,8.35,n=9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.5/total 13.0m belfry dome from Photo 1 proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
