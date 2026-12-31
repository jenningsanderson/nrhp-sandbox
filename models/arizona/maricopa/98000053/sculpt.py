#!/usr/bin/env python3
"""Rittenhouse Elementary School (98000053), Ellsworth Rd., 1 mi. N of Rittenhouse Rd., Queen Creek.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1925 one-story red-brick Spanish Colonial Revival school (Queen Creek Elementary), original five rooms, two historic classroom wings added to rear making U-plan, modern infill between wings with rolled asphalt roof, asphalt shingle main roof, wood 6/6 double-hung windows with operable transoms, paired wood entrance doors with semicircular transoms, brick corner pilasters with eave returns, raised floor with concrete steps, several corbelled brick chimneys. Photos 1-4 viewed.
MATCH: Rejected nearest 30.0m2 rectangle at 17.3m (shed/pump house scale, not a five-room school). Chosen 522.5m2 footprint named San Tan Historical Society (the school's museum use), dist 26.4m, score 13.6, height 6.0m. identity_held: score<34 and dist>25m, chosen by name+size convergence. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east, v north (footprint axes ~0deg), ranges inside footprint bbox.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="98000053"; NAME="Rittenhouse Elementary School"; GERS="581bffc7-ddbd-44ab-9be8-b50bf6a1aa2e"
ANG=0.0; EAVE=4.2; TOTAL=5.6
WALL=[0.55, 0.3, 0.22, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.08,0.11,0.15,1]; TEXTURE="brick"
ANCHOR=(-111.63430567500001,33.262706375)
FOOTPRINTS=[
 {'gersId': '581bffc7-ddbd-44ab-9be8-b50bf6a1aa2e', 'version': 1, 'outline': [[-111.6341805, 33.2628079], [-111.6344334, 33.2628056], [-111.6344309, 33.2626049], [-111.6341779, 33.2626071], [-111.6341805, 33.2628079]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
PANEL=[True,1.6]; install_panelization(Builder,PANEL)
PTS=footprint_from_wkb("01030000000100000005000000b3d0ce6996e85bc0b2d073b0a3a140405e1f8c8e9ae85bc0539a289da3a1404099c40f849ae85bc07aa290099da140402416e75e96e85bc04419051c9da14040b3d0ce6996e85bc0b2d073b0a3a14040",-111.63430567500001,33.262706375)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def row(seg,n,w,h0,h1,kind="rect"):
        for i in range(n): s.win(seg,(i+0.5)/n,w,h0,h1,kind)
    # Massing: front classroom/auditorium range, two rear wings, lower infill between (U-plan filled)
    s.walls(-11.4,11.4,6.0,10.7,0,3.9)  # long low one-story school front range
    s.walls(-11.4,-6.5,-10.7,6.0,0,3.7)  # rear classroom wings: U-plan legs
    s.walls(6.5,11.4,-10.7,6.0,0,3.7)
    s.walls(-6.5,6.5,-9.5,1.5,0,2.85)  # subordinate modern infill, set back from front
    s.roof_hip(-11.4,11.4,6.0,10.7,3.9,4.75,2.4,over=0.25)  # low hip, not dominant
    s.roof_gable(-11.4,-6.5,-10.7,6.0,3.7,4.5,axis='v',over=0.2)
    s.roof_gable(6.5,11.4,-10.7,6.0,3.7,4.5,axis='v',over=0.2)
    s.box(-6.5,6.5,-9.5,1.5,2.85,2.97,mat='roof')  # rolled-asphalt infill roof, below wings
    # open courtyard strip v=1.5..6.0 between infill and front range keeps the U legible
    # Openings: tall 6/6 rhythm on all outer walls, paired arched doors
    row(((-11.4,10.7),(11.4,10.7)),11,0.85,1.0,3.15)  # tall 6/6 rhythm, transom line below
    s.box(-11.4,11.4,10.68,10.78,3.18,3.3,mat='trim')  # operable-transom band, front
    row(((11.4,10.7),(11.4,-10.7)),11,0.85,1.0,3.1)
    row(((-11.4,-10.7),(-11.4,10.7)),11,0.85,1.0,3.1)
    row(((-6.5,-10.7),(-6.5,1.5)),6,0.8,1.0,3.0)  # courtyard faces of wings
    row(((6.5,1.5),(6.5,-10.7)),6,0.8,1.0,3.0)
    row(((11.4,-10.7),(-11.4,-10.7)),11,0.85,1.0,3.05)
    for d in (-0.58,0.58):  # paired entrance doors, semicircular transoms, front only
        s.win(((-11.4,10.7),(11.4,10.7)),0.5+d/22.8,0.95,0.25,3.05,'arch')
    s.steps(((-11.4,10.7),(11.4,10.7)),0.5,w=2.6,top=0.35,n=2)  # raised floor steps
    # Refinement: corner/front pilasters, corbelled chimneys, steps
    for u in (-11.25,-5.7,0,5.7,11.25):  # brick pilasters with eave returns
        s.box(u-0.28,u+0.28,10.55,10.84,0,4.02,mat='wall')
        s.box(u-0.4,u+0.4,10.5,10.9,3.9,4.08,mat='wall')
    for u,v in ((-11.25,-10.55),(11.25,-10.55)): s.box(u-0.28,u+0.28,v-0.15,v+0.28,0,3.85,mat='wall')
    for cu,cv in ((-8.95,-3.0),(8.95,-3.0),(0,8.35)):  # corbelled chimneys, clearly rising
        s.box(cu-0.37,cu+0.37,cv-0.37,cv+0.37,3.4,5.15,mat='wall')
        s.box(cu-0.5,cu+0.5,cv-0.5,cv+0.5,5.15,5.38,mat='wall')
        s.box(cu-0.42,cu+0.42,cv-0.42,cv+0.42,5.38,5.6,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 5.6m from nomination form, photo proportion and Overture height 6.0.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
