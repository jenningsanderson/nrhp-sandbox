#!/usr/bin/env python3
"""Contoocook Railroad Depot (06000131), 868 Main St., Hopkinton.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
Contoocook Depot 1849, rectangular 50'5in x 24'5in, axis east-west parallel tracks, stone/brick foundation, brick chimney north of ridge west/centre, wood frame 1.5 stories gable roof, clapboard walls wood shingle roof, 6/6 sash flat casings peaked head casings, deep eaves rafter tails ~6ft on long sides, south entrance/waiting rooms, north track side asymmetrical doors/windows around three-sided central bay window, both ends two first-story + two gable windows, semaphore mast in front of bay. Photo viewed (south/east, two-tone walls, deep eaves).
MATCH: REASSIGNED to named ea971d3c 'Contoocook Railroad Depot' 173.9m2 15.5x11.3m (building 15.4x7.4m + platform/eaves) dist39.5m name-sim1.00. REJECTED top f5b3cf36 138.1m2 dist9.6m unnamed south building and gazebo 4cb00061. identity_held: assumptive by exact name+length, NRHP point offset SE.
Anchor = footprint ring vertex-mean (-71.7131715,43.2227446), never NRHP point [-71.71259723299994, 43.22264708500006].
Frame: u at -19.0deg, dimensions explicit in build(). No procedural generator."""
import math, sys
from pathlib import Path
REF="06000131"; NAME="Contoocook Railroad Depot"; GERS="ea971d3c-390c-4962-868f-2826c3fbb7eb"
ANG=-19.0; EAVE=3.8; TOTAL=6.8
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.25, 0.32, 0.28, 1]; TEXTURE="clapboard"
ANCHOR=(-71.7131715,43.2227446)
FOOTPRINTS=[
 {'gersId': 'ea971d3c-390c-4962-868f-2826c3fbb7eb', 'version': 2, 'outline': [[-71.7132386, 43.2228157], [-71.7132846, 43.2227189], [-71.7131043, 43.2226734], [-71.7130583, 43.2227702], [-71.7132386, 43.2228157]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ab4f83b3a5ed51c086449039859c4540636f7374a6ed51c0bdd98b0d829c4540c4c83780a3ed51c03558dd8f809c45400ca947bfa2ed51c0fec2e1bb839c4540ab4f83b3a5ed51c086449039859c4540",-71.7131715,43.2227446)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.75,7.75,-3.7,3.7,0,3.8)
    s.roof_gable(-7.75,7.75,-3.7,3.7,3.8,6.8,axis='u',over=0.9)
    s.box(-7.9,7.9,-5.7,-3.7,0,0.35,mat='trim')  # south platform
    s.box(-7.9,7.9,3.7,5.7,0,0.35,mat='trim')  # north track platform
    s.prism([(-1.2,3.7),(1.2,3.7),(0.8,4.7),(-0.8,4.7)],0.35,3.4,mat='wall',cap='roof')  # three-sided bay north

    F=((-7.75,-3.7),(7.75,-3.7)); Bk=((7.75,3.7),(-7.75,3.7))
    for t in (0.12,0.3,0.7,0.88): s.win(F,t,0.9,1.15,2.9)
    s.win(F,0.5,1.1,0.35,2.85,'door')
    for t in (0.1,0.28,0.72,0.9): s.win(Bk,t,0.9,1.15,2.9)
    s.win(Bk,0.38,1.0,0.35,2.85,'door'); s.win(Bk,0.62,1.0,0.35,2.85,'door')
    s.win(((-0.8,4.7),(0.8,4.7)),0.5,0.8,1.15,2.9)
    for seg in (((-7.75,3.7),(-7.75,-3.7)),((7.75,-3.7),(7.75,3.7))):
        for t in (0.3,0.7):
            s.win(seg,t,0.85,1.15,2.9); s.win(seg,t,0.8,4.3,5.6)

    s.band(-7.75,7.75,-3.7,3.7,0,1.05,mat='accent',off=0.05)  # dark lower wall band in photo
    s.chimney(-3.5,0.8,5.6,7.8,w=0.85,mat='accent')
    s.column(0,5.35,0.35,7.6,0.09,mat='accent')  # semaphore mast
    s.box(-0.05,1.35,5.28,5.42,7.15,7.45,mat='accent')  # semaphore arm
    s.steps(F,0.5,w=1.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/ridge 6.8m from 1.5-story form, deep eaves and photo proportion; footprint depth includes platforms.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
