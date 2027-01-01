#!/usr/bin/env python3
"""Teien Central School (100012386), 1395 160th Avenue, Teien Township.
Evidence: 1904 large wood-framed two-story Georgian Revival school, 32'8 in N-S x 26'8 in E-W, nearly square massing except projecting east bay holding entrance hall/stair tower; truncated hipped roofs (brown asphalt shingles, metal low-slope flats), entrance bay truncated hip just below classroom roof, small gabled portico on east facade of projecting bay (brackets, 4x4 columns, decorative shingles in pediment), gable dormer on north roof slope (south dormer removed), concrete foundation, wood lap siding under partial vinyl (white), 1/1 double-hung windows: east first floor four (two small flanking portico, two on main mass), stair tower second floor three, classroom east second floor one, south three+three, west four+four, north historically windowless; five-panel white entry door; bell/cupola removed to ground NE corner (not modelled on roof), brick chimney removed. NPS PDFs not digitized (placeholder); evidence from MN SHPO nomination PDF (Section 7 + Figure 15 photo viewed).
MATCH: Chosen candidate 0: score 31.2 (below 34), dist 8.8 m (nearest, <=25 m), area 117.9 m2. Footprint 8.4 m E-W main block + 2.9 m east projecting bay x 11.6 m N-S matches documented 26'8 in E-W main + east entrance bay and ~32'8 in N-S; rural intersection of 160th Ave/County Rd 7 and 140th St per nomination. Identity confident by exact plan form despite score<34; flag identity_held per brief rule. Next candidate 92 m away rejected.
Anchor = footprint ring vertex-mean (-97.10620567, 48.60182495), never NRHP point [-97.10631655099996, 48.60169466600007].
Frame angle 0 deg. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="100012386"; NAME="Teien Central School"; GERS="e2531191-e96e-4dd5-85ee-3c3e9f60c6a3"
ANG=0; EAVE=6.5; TOTAL=9.2
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.45, 0.32, 0.24, 1]; ACCENT=[0.25, 0.23, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-97.10620567,48.60182495)
FOOTPRINTS=[
 {'gersId': 'e2531191-e96e-4dd5-85ee-3c3e9f60c6a3', 'version': 1, 'outline': [[-97.1063009, 48.6018782], [-97.1063009, 48.6017735], [-97.1061869, 48.6017735], [-97.1061869, 48.601793], [-97.106148, 48.601793], [-97.106148, 48.6018551], [-97.1061869, 48.6018551], [-97.1061869, 48.6018782], [-97.1063009, 48.6018782]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000043424aa2cd4658c0729648580a4d484043424aa2cd4658c0bb0cffe9064d4840dfb023c4cb4658c0bb0cffe9064d4840dfb023c4cb4658c01afb928d074d48404b22fb20cb4658c01afb928d074d48404b22fb20cb4658c025b78196094d4840dfb023c4cb4658c025b78196094d4840dfb023c4cb4658c0729648580a4d484043424aa2cd4658c0729648580a4d4840",-97.10620567,48.60182495)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-7.01,1.38,-5.69,5.89,0,6.5)  # main classroom block
    s.roof_hip(-7.01,1.38,-5.69,5.89,6.5,9.2,2.6,over=0.35)  # truncated hip
    s.walls(1.38,4.25,-3.53,3.33,0,6.5)  # east entrance/stair-tower bay
    s.roof_hip(1.38,4.25,-3.53,3.33,6.5,8.7,1.6,over=0.3)  # bay hip just below main roof
    # Stage 2 openings

    E=((4.25,-3.53),(4.25,3.33))
    s.win(E,0.5,1.15,0.15,2.6,'door')  # five-panel entry door
    s.win(E,0.22,0.75,1.2,2.7); s.win(E,0.78,0.75,1.2,2.7)  # small windows flanking portico
    for t in (0.18,0.5,0.82):
        s.win(E,t,0.9,3.9,5.9)  # stair-tower second floor
    EM=((1.38,-5.69),(1.38,-3.53)); EM2=((1.38,3.33),(1.38,5.89))
    s.win(EM,0.5,0.9,1.2,3.0); s.win(EM2,0.5,0.9,1.2,3.0)  # main-mass east first floor
    s.win(EM2,0.5,0.9,3.9,5.9)  # classroom east second floor (one)
    S=((1.38,-5.69),(-7.01,-5.69))
    for t in (0.2,0.5,0.8):
        s.win(S,t,0.95,1.2,3.0); s.win(S,t,0.95,3.9,5.9)  # south 3+3
    W=((-7.01,5.89),(-7.01,-5.69))
    for t in (0.14,0.38,0.62,0.86):
        s.win(W,t,0.95,1.2,3.0); s.win(W,t,0.95,3.9,5.9)  # west 4+4
    # north elevation historically windowless: no openings
    # Stage 3 refinement

    s.box(4.25,5.55,-1.15,1.15,2.95,3.2,mat='trim')  # portico slab
    s.roof_gable(4.15,5.65,-1.25,1.25,3.2,4.15,axis='u',over=0.12)  # gabled portico
    s.column(5.35,-0.95,0,2.95,0.09); s.column(5.35,0.95,0,2.95,0.09)  # 4x4 portico columns
    s.dormer(-2.8,4.6,'N',6.9,w=1.2,h=1.5,depth=1.4)  # north gable dormer
    s.band(-7.01,1.38,-5.69,5.89,0.0,0.45,mat='accent',off=0.05)  # concrete foundation, main block
    s.band(1.38,4.25,-3.53,3.33,0.0,0.45,mat='accent',off=0.05)  # foundation, entrance bay
    s.steps(((4.9,-1),(4.9,1)),0.5,w=1.8,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.5m/total 9.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF" if "100012386"!="100012386" else "MN SHPO nomination (NPS PDFs not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
