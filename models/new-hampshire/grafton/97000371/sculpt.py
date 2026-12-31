#!/usr/bin/env python3
"""Hanover Town Library (97000371), 130 Etna Rd., Hanover (Etna village).
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (Photo 1 east/front,
Photo 2 south/left, Photo 3 rear viewed). 1905 Colonial Revival single-story
brick library, stated 33'-10" wide x 27'-10" deep, walls 12ft high stretcher
bond, granite foundation facing/lintels/sills, 12/10-pitch slate hip roof,
paired tall narrow double-hung windows with wide center mullion + small fixed
pane above, front door with sidelights recessed ~2.5ft under segmental arch,
5'-6" x 9'-0" classical wood portico (Tuscan columns on granite bases,
entablature/cornice, 'TOWN LIBRARY 1905' lettering not modelled), rear
10'-6" x 5'-6" vault extension (now toilet) with rear door, brick chimney.
MATCH confident: top candidate 4a5bd5fc score 129.1, dist 0.0m
point-in-footprint, name 'Etna Library', area 121.8m2, OpenStreetMap; margin
over next (9.2). Outline L: main u -5.82..5.85 x v -7.01..2.68 plus rear vault
strip v 2.68..4.33 on SW half (u -5.82..-0.05, wider than stated vault; ML/OSM
oversize vs stated dims flagged). Front faces SE (v=-7.01, caption 'East
(front)'); portico modelled inside footprint front strip. Anchor = footprint
ring vertex-mean, never NRHP point.
Frame: u NE along front (ANG 47.4deg), v NW depth; front at v=-7.01, rear vault
at v=4.33. Main block u -5.82..5.85 x v -5.35..2.68, portico v -7.01..-5.35.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="97000371"; NAME="Hanover Town Library"; GERS="4a5bd5fc-d2f4-4b09-9e87-7f8bcec02e42"
ANG=47.4; EAVE=4.3; TOTAL=8.6; W=11.67; D=11.34
WALL=[0.48,0.24,0.19,1]; ROOF=[0.36,0.38,0.42,1]; ACCENT=[0.88,0.86,0.80,1]; TEXTURE="brick"
ANCHOR=(-72.2178458,43.694775316666664)
FOOTPRINTS=[
 {'gersId':'4a5bd5fc-d2f4-4b09-9e87-7f8bcec02e42','version':1,'outline':[[-72.2178858,43.6948015],[-72.2179343,43.694763],[-72.21783,43.6946942],[-72.2177325,43.6947714],[-72.2178216,43.6948303],[-72.2178706,43.6947915],[-72.2178858,43.6948015]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000d25048d7f10d52c01adb6b41efd845404ecbb4a2f20d52c045bc75feedd845409d853dedf00d52c046dc52bdebd84540afb14b54ef0d52c01b99ec44eed84540311702caf00d52c08b620333f0d84540a2708797f10d52c0f70489edeed84540d25048d7f10d52c01adb6b41efd84540",-72.2178458,43.694775316666664)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing: main brick block, rear vault extension, portico slab/columns zone
    s.walls(-5.82,5.85,-5.35,2.68,0,EAVE)
    s.roof_hip(-5.82,5.85,-5.35,2.68,EAVE,TOTAL,3.6,over=0.4)
    s.walls(-5.82,-0.90,2.68,4.33,0,3.4)
    s.roof_hip(-5.82,-0.90,2.68,4.33,3.4,5.0,1.4,over=0.25)
    s.box(-1.65,1.65,-7.01,-5.35,3.55,3.95,mat='trim')  # portico entablature
    s.box(-1.65,1.65,-7.01,-5.35,0,0.55,mat='accent')  # granite portico base/deck
    # Openings: paired tall windows (wide mullion) front/sides/rear, center door
    F=((-5.82,-5.35),(5.85,-5.35)); Wd=11.67
    for u in (-3.7,3.7): s.win(F,(u+5.82)/Wd,1.55,1.25,3.85)
    s.win(F,0.5,1.15,0.55,3.15,'door')
    for u in (-1.05,1.05): s.win(F,(u+5.82)/Wd,0.45,1.1,3.0)  # sidelights
    SW=((-5.82,2.68),(-5.82,-5.35)); NE=((5.85,-5.35),(5.85,2.68))
    for t in (0.32,0.72):
        s.win(SW,t,1.55,1.25,3.85); s.win(NE,t,1.55,1.25,3.85)
    R=((5.85,2.68),(-0.90,2.68))
    s.win(R,0.38,1.55,1.25,3.85)  # rear paired window beside vault
    VR=((-5.82,4.33),(-0.90,4.33))
    s.win(VR,0.72,1.0,0.25,2.45,'door'); s.win(VR,0.3,0.6,2.2,2.85)
    # Refinement: granite foundation/lintels, Tuscan portico, chimney, vent
    s.band(-5.82,5.85,-5.35,2.68,0,0.55,mat='accent',off=0.06)
    s.band(-5.82,5.85,-5.35,2.68,1.02,1.18,mat='roof',off=0.04)  # dark belt course
    s.band(-5.82,5.85,-5.35,2.68,4.05,4.30,mat='accent',off=0.09)  # cornice
    for u in (-3.7,3.7):
        s.box(u-0.95,u+0.95,-5.48,-5.35,3.88,4.05,mat='accent')  # granite lintel
        s.box(u-0.95,u+0.95,-5.48,-5.35,1.08,1.23,mat='accent')  # granite sill
    s.column(-1.35,-6.72,0.55,3.55,0.17); s.column(1.35,-6.72,0.55,3.55,0.17)
    s.box(-1.62,-1.08,-6.99,-6.45,0,0.55,mat='accent')  # granite column bases
    s.box(1.08,1.62,-6.99,-6.45,0,0.55,mat='accent')
    s.steps(((-1.65,-7.01),(1.65,-7.01)),0.5,w=2.2,top=0.55,n=3)
    s.chimney(0.0,1.55,6.8,9.35,w=0.75,mat='wall')  # brick chimney, rear slope
    s.win(SW,0.08,0.42,3.25,3.67,'disc')  # round vent, SW rear
    for t in (0.32,0.72): s.win(SW,t,1.1,0.12,0.48)  # basement windows
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m (12ft walls on exposed granite foundation) / total 8.6m from stated 12/10 slate hip pitch over 8.03m modelled depth, photo-checked; vault eave 3.4/ridge 5.0. No Overture height.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
