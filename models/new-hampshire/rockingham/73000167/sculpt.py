#!/usr/bin/env python3
"""Beck, Samuel, House (73000167), The Hill, Portsmouth.
Evidence: NPS Text Section 7 + Photos viewed. Rectangular central-chimney 2-story house, single room deep, symmetrical fenestration, early Federal doorway arched fanlight with applied columns/pediment, asbestos siding over frame (photo: light shingle-like siding), added rear ell noted (not in footprint). Photo: front facing easterly, 5-bay front door center-right of center pair, 2 windows each side both floors, gable roof ridge parallel to front, central brick chimney, gable-end attic window.
MATCH confident: point-in-footprint score90 dist0 area92.1m2 10.9x8.6m; nearest other 10m rejected as neighbor.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 37.5deg.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="73000167"; NAME="Beck, Samuel, House"; GERS="d1919438-d019-4adb-b886-42d2ce688cdb"
ANG=37.5; EAVE=5.6; TOTAL=8.0
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.3, 0.28, 0.28, 1]; ACCENT=[0.48, 0.28, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-70.76014175,43.078369025)
FOOTPRINTS=[
 {'gersId': 'd1919438-d019-4adb-b886-42d2ce688cdb', 'version': 2, 'outline': [[-70.7602271, 43.0783703], [-70.7601632, 43.0783087], [-70.7600564, 43.0783677], [-70.7601203, 43.0784294], [-70.7602271, 43.0783703]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001b02918fa7b051c026bdb909088a4540dae78c83a6b051c003bffc04068a4540644799c3a4b051c00848eaf3078a4540a5619dcfa5b051c0bf057ef9098a45401b02918fa7b051c026bdb909088a4540",-70.76014175,43.078369025)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5.44,5.44,-4.3,4.3,0,EAVE)
    s.roof_gable(-5.44,5.44,-4.3,4.3,EAVE,TOTAL,axis='u',over=0.35)
    F=((-5.44,-4.3),(5.44,-4.3)); Bk=((5.44,4.3),(-5.44,4.3)); Lf=((-5.44,4.3),(-5.44,-4.3)); Rt=((5.44,-4.3),(5.44,4.3))
    # stage-5 front rhythm per photo: tight window pairs flanking door right of center, tall window above door
    for u in (-4.3,-3.1,2.9,4.3):
        t=(u+5.44)/10.88; s.win(F,t,0.85,1.0,2.9); s.win(F,t,0.85,3.7,5.3)
    s.win(F,(0.9+5.44)/10.88,1.15,0.35,3.05,'arch')
    s.win(F,(0.9+5.44)/10.88,0.9,3.5,5.45)  # tall upper center window above door
    for t in (0.3,0.7):
        s.win(Bk,t,0.85,1.0,2.9); s.win(Bk,t,0.85,3.7,5.3)
    for seg in (Lf,Rt):  # gable ends: one window per story + attic (below)
        s.win(seg,0.5,0.8,1.0,2.9); s.win(seg,0.5,0.8,3.7,5.3)
    s.win(Lf,0.5,0.65,6.1,7.2); s.win(Rt,0.5,0.65,6.1,7.2)
    s.chimney(0,0,6.5,8.7,w=1.15,mat='accent')
    s.band(-5.44,5.44,-4.3,4.3,0,0.55,mat='accent',off=0.05)
    s.band(-5.44,5.44,-4.3,4.3,5.25,5.6,mat='trim',off=0.09)
    s.box(0.05,1.75,-4.75,-4.3,3.15,3.38,mat='trim')
    s.column(0.18,-4.62,0.35,3.15,0.09); s.column(1.62,-4.62,0.35,3.15,0.09)
    s.steps(F,(0.9+5.44)/10.88,w=1.7,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6/total 8.0m from 2-story form + photo proportion; Overture height 5.42m corroborates eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
