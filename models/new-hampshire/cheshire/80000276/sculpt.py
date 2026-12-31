#!/usr/bin/env python3
"""New Hampshire Conservatory of Music and the Arts (80000276), Central Sq., Winchester. Evidence: NPS nomination Text Section 7 + Photos PDF viewed. 1912 Colonial Revival red brick on concrete foundation, 75ft8in long x 38ft8in wide, auditorium with balcony/stage, steeple 76ft high with 1000lb bell and four-face town clock; front facade four pilasters with Scamozzi capitals supporting pediment with modillions; stained-glass windows, six large windows either side of platform, two either side of gallery. Photo p1 viewed (clock tower/pediment, lower part truncated in extraction). MATCH: ASSUMPTIVE identity_held: nearest candidate score 31.6 dist 8.4m, OSM 'Center Church' class church, 243.9m2, 20.6x12.2m vs nomination 23.1x11.8m - size/orientation/Central Sq convergence; no other candidate within 25m except unnamed ML north rejected. Front/tower end inferred NW. Anchor=footprint ring vertex-mean, never NRHP point. Frame u at -26.7deg. No procedural generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="80000276"; NAME="New Hampshire Conservatory of Music and the Arts"; GERS="0bbf7240-d1f8-42ab-81d3-add96dd1eabc"
ANG=-26.7; EAVE=8.0; TOTAL=23.2
WALL=[0.58, 0.26, 0.2, 1]; ROOF=[0.3, 0.3, 0.33, 1]; ACCENT=[0.2, 0.26, 0.34, 1]; TEXTURE="brick"
ANCHOR=(-72.382517925,42.773244525)
FOOTPRINTS=[{'gersId': '0bbf7240-d1f8-42ab-81d3-add96dd1eabc', 'version': 2, 'outline': [[-72.3823723, 42.7732512], [-72.3825958, 42.7733351], [-72.3826635, 42.7732378], [-72.3824401, 42.773154], [-72.3823723, 42.7732512]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005dd9aac9781852c0dfcb33e5f9624540912518737c1852c0a8ac01a5fc624540de770c8f7d1852c0f783cb74f9624540748b0ae6791852c0c362d4b5f66245405dd9aac9781852c0dfcb33e5f9624540",-72.382517925,42.773244525)
T,_th=uv_transform(ANG)

def massing():
    s=UVSculptor(PTS,T,_th)
    s.walls(-10.2,10.2,-6.0,6.0,0,EAVE)  # auditorium block, pediment front at -u (NW)
    s.roof_gable(-10.2,10.2,-6.0,6.0,EAVE,12.0,axis='u',over=0.4)
    s.walls(-10.2,-6.6,-2.3,2.3,0,13.2)  # tower base rising through front roof
    return s
def openings(s):
    F=((-10.2,6.0),(-10.2,-6.0)); Bk=((10.2,-6.0),(10.2,6.0))
    Lf=((-10.2,-6.0),(10.2,-6.0)); Rt=((10.2,6.0),(-10.2,6.0))
    s.win(F,0.5,1.8,0.3,3.3,'door')
    for t in (0.18,0.82): s.win(F,t,1.15,1.6,5.2,'arch')
    s.win(F,0.5,1.3,5.6,8.6,'arch')
    for seg in (Lf,Rt):
        for t in (0.16,0.30,0.44,0.58,0.72,0.86): s.win(seg,t,1.25,2.0,6.4,'arch')
    for t in (0.3,0.7): s.win(Bk,t,1.15,2.2,5.8,'arch')
def refinement(s):
    s.band(-10.2,10.2,-6.0,6.0,0,0.8,mat='trim',off=0.08)  # concrete foundation
    s.band(-10.2,10.2,-6.0,6.0,7.55,8.0,mat='trim',off=0.11)
    for v in (-5.4,-1.9,1.9,5.4): s.box(-10.48,-10.18,v-0.30,v+0.30,0.8,8.0,mat='trim')  # pilasters
    s.brackets(((-10.55,6.0),(-10.55,-6.0)),8.35,n=14)  # modillions
    # steeple: clock stage, louvered belfry, spire to 76ft
    s.box(-10.1,-6.7,-1.7,1.7,13.2,13.65,mat='trim')
    s.walls(-9.7,-7.1,-1.3,1.3,13.65,16.8,mat='trim')  # slender clock stage (2.6m vs 3.0m)
    for seg in (((-9.7,1.3),(-9.7,-1.3)),((-7.1,-1.3),(-7.1,1.3)),((-9.7,-1.3),(-7.1,-1.3)),((-7.1,1.3),(-9.7,1.3))):
        s.win(seg,0.5,1.0,14.3,15.7,'disc')  # clock faces
    s.box(-9.9,-6.9,-1.5,1.5,16.8,17.2,mat='trim')
    s.walls(-9.45,-7.35,-1.05,1.05,17.2,19.9,mat='trim')  # narrow louvered belfry
    for seg in (((-9.45,1.05),(-9.45,-1.05)),((-7.35,-1.05),(-7.35,1.05)),((-9.45,-1.05),(-7.35,-1.05)),((-7.35,1.05),(-9.45,1.05))):
        s.win(seg,0.5,0.8,17.65,19.55,'arch')
    s.pyramid(-8.4,0,1.15,1.15,19.9,TOTAL,mat='roof')  # tall narrow spire to 76ft
    s.box(-11.5,-10.2,-3.3,3.3,0,0.35,mat='trim')  # wide entry platform in photo
    s.steps(((-11.5,3.3),(-11.5,-3.3)),0.5,w=3.6,top=0.35,n=3)

def build():
    s=massing(); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 23.2m from nomination form/dimensions + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
