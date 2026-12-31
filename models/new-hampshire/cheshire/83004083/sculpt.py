#!/usr/bin/env python3
"""Strongman, William, House (83004083), Old County Rd. Dublin.
Evidence read/viewed: NPS nomination Text (Dublin MRA inventory description/history) + Photos PDF viewed in cache-cheshire-8. William Strongman/Wyman House: 2-1/2-story white clapboard house facing Old County Rd, main section 1899 Colonial Revival reminiscent of 17th-century late-medieval house, tall proportions, paired multi-pane windows; 1-1/2-story late-18th-century ell to rear (north) with steeper roofline and extended shed dormers; large 2-story suspension barn/carpenter shop north not modelled. Photos: front facing north view of tall main block, side view facing east showing main right + ell centre + barn left.
MATCH: ASSUMPTIVE identity_held: nearest fc488146 262.9m2 dist26.8m score13.2, next 229m rejected; outline stepped south main block + narrower north ell converges exactly with main+rear ell plan. Just over 25m, isolation + form convergence. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, front facade at -v unless noted in build comments.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004083"; NAME='Strongman, William, House'; GERS="fc488146-fb86-4331-b3a8-6e0fb9256ad2"
ANG=0; EAVE=6.4; TOTAL=9.4
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.35, 0.33, 0.31, 1]; TEXTURE="clapboard"
ANCHOR=(-72.0387177,42.9054900)
FOOTPRINTS=[
 {'gersId': 'fc488146-fb86-4331-b3a8-6e0fb9256ad2', 'version': 4, 'outline': [[-72.0388139, 42.9054333], [-72.0388138, 42.9053579], [-72.038626, 42.905358], [-72.0386262, 42.9054845], [-72.0386625, 42.9054844], [-72.0386626, 42.9055512], [-72.0387028, 42.9055512], [-72.0387029, 42.9056082], [-72.0387658, 42.9056082], [-72.0387657, 42.9055052], [-72.038735, 42.9055052], [-72.0387349, 42.9054333], [-72.0388139, 42.9054333]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000055c84bed7b0252c0cc1a063de57345408b68e0ec7b0252c06ed685c4e27345409eb12fd9780252c003965cc5e2734540337106da780252c0784485eae673454039454772790252c0e384aee9e673454003a5b272790252c0416d0a1ae9734540df104f1b7a0252c0416d0a1ae9734540aa70ba1b7a0252c0a6fe30f8ea73454002cd8c237b0252c0a6fe30f8ea734540386d21237b0252c0d12d2a98e77345407a8d5da27a0252c0d12d2a98e7734540af2df2a17a0252c0cc1a063de573454055c84bed7b0252c0cc1a063de5734540",-72.0387177,42.9054900)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.5,6.5,-10.5,2,0,6.4)
    s.roof_gable(-7.5,6.5,-10.5,2,6.4,9.4,axis='u')
    s.walls(-4,4,2,16.5,0,3.6)
    s.roof_gable(-4,4,2,16.5,3.6,6.9,axis='v')
    F=((-7.5,-10.5),(6.5,-10.5))
    # Stage 5: paired multi-pane window groups flanking door (was invented regular 5-bay)
    for u in (-5.5,-4.6,-3.2,-2.3,1.4,2.3,4.2,5.1):
        s.win(F,(u+7.5)/14,0.72,1.0,3.1); s.win(F,(u+7.5)/14,0.72,4.2,6.0)
    s.win(F,(-0.8+7.5)/14,1.1,0.15,2.9,'door')
    s.win(F,(-0.8+7.5)/14,0.9,4.2,6.0)
    for t in (0.25,0.55,0.85): s.win(((-7.5,2),(-7.5,-10.5)),t,0.9,1.0,3.0); s.win(((6.5,-10.5),(6.5,2)),t,0.9,4.2,6.0)
    for v in (5,9,13): s.win(((-4,2),(-4,16.5)),(v-2)/14.5,0.85,0.9,2.7); s.win(((4,16.5),(4,2)),(16.5-v)/14.5,0.85,0.9,2.7)
    s.chimney(-6.8,-4,7.8,10.0,w=0.9,mat='trim')
    s.band(-7.5,6.5,-10.5,2,0,0.55,mat='accent',off=0.05)
    # Stage 5: glazed, shed-capped extended dormers on both ell slopes (were blank boxes)
    for v in (6,11):
        s.box(-4.9,-4.0,v-1.6,v+1.6,3.55,4.6,mat='wall')
        s.roof_shed_u(-5.1,-3.85,v-1.7,v+1.7,4.55,5.05,over=0.05)
        for vv in (v-0.8,v+0.8): s.win(((-4.9,v-1.6),(-4.9,v+1.6)),(vv-(v-1.6))/3.2,0.7,3.75,4.5)
        s.box(4.0,4.9,v-1.6,v+1.6,3.55,4.6,mat='wall')
        s.roof_shed_u(3.85,5.1,v-1.7,v+1.7,5.05,4.55,over=0.05)
        for vv in (v-0.8,v+0.8): s.win(((4.9,v+1.6),(4.9,v-1.6)),((v+1.6)-vv)/3.2,0.7,3.75,4.5)
    # Stage 5: open pergola west (was solid slab)
    for v in (-7.6,-5.0,-2.4): s.column(-10.2,v,0,2.9,0.1,mat='trim')
    s.box(-10.35,-10.05,-8,-2,2.9,3.08,mat='trim')  # outer beam
    for i in range(7):
        v=-7.8+i*0.93; s.box(-10.55,-7.4,v-0.07,v+0.07,3.08,3.22,mat='trim')  # open rafters to house wall
    s.steps(((-7.5,-10.5),(6.5,-10.5)),(-0.8+7.5)/14,w=1.9,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.4m from nomination storeys + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
