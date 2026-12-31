#!/usr/bin/env python3
"""Elkins, John, Farmstead (96000955), 156 Beach Plain Rd., Danville.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-rockingham-10).
L-shaped connected farm: late-18c 5x2-bay 2.5-story center-chimney Federal house, clapboard, low gable asphalt, granite foundation, center entry transom, tall 9/6 sash, attic gable window pairs, west hip-roof porch; long 2-story 6-bay wing from NW corner, 2 facade doors, 6/6 sash, stove chimney; massive 2.5-story 1870s barn lateral, two large transomed barn doors symmetrical facade, clapboard, cornice/returns, small ventilator; carriage shed at right angle forming dooryard. Photos 1 front and 3 rear viewed.
MATCH (assumptive identity_held): Top candidate score 30.7, dist 9.3m, 592.4m2 merged L-shaped connected complex 53m in frame; nearest <=25m with size/form convergence to house+wing+barn+carriage shed, assumptive flagged. REJECTED 147402eb 171.6m2 south separate building. Whole farmstead modelled as footprint is the connected complex.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 10deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="96000955"; NAME="Elkins, John, Farmstead"; GERS="96727327-0841-46cf-8f51-69a11a738a53"
ANG=10; EAVE=5.6; TOTAL=8.2
WALL=[0.93, 0.91, 0.85, 1]; ROOF=[0.24, 0.24, 0.26, 1]; ACCENT=[0.2, 0.24, 0.28, 1]; TEXTURE="clapboard"
ANCHOR=(-71.10138144705883,42.94432312352941)
FOOTPRINTS=[
 {'gersId': '96727327-0841-46cf-8f51-69a11a738a53', 'version': 4, 'outline': [[-71.1013848, 42.9443635], [-71.1013901, 42.944432], [-71.1016508, 42.9444214], [-71.1016419, 42.9443048], [-71.1016833, 42.9443031], [-71.1016724, 42.9441594], [-71.1016149, 42.9441617], [-71.1016253, 42.9442987], [-71.1011962, 42.9443163], [-71.1011912, 42.9442517], [-71.1010442, 42.9442577], [-71.1010509, 42.9443458], [-71.1011926, 42.94434], [-71.1011975, 42.9444046], [-71.1012831, 42.9444011], [-71.1012806, 42.9443678], [-71.1013848, 42.9443635]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000f013ac167dc651c09f0436e7e0784540d8e8e62c7dc651c0dfa5d425e37845402f675b7281c651c03f52e9cce2784540d019074d81c651c058baccfade7845402903acfa81c651c076018aecde784540f939f4cc81c651c0019b1837da7845405312c8db80c651c061d1634ada7845408efc660781c651c0e113a1c7de784540b05ea0ff79c651c034ca445bdf78454027a9a7ea79c651c0a1585d3ddd784540d59c178277c651c0833fb26fdd784540cfae319e77c651c0b78ebb52e078454039e686f079c651c0fe261422e0784540f73b14057ac651c09298fb3fe2784540cd881c6c7bc651c039679f22e2784540082ea0617bc651c09f32480be1784540f013ac167dc651c09f0436e7e0784540",-71.10138144705883,42.94432312352941)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(14.5,26.8,-11.5,-1.0,0,EAVE); s.roof_gable(14.5,26.8,-11.5,-1.0,EAVE,TOTAL,axis='u',over=0.3)  # house
    # stage-5: open west porch -- hip roof on posts, no solid walls
    s.box(12.7,14.5,-10.1,-1.9,0,0.35,mat='trim')  # porch deck
    s.roof_hip(12.7,14.5,-10.1,-1.9,3.6,4.5,0.7,over=0.25)
    s.walls(0,14.5,-3.2,6.8,0,5.2); s.roof_gable(0,14.5,-3.2,6.8,5.2,7.6,axis='u',over=0.3)  # wing
    s.walls(-20,0,0.8,14.2,0,6.4); s.roof_gable(-20,0,0.8,14.2,6.4,10.0,axis='u',over=0.35)  # barn
    # stage-5: carriage shed overlaps barn corner so L dooryard connects
    s.walls(-26,-19,-13.5,3.5,0,3.8); s.roof_gable(-26,-19,-13.5,3.5,3.8,5.6,axis='v',over=0.3)
    s.chimney(20.6,-6.25,7.0,9.3,w=1.0,mat='accent'); s.chimney(7.0,1.8,6.5,8.5,w=0.8,mat='accent')
    s.box(-11.0,-9.0,6.6,8.4,9.2,10.1,mat='trim'); s.pyramid(-10,7.5,1.15,1.05,10.1,10.9)  # barn ventilator

    F=((14.5,-11.5),(26.8,-11.5))
    for u in (16.2,18.4,22.8,25.0):
        s.win(F,(u-14.5)/12.3,0.95,1.1,3.5); s.win(F,(u-14.5)/12.3,0.95,3.9,5.45)
    s.win(F,(20.6-14.5)/12.3,1.15,0.3,3.0,'door'); s.win(F,(20.6-14.5)/12.3,0.95,3.9,5.45)
    for u in (14.5,26.8):
        seg=((u,-11.5),(u,-1.0))
        for t in (0.38,0.62): s.win(seg,t,0.65,6.2,7.4)
        for t in (0.25,0.75): s.win(seg,t,0.9,1.1,3.4); s.win(seg,t,0.9,3.9,5.4)
    W=((0,-3.2),(14.5,-3.2))
    for u in (1.6,3.9,6.2,8.5,10.8,13.1):  # documented 6-bay wing rhythm
        s.win(W,u/14.5,0.9,3.7,5.0)
        if u in (6.2,10.8): s.win(W,u/14.5,1.05,0.25,2.8,'door')  # 2 facade doors in bay rhythm
        else: s.win(W,u/14.5,0.9,1.1,3.3)
    Bn=((-20,0.8),(0,0.8))
    for u in (-14.5,-5.5): s.win(Bn,(u+20)/20,2.7,0.1,3.7,'door')
    for u in (-18,-10,-2):
        s.win(Bn,(u+20)/20,0.75,1.6,2.5); s.win(Bn,(u+20)/20,0.9,4.4,5.9)
    s.win(((-26,-13.5),(-19,-13.5)),0.5,2.9,0.1,3.3,'door')
    for a,b,v in ((14.5,26.8,-1.0),(0,14.5,6.8),(-20,0,14.2)):
        seg=((b,v),(a,v)); n=int((b-a)//3)
        for i in range(n): s.win(seg,(i+0.5)/n,0.9,1.3,3.4); s.win(seg,(i+0.5)/n,0.9,4.0,5.4)

    s.band(14.5,26.8,-11.5,-1.0,0,0.6,mat='trim',off=0.08)
    s.band(-20,0,0.8,14.2,6.05,6.45,mat='trim',off=0.12)
    for u in (16.2,18.4,20.6,22.8,25.0):
        for z0,z1 in ((1.1,3.5),(3.9,5.45)):  # shutters both floors
            if u==20.6 and z0<2: continue
            for du in (-0.75,0.75): s.box(u+du-0.18,u+du+0.18,-11.72,-11.5,z0,z1,mat='accent')
    for v in (-9.8,-7.6,-5.4,-3.2,-2.1): s.column(12.95,v,0.35,3.6,0.11)  # porch square posts
    s.rail(((12.9,-10.0),(12.9,-2.0)),0.35,1.15,n=12)
    s.steps(((14.5,-11.5),(26.8,-11.5)),(20.6-14.5)/12.3,w=1.8,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.2m from nomination form, documented dimensions and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
