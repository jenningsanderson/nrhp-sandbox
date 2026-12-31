#!/usr/bin/env python3
"""Building at 400 East Third Street (02000749), 400 E. Third St., Casa Grande.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-az4-0). 400 East Third Street church: Romanesque Revival brick, rusticated concrete block base course, parapeted tower, front-gabled nave, arched openings, square entry porch/vestibule at southwest corner projecting past front with two brick arched entries and entry wall rising as parapet above porch gable, brick pilasters with molded caps, three attic vents. Photo: brick nave right, arched tower/porch left with arched belfry openings.
MATCH: score 39.9, dist 0.1m, area 232.8m2; margin 14.1. Polygon decomposed nave + tower/porch wing at west end. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 58.6deg from footprint longest edge; modelled walls are the
decomposed footprint rectangles/polygon in build(), openings only on those walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02000749"; NAME="Building at 400 East Third Street"; GERS="38f6e168-a788-4dfc-87b8-cf0f8907b0c6"
ANG=58.6; EAVE=5.2; TOTAL=8.55
WALL=[0.5, 0.27, 0.2]; ROOF=[0.32, 0.3, 0.28]; ACCENT=[0.15, 0.17, 0.2]; TEXTURE="brick"
ANCHOR=(-111.75006123,32.87656863)
FOOTPRINTS=[{'gersId': '38f6e168-a788-4dfc-87b8-cf0f8907b0c6', 'version': 2, 'outline': [[-111.7499179, 32.8766168], [-111.7500226, 32.87667], [-111.7501069, 32.876553], [-111.750136, 32.8765678], [-111.7501589, 32.8765361], [-111.7500251, 32.8764681], [-111.7499179, 32.8766168]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000d7cba5a7feef5bc0e58fb3fa34704040b290ca5e00f05bc031b1f9b83670404041005fc001f05bc0f81a82e33270404058e36c3a02f05bc003dda85f337040406a93799a02f05bc0b7a1bd553270404077eb466900f05bc05ebe501b30704040d7cba5a7feef5bc0e58fb3fa34704040",-111.75006123,32.87656863)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def _box(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    s.box=_box  # uv-aligned boxes (lib box yaw misaligns on angled frames)
    def rect(u0,u1,v0,v1,h,cap='accent'):
        s.walls(u0,u1,v0,v1,0,h); s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h-0.02,h,mat='wall',cap=cap)

    rect(-7.7,11.5,-8.7,2.7,5.2)
    s.roof_gable(-7.7,11.5,-8.7,2.7,5.2,7.4,axis='u',over=0.35)
    rect(-7.8,-3.7,-8.7,5.9,8.2)  # parapeted tower / entry vestibule
#STAGE2
    TF=((-7.8,5.9),(-3.7,5.9)); NF=((-3.7,2.7),(11.5,2.7)); TS=((-7.8,-8.7),(-7.8,5.9)); Bk=((11.5,-8.7),(-7.7,-8.7))
    Front=((11.5,2.7),(11.5,-8.7))  # front-gabled nave: three-bay front is the short gable end
    s.win(Front,0.5,2.6,1.2,4.6,'arch')  # primary front window under gable
    for t in (0.16,0.84): s.win(Front,t,1.25,1.4,4.0,'arch')
    s.B.poly(s.T(*Front[0]),s.T(*Front[1]),0.5,3.2,[(-0.5,4.75),(0.5,4.75),(0,5.55)],'trim',0.09)  # pediment suggestion in brickwork
    for v0,v1,h0,h1 in ((-4.15,-1.85,1.25,4.45),(-7.9,-6.7,1.45,3.85),(0.7,1.9,1.45,3.85)):
        s.box(11.48,11.66,v0,v1,h0,h1,mat='accent')  # front openings proud of wall, legible in render
    s.win(TF,0.5,1.6,0.2,3.1,'arch')  # porch arched entry, front
    for t in (0.14,0.32,0.5,0.68,0.86): s.win(TF,t,0.52,6.95,7.85,'arch')  # blind arcade, not belfry openings
    for t in (0.22,0.52,0.82): s.win(NF,t,1.25,1.4,4.2,'arch')  # nave side rhythm
    s.win(TS,0.86,1.5,0.2,3.1,'arch')  # porch arched entry, side
    for t in (0.3,0.65): s.win(Bk,t,1.2,1.4,4.0,'arch')
#STAGE3
    s.band(-7.7,11.5,-8.7,2.7,0,0.95,mat='trim',off=0.08)  # rusticated base course
    s.band(-7.8,-3.7,-8.7,5.9,7.9,8.4,mat='wall',off=0.1)  # tower parapet
    for u in (-1,3.5,8): s.box(u-0.28,u+0.28,2.55,3.05,0.95,5.2,mat='wall')  # side pilasters between bays
    for v in (-7.6,-4.6,-1.4,1.6): s.box(11.35,11.85,v-0.3,v+0.3,0.95,5.2,mat='wall')  # front buttress-pilasters, three bays
    for u in (-7.55,-6.7,-5.85,-5.0,-4.15): s.box(u-0.22,u+0.22,5.75,6.15,8.2,8.55,mat='wall')  # crenellated tower parapet
    s.box(-8.0,-3.5,5.8,6.12,7.9,8.05,mat='trim')  # concrete coping
    s.roof_gable(-7.8,-3.7,2.7,5.9,4.1,5.3,axis='v',over=0.25)  # porch side-gable under entry parapet
    s.steps(TS,0.86,w=2.0,top=0.45,n=3)
    for t in (0.35,0.5,0.65): s.win(TF,t,0.4,4.6,5.3)  # three attic vents
    s.steps(TF,0.5,w=2.2,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 8.4m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
