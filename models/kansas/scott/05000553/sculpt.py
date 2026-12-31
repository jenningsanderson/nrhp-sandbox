#!/usr/bin/env python3
"""Shallow Water School (05000553), 180 Barclay Ave., Shallow Water.
Evidence read/viewed: NPS nomination Section 7 + photos (see README). 1939-42 WPA one-story adobe (stucco-coated) Mission/Spanish Colonial Revival school, L-shaped plan, classrooms around central gymnasium, projecting wood posts and beveled/tapered piers dividing facades into bays, multi-paned steel windows. Main roof flat with parapet, gym gable roof (now composition shingles) with clerestory windows on east/west gable ends, large round stucco chimney at northeast corner, scuppers/downspouts between windows. South front symmetrical five bays, centre entrance with raised scalloped parapet, heavy timber brackets + wood canopy on timber poles, recessed entry (now enclosed, metal/glass doors), flanking bays each four windows (two smaller flanking two larger) between tapered piers with projecting timbers. East/west asymmetrical; 1962 stucco NW addition and 1964 tan-brick west addition, shop/garage NE modified. 11-ft ceilings. B/W Photos PDF viewed: white stucco, long south front, central gym gable, round chimney east.
MATCH: REASSIGNED by name/size/plan convergence, identity_held: chosen named 'Shallow Water Elementary School' GERS score 19.6, dist 153.1 m from NRHP point, area 1685.0 m2. NRHP point appears offset north of the school site (no candidate within 55 m; nearest unnamed 72.7 m2 at 55.9 m is house-scale and rejected). L-shaped 45.5x49.7 m footprint matches nomination L-plan around central gym and continuing school use; likely merged with 1962/1964 additions, so footprint is complex/oversize vs original adobe core. Flagged complex + identity_held for judge/coordinator. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 45.5m at -0.2deg, v depth 49.7m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="05000553"; NAME="Shallow Water School"; GERS="3cd88b18-2f0e-4b77-a259-3d540bc3edde"
ANG=-0.2; EAVE=4.4; TOTAL=8.6; W=45.5; D=49.7  # stage-5 raised gym
WALL=[0.92, 0.89, 0.82, 1]; ROOF=[0.64, 0.59, 0.52, 1]; ACCENT=[0.2, 0.26, 0.25, 1]; TEXTURE="stucco"
ANCHOR=(-100.91222151666666,38.37527466666666)
FOOTPRINTS=[
 {'gersId': '3cd88b18-2f0e-4b77-a259-3d540bc3edde', 'version': 1, 'outline': [[-100.91199, 38.3754824], [-100.9121688, 38.3754817], [-100.9121677, 38.3753089], [-100.9125086, 38.3753075], [-100.9125069, 38.3750327], [-100.9119871, 38.3750348], [-100.91199, 38.3754824]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000dc114e0b5e3a59c09f1caace0f3043409f1b3ff9603a59c08ddfcac80f304340ecfda1f4603a59c0e9b23d1f0a3043406694788a663a59c0c5387f130a304340f5375783663a59c01db74e1201304340ee3724ff5d3a59c0536eec2301304340dc114e0b5e3a59c09f1caace0f304340",-100.91222151666666,38.37527466666666)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (L bars, flat parapet, central gym gable)
    s.walls(-25,20.5,-26.6,3.7,0,4.4)
    s.walls(4.6,20.5,3.7,23,0,4.4)
    s.box(-24.2,19.7,-25.8,2.9,4.3,4.45,mat='roof')  # recessed behind parapet
    s.box(5.4,19.7,4.5,22.2,4.3,4.45,mat='roof')
    s.walls(-11,9,-11,5,4.4,6.3)  # raised central gym
    s.roof_gable(-11,9,-11,5,6.3,8.6,axis='u',over=0.35)
    # Stage 2: openings/features
    S=((-25,-26.6),(20.5,-26.6)); E=((20.5,-26.6),(20.5,23)); Wd=((-25,3.7),(-25,-26.6)); N=((20.5,23),(4.6,23))
    s.win(S,0.5,2.6,0.2,3.4,'door')
    for cu in (-20.45,-11.35,6.85,15.95):  # regular symmetrical five-bay south front
        for du,w in ((-3.0,1.35),(-1.0,1.6),(1.0,1.6),(3.0,1.35)):
            s.win(S,(cu+du+25)/45.5,w,1.1,3.6)
    for t in (0.1,0.22,0.34,0.46,0.6,0.74,0.88): s.win(E,t,1.5,1.2,3.5)
    for t in (0.2,0.42,0.64,0.86): s.win(Wd,t,1.4,1.2,3.5)
    for t in (0.25,0.55,0.85): s.win(N,t,1.3,1.3,3.4)
    for t in (0.3,0.5,0.7):
        s.win(((9,-11),(9,5)),t,1.3,5.0,6.15)
        s.win(((-11,5),(-11,-11)),t,1.3,5.0,6.15)
    # Stage 3: materials/refinement
    s.band(-25,20.5,-26.6,3.7,4.4,4.85,mat='wall',off=0.09)  # white parapet above recessed roof
    s.band(4.6,20.5,3.7,23,4.4,4.85,mat='wall',off=0.09)
    s.band(-25,20.5,-26.6,3.7,4.85,4.95,mat='trim',off=0.12)
    for u in (-24.6,-15.9,-6.8,2.3,11.4,20.1):  # tapered piers at bay boundaries
        s.box(u-0.5,u+0.5,-27.1,-26.5,0,4.85,mat='wall')
    for u in (-15.9,-6.8,2.3,11.4):
        s.column(u,-27.25,0,4.5,r=0.14,mat='accent')  # projecting timbers
    s.box(-5.2,0.7,-26.9,-26.5,4.4,5.7,mat='wall')  # raised scalloped entry parapet
    for u in (-4.4,-2.25,-0.1): s.box(u-0.75,u+0.75,-26.9,-26.5,5.7,6.0,mat='wall')
    s.box(-6.2,1.7,-28.7,-26.5,3.55,3.82,mat='accent')
    for u in (-5.7,-2.25,1.2): s.column(u,-28.4,0,3.55,r=0.16,mat='accent')
    s.cyl(19.2,21.6,0.85,0,8.6,mat='wall',seg=14)
    s.steps(S,0.5,w=3.2,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m from 11-ft ceilings + parapet; total 8.6m gym ridge from photo proportion.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
