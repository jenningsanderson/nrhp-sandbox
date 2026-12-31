#!/usr/bin/env python3
"""Allenstown Meeting House (04001327), Deerfield Rd., Allenstown.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
1815 meeting house, one-story gable-roofed frame on split granite underpinning, 42'8in wide x 35'7in deep, eleven-foot posts, clapboard walls, asphalt shingle roof, single four-panel centre door south facade facing Deerfield Rd, five-bay facade two windows each side of door, three windows each end, five rear north windows centre pulpit window slightly elevated, board-and-batten shutters. Photo viewed (south front + east gable end, shuttered openings, no tower).
MATCH: Confident: top 71610d58 'Old Allenstown Meeting House' score62.8 dist0.3m name-sim0.92, 170.1m2 15.1x11.4m vs nomination 13.0x10.85m.
Anchor = footprint ring vertex-mean (-71.3810600,43.1605871), never NRHP point [-71.38098132199997, 43.160525205000056].
Frame: u at -14.0deg, dimensions explicit in build(). No procedural generator."""
import math, sys
from pathlib import Path
REF="04001327"; NAME="Allenstown Meeting House"; GERS="71610d58-8894-4b8a-89f9-905685a13780"
ANG=-14.0; EAVE=3.35; TOTAL=6.2
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.38, 0.38, 0.4, 1]; ACCENT=[0.85, 0.83, 0.78, 1]; TEXTURE="clapboard"
ANCHOR=(-71.3810600,43.1605871)
FOOTPRINTS=[
 {'gersId': '71610d58-8894-4b8a-89f9-905685a13780', 'version': 2, 'outline': [[-71.3809868, 43.1605207], [-71.3809525, 43.1606203], [-71.3811332, 43.1606534], [-71.3811675, 43.1605539], [-71.3809868, 43.1605207]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004b8d751662d851c05f6a3af18b9445401635988661d851c06fc9bb348f944540de5a817c64d851c0e07e654a9094454014b35e0c65d851c064dfba078d9445404b8d751662d851c05f6a3af18b944540",-71.3810600,43.1605871)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.55,7.55,-5.7,5.7,0,3.35)
    s.roof_gable(-7.55,7.55,-5.7,5.7,3.35,6.2,axis='u',over=0.35)

    F=((-7.55,-5.7),(7.55,-5.7)); Bk=((7.55,5.7),(-7.55,5.7))
    for t in (0.14,0.32,0.68,0.86): s.win(F,t,0.95,1.15,2.85)
    s.win(F,0.5,1.1,0.1,2.7,'door')
    for t in (0.14,0.32,0.68,0.86): s.win(Bk,t,0.95,1.15,2.85)
    s.win(Bk,0.5,0.95,1.55,3.15)  # elevated pulpit window
    for seg in (((-7.55,5.7),(-7.55,-5.7)),((7.55,-5.7),(7.55,5.7))):
        for t in (0.22,0.5,0.78): s.win(seg,t,0.9,1.15,2.85)

    s.band(-7.55,7.55,-5.7,5.7,0,0.45,mat='trim',off=0.05)  # granite underpinning
    for u in (-5.4,-2.7,2.7,5.4):
        s.box(u-0.72,u-0.52,-5.82,-5.7,1.1,2.9,mat='accent'); s.box(u+0.52,u+0.72,-5.82,-5.7,1.1,2.9,mat='accent')  # board shutters
    s.steps(F,0.5,w=1.7,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.35m = eleven-foot posts; ridge 6.2m from gable pitch in photo.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
