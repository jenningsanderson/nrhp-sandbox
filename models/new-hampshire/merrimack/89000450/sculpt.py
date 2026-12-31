#!/usr/bin/env python3
"""Lower Warner Meetinghouse (89000450), NH 103, Lower Warner.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). 1844-45 Greek Revival frame meetinghouse, faces south to NH103, rectangular gable asphalt roof, white 4in clapboard, granite block base no cellar. South 3 bays: outer 20/20 sash split blinds, center deeply recessed paired doors, granite steps, pediment return cornice triangular louver, broad frieze, paneled cornerboards. East/west identical three near-full-height 20/20 sash. North plain, one gable window. Two-stage flush-board tower from gallery/front, rectangular louvers (not north), cavetto cornices; steeple lost 1893/94 so flat cap, NOT rebuilt. Two slender brick chimneys arched caps SE/SW roof corners. Photo1 south+east viewed.
MATCH: Confident: score37.0 dist3.0m area210.2m2 13.3x15.9m, nearest with margin over 73.7m2 house candidate; size/orientation south front on NH103 converge.
Frame: u 13.34m east along south front at 2.2deg (u -5.34..8.0, centre 1.33), v 15.89m north depth, front v=-7.48. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="89000450"; NAME="Lower Warner Meetinghouse"; GERS="dd35d0e6-2c4d-4363-a6a5-8a1812971a0e"
ANG=2.2; EAVE=5.6; TOTAL=12.6
WALL=[0.95, 0.94, 0.9, 1]; ROOF=[0.28, 0.27, 0.27, 1]; ACCENT=[0.12, 0.14, 0.12, 1]; TEXTURE="clapboard"
ANCHOR=(-71.7987704,43.27459416000001)
FOOTPRINTS=[
 {'gersId': 'dd35d0e6-2c4d-4363-a6a5-8a1812971a0e', 'version': 1, 'outline': [[-71.7988352, 43.2745754], [-71.7988325, 43.2745247], [-71.7986682, 43.2745294], [-71.7986759, 43.274673], [-71.7988402, 43.2746683], [-71.7988352, 43.2745754]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000600000031b9ac1d20f351c0a0a4654925a34540d89e591220f351c0dc3818a023a34540bbd639611df351c02f6585c723a345409ea685811df351c00f0c207c28a34540ba6ea53220f351c0bcdfb25428a3454031b9ac1d20f351c0a0a4654925a34540",-71.7987704,43.27459416000001)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5.34,8.0,-7.48,8.41,0,EAVE)
    s.roof_gable(-5.34,8.0,-7.48,8.41,EAVE,8.7,axis='v',over=0.35)
    s.walls(-0.45,3.11,-7.1,-3.55,6.2,9.3)  # tower lower stage, front centre u=1.33
    s.walls(0.05,2.61,-6.85,-4.3,9.3,TOTAL-0.35)  # tower upper/louver stage, steeple lost
    F=((-5.34,-7.48),(8.0,-7.48)); Bk=((8.0,8.41),(-5.34,8.41)); Lf=((-5.34,8.41),(-5.34,-7.48)); Rt=((8.0,-7.48),(8.0,8.41))
    s.win(F,0.5,1.9,0.25,3.4,'door')  # paired recessed doors
    for t in (0.20,0.80): s.win(F,t,1.25,1.0,4.6)
    for t in (0.22,0.5,0.78): s.win(Lf,t,1.25,1.0,4.6); s.win(Rt,t,1.25,1.0,4.6)
    s.win(Bk,0.5,1.0,6.0,7.6)  # rear gable window
    for seg in (((0.05,-6.85),(2.61,-6.85)),((2.61,-6.85),(2.61,-4.3)),((0.05,-4.3),(0.05,-6.85))):
        s.win(seg,0.5,1.15,9.9,11.7)  # tower louvers S/E/W, none north
    s.band(-5.34,8.0,-7.48,8.41,5.05,5.6,mat='trim',off=0.1)  # frieze
    s.band(-5.34,8.0,-7.48,8.41,0,0.55,mat='accent',off=0.07)  # granite base
    s.box(-0.7,3.36,-7.35,-3.3,9.05,9.35,mat='trim')  # tower cavetto cornice 1
    s.box(-0.2,2.86,-7.1,-4.05,12.0,12.6,mat='trim')  # tower cap cornice, no steeple
    s.win(((-0.7,-7.48),(3.36,-7.48)),0.5,1.1,6.35,7.25,'disc')  # triangular pediment louver (disc approx)
    for u in (-4.6,7.25): s.chimney(u,-6.55,6.4,9.0,0.55,mat='accent')  # SE/SW slender brick chimneys
    for u in (-3.35,6.0):  # split blinds flanking front windows
        s.box(u-1.05,u-0.72,-7.62,-7.5,1.0,4.6,mat='accent'); s.box(u+0.72,u+1.05,-7.62,-7.5,1.0,4.6,mat='accent')
    s.steps(((-5.34,-7.48),(8.0,-7.48)),0.5,w=2.4,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/ridge 8.7m/tower total 12.6m from photo proportion vs 13.3m front; steeple absent since 1893/94.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
