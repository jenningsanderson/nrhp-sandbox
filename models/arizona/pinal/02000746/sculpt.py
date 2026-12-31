#!/usr/bin/env python3
"""Kochsmeier, Henry and Anna, House (02000746), 403 W. Second Ave., Casa Grande.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-az4-0). Kochsmeier House: Spanish Colonial Revival wood-frame white stucco, flat parapet roof, red clay tile porch covers, L-plan projecting wing with entry porch at junction, front porch partially enclosed by 3ft wall supporting wood posts with corbelled brackets, double wood entry doors, 4/4 windows with security bars, simple tapered stucco chimney on side. Photo: white stucco, tile porch, barred windows, arched side entry.
MATCH: score 35.2, dist 4.8m, area 141.8m2 vs <2000sqft; margin 24.9. Skewed-town axes 55.7deg; front -v (southeast). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 55.7deg from footprint longest edge; modelled walls are the
decomposed footprint rectangles/polygon in build(), openings only on those walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02000746"; NAME="Kochsmeier, Henry and Anna, House"; GERS="71ba0aa6-504b-468e-b29e-c56e908e614d"
ANG=55.7; EAVE=3.5; TOTAL=4.9
WALL=[0.94, 0.91, 0.85]; ROOF=[0.62, 0.28, 0.18]; ACCENT=[0.16, 0.18, 0.2]; TEXTURE="stucco"
ANCHOR=(-111.75956078,32.87576463)
FOOTPRINTS=[{'gersId': '71ba0aa6-504b-468e-b29e-c56e908e614d', 'version': 4, 'outline': [[-111.7595721, 32.8758403], [-111.7596486, 32.8757456], [-111.7595495, 32.875689], [-111.7594729, 32.8757836], [-111.7595721, 32.8758403]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000f1d4cd49cf05bc06982f2881b704040f15c29159ef05bc0d6ce8b6e187040405d8c81759cf05bc0c53bc09316704040b1ec38349bf05bc0c32f50ad197040400f1d4cd49cf05bc06982f2881b704040",-111.75956078,32.87576463)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def _box(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    s.box=_box  # uv-aligned boxes (lib box yaw misaligns on angled frames)
    def rect(u0,u1,v0,v1,h,cap='accent'):
        s.walls(u0,u1,v0,v1,0,h); s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h-0.02,h,mat='wall',cap=cap)

    rect(-6.35,6.35,-5.6,5.6,3.5)
#STAGE2
    F=((-6.35,-5.6),(6.35,-5.6)); Bk=((6.35,5.6),(-6.35,5.6)); E=((6.35,-5.6),(6.35,5.6)); Wf=((-6.35,5.6),(-6.35,-5.6))
    s.win(F,0.5,1.7,0.2,2.5,'door')
    for t in (0.16,0.84): s.win(F,t,1.3,1.0,2.5)
    for t in (0.3,0.7): s.win(Bk,t,1.2,1.0,2.5)
    s.win(E,0.22,1.1,0.2,2.5,'arch'); s.win(Wf,0.6,1.1,1.0,2.5)
#STAGE3
    s.band(-6.35,6.35,-5.6,5.6,3.35,3.65,mat='wall',off=0.09)
    s.roof_shed_v(-3.1,3.1,-7.4,-5.6,2.65,3.25,mat='roof')  # attached red-tile entry porch
    s.box(-3.1,3.1,-7.55,-7.35,0,0.95,mat='wall')  # 3ft porch wall
    for u in (-2.9,0,2.9):
        s.column(u,-7.45,0.95,2.65,0.11)
        s.box(u-0.28,u+0.28,-7.6,-7.3,2.35,2.65,mat='trim')  # corbelled bracket
    s.chimney(-6.6,2.0,2.4,4.9,0.8,mat='wall')  # documented side chimney
    for u in (-4.3,4.3):
        for du in (-0.4,0,0.4): s.box(u+du-0.035,u+du+0.035,-5.72,-5.66,1.0,2.5,mat='accent')  # security bars
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.5m/total 4.9m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
