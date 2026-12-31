#!/usr/bin/env python3
"""Little Creek Methodist Church (Main St., Little Creek).
Evidence: NPS Text K-1454 + Photos viewed (front/side/detail/datestone). One-story frame ell-shaped Gothic Revival church 1883, weatherboard, gabled asphalt roof, boxed cornice with sawn brackets, slightly projecting square bell tower on main gable facade topped by tapered pyramidal cupola with copper spike+sphere, rose window, Gothic tripartite stained-glass sash, later one-story south wing with bracketed stoop, modern shed at SE juncture, engaged wooden buttresses, brick rear chimney, 1883 datestone, six-tread brick entrance stair.
MATCH: top candidate, exact Overture name, score 84.3, dist 5.7m, area 364m2. Footprint is MERGED: historic nave+wing read as west block (u-15.8..2.6); large east block (u2.2..18.3) is a later hall/addition and is NOT modelled. Anchor unverified.
Frame u at 18 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82002316"; NAME="Little Creek Methodist Church"; GERS="e3f5d77b-2ac0-4707-9de3-d688cce60b00"
ANG=18; EAVE=4.6; TOTAL=13.6
WALL=[0.94, 0.92, 0.87, 1]; ROOF=[0.36, 0.34, 0.33, 1]; ACCENT=[0.18, 0.24, 0.3, 1]; TEXTURE="weatherboard"
ANCHOR=(-75.44667305454546, 39.16385522727273)
FOOTPRINTS=[
 {'gersId': 'e3f5d77b-2ac0-4707-9de3-d688cce60b00', 'version': 2, 'outline': [[-75.4466733, 39.1639207], [-75.4468706, 39.1638744], [-75.4468334, 39.1637791], [-75.4467509, 39.1637984], [-75.4467368, 39.1637625], [-75.4466163, 39.1637907], [-75.4466346, 39.1638378], [-75.4464616, 39.1638784], [-75.446487, 39.1639434], [-75.4466658, 39.1639014], [-75.4466733, 39.1639207]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000c5df9b4b96dc52c097d17e5afb944340cf22258799dc52c068531ad6f9944340acf01deb98dc52c05822abb6f6944340593d169197dc52c08d919158f7944340dc7af25597dc52c0d5e76a2bf69443401397885c95dc52c0c9f1f917f7944340c5104aa995dc52c09f6c14a3f8944340dfbaacd392dc52c0aa42a8f7f9944340b5c5353e93dc52c091b2ea18fc94434078cf262c96dc52c0626298b8fa944340c5df9b4b96dc52c097d17e5afb944340",-75.44667305454546,39.16385522727273)
T,_th=uv_transform(ANG)
def massing(s):
    # Stage 5: tight L-shaped foundation under nave/wing/tower only --
    # no oversize slab spanning the empty SW quadrant of the merged polygon.
    s.box(-15.7,2.5,-3.8,7.2,0,0.45,mat='trim'); s.box(-8.3,2.5,-8.2,-3.6,0,0.45,mat='trim')
    s.box(-17.1,-14.7,0.1,3.3,0,0.45,mat='trim')
    s.walls(-15.6,2.4,-3.7,7.1,0,4.6)  # nave
    s.roof_gable(-15.6,2.4,-3.7,7.1,4.6,8.8,axis="u",over=0.4)
    s.walls(-8.2,2.4,-8.1,-3.7,0,3.9)  # later south wing
    s.roof_gable(-8.2,2.4,-8.1,-3.7,3.9,6.7,axis="u",over=0.35)
    s.walls(0.2,2.4,-3.7,-1.2,0,2.8); s.roof_shed_v(0.2,2.4,-3.7,-1.2,2.8,3.3)  # modern shed, SE juncture
    s.walls(-17.0,-14.8,0.2,3.2,0,8.6)  # projecting square bell tower (stage 5: raised toward ridge)
    s.walls(-16.7,-15.1,0.6,2.8,8.6,10.6)  # cupola / bell stage
    s.pyramid(-15.9,1.7,1.15,1.45,10.6,12.6)  # tapered pyramidal cupola roof
    s.cone(-15.9,1.7,0.09,12.6,13.6,mat='accent')  # copper spike
    s.roof_gable(-17.9,-16.9,0.0,3.4,3.9,4.9,axis="u",over=0.15)  # gabled entrance hood (photo)

def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="gothic": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((-17.0,0.2),(-17.0,3.2),[0.5],1.5,0.55,3.5)  # main Gothic door + fanlight
    W((-17.0,0.2),(-17.0,3.2),[0.5],1.05,5.4,6.6,"disc")  # rose window
    W((-15.6,-3.7),(-15.6,0.2),[0.5],0.95,1.1,3.9); W((-15.6,3.2),(-15.6,7.1),[0.5],0.95,1.1,3.9)  # facade lancets flanking tower
    W((-13.0,7.1),(1.0,7.1),[0.14,0.38,0.62,0.86],1.0,1.1,3.9)  # north nave lancets (photo side)
    W((-15.0,-3.7),(-8.6,-3.7),[0.3,0.7],1.0,1.1,3.9)  # south nave west of wing
    W((-7.6,-8.1),(1.8,-8.1),[0.2,0.55,0.85],1.0,1.0,3.4)  # south wing lancets
    W((-8.2,-8.1),(-8.2,-3.7),[0.5],1.2,0.4,3.0)  # wing door, west gable
    W((2.4,-3.7),(2.4,7.1),[0.3,0.65],1.0,1.1,3.9)  # rear lancets, inferred rhythm
    W((-16.7,0.6),(-16.7,2.8),[0.5],0.9,8.95,10.35,"arch"); W((-16.7,2.8),(-15.1,2.8),[0.5],0.9,8.95,10.35,"arch"); W((-15.1,0.6),(-16.7,0.6),[0.5],0.9,8.95,10.35,"arch")  # cupola openings

def refine(s):
    s.band(-15.6,2.4,-3.7,7.1,4.35,4.6,mat='trim',off=0.1)  # boxed cornice
    s.brackets(((-15.6,7.1),(2.4,7.1)),4.35,n=12); s.brackets(((-15.6,-3.7),(-8.2,-3.7)),4.35,n=5)
    for u,v in ((-15.6,-3.7),(-15.6,7.1),(2.4,7.1),(-8.2,-8.1)):  # engaged wooden buttresses
        s.box(u-0.32,u+0.32,v-0.32,v+0.32,0,3.4,mat='wall')
    s.box(-17.25,-16.95,-0.15,0.35,0,3.6,mat='wall'); s.box(-17.25,-16.95,3.05,3.55,0,3.6,mat='wall')  # buttress pair flanking entrance
    s.steps(((-17.0,0.2),(-17.0,3.2)),0.5,w=2.2,top=0.55,n=4)  # brick entrance stair
    s.chimney(1.8,5.6,4.4,9.2,w=0.5,mat='accent')  # original rear brick chimney
    s.cyl(-15.9,1.7,0.2,13.0,13.45,mat='accent')  # copper sphere on spike
    s.roof_shed_u(-9.3,-8.2,-6.6,-5.2,3.35,3.05,over=0.12)  # wing stoop shed roof
    s.column(-9.15,-6.45,0.3,3.1,0.07); s.column(-9.15,-5.35,0.3,3.1,0.07)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage 5: tight L foundation (merged east hall excluded), tower/cupola raised, spike to 13.6 m, from Photos proportions.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
