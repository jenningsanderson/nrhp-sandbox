#!/usr/bin/env python3
"""Master Mechanic's House (86002152), 333 S. Willard St., Cottonwood.
Evidence: Master Mechanic's House, Craftsman Bungalow 1.5 stories 40x45ft, brick, gabled hip roof rolled asphalt, shed dormer with lights/vent, exposed rafters/brackets, 2/2+1/1 wood windows, off-center entry + second entry, recessed open porch brick piers, one exposed + one internal chimney. Front photo viewed.
MATCH: score34.4 dist5.6m, 208.5m2 irregular. identity confident-ish: score34.4 dist5.6m margin5.8; irregular footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.1deg from east, explicit modelled-wall ranges in build(); openings on those walls.
No procedural generator; dimensions/features hand-specified from nomination+photos."""
import math, sys
from pathlib import Path
REF="86002152"; NAME="Master Mechanic's House"; GERS="45d58098-f6d1-4eb2-a6d6-5125b1d1b3ed"
ANG=0.1; EAVE=4.4; TOTAL=7.6
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.34, 0.3, 0.28, 1]; ACCENT=[0.9, 0.84, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-112.02664361,34.73335222)
FOOTPRINTS=[{'gersId': '45d58098-f6d1-4eb2-a6d6-5125b1d1b3ed', 'version': 2, 'outline': [[-112.0266083, 34.7334034], [-112.0267162, 34.7334033], [-112.0267161, 34.7333541], [-112.0266849, 34.7333541], [-112.0266877, 34.7333119], [-112.0267047, 34.7333119], [-112.0267047, 34.7332814], [-112.0265202, 34.7332816], [-112.0265203, 34.7333847], [-112.0266083, 34.7333846], [-112.0266083, 34.7334034]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000057934cf3b3015cc03ae3a029e05d41407f51ddb7b5015cc0a523ca28e05d4140b5f171b7b5015cc09af1118cde5d414003339534b5015cc09af1118cde5d414026ad5340b5015cc04122122add5d41409149a187b5015cc04122122add5d41409149a187b5015cc0efe1372adc5d4140bcebc781b2015cc01861e52bdc5d4140874b3382b2015cc082f1c28cdf5d414057934cf3b3015cc0ed31ec8bdf5d414057934cf3b3015cc03ae3a029e05d4140",-112.02664361,34.73335222)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W_(seg,t,w,h0,h1,kind="rect"): s.win(seg,t,w,h0,h1,kind)
    # Stage 5 fix: wide shed dormer (not triangular gable) with four lights + vent.
    s.walls(-5.6,11.3,-7.8,3.6,0,EAVE); s.roof_hip(-5.6,11.3,-7.8,3.6,EAVE,7.6,inset=3.4,over=0.45)
    s.walls(-6.6,3.2,0.2,5.7,0,EAVE); s.roof_hip(-6.6,3.2,0.2,5.7,EAVE,6.9,inset=2.4,over=0.4)
    # explicit shed dormer on south slope
    s.walls(-1.5,5.5,-7.9,-4.0,4.55,6.4,sides="ESW")
    s.roof_shed_v(-1.5,5.5,-7.9,-4.0,6.55,7.15,over=0.28)
    s.box(-1.65,5.65,-8.15,-7.85,6.35,6.6,mat='trim')
    D=((-1.5,-7.9),(5.5,-7.9))
    for t in (0.16,0.38,0.62,0.84): W_(D,t,0.95,5.0,6.15)
    W_(D,0.5,0.55,6.12,6.42,'disc')  # dormer vent
    s.box(5.0,10.0,-9.4,-7.8,0,0.4,mat='trim'); s.roof_hip(5.0,10.0,-9.4,-7.8,3.3,4.1,inset=0.8,over=0.25)
    for u in (5.4,7.5,9.6): s.box(u-0.3,u+0.3,-9.3,-8.7,0.4,3.3,mat='wall')
    S=((11.3,-7.8),(-5.6,-7.8)); N=((-6.6,5.7),(3.2,5.7)); E=((11.3,-7.8),(11.3,3.6)); Wd=((-6.6,5.7),(-6.6,0.2))
    W_(S,0.28,1.25,0.4,2.9,'door'); W_(S,0.62,1.1,0.4,2.8,'door')
    for t in (0.12,0.45,0.85): W_(S,t,1.05,1.1,3.0)
    for t in (0.25,0.55,0.85): W_(N,t,1.05,1.1,3.0); W_(E,t,1.05,1.1,3.0)
    W_(Wd,0.5,1.0,1.1,3.0)
    s.chimney(8.5,-2.0,6.2,8.6,0.8,mat='accent'); s.chimney(-2.0,2.5,5.8,8.0,0.8,mat='accent')
    s.brackets(S,4.35,n=12); s.brackets(N,4.35,n=8)
    s.rail(((5.0,-9.4),(10.0,-9.4)),0.4,1.25,n=9); s.steps(S,0.28,w=2.0,top=0.4,n=2)
    s.band(-5.6,11.3,-7.8,3.6,0,0.55,mat='accent',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 7.6m from nomination storeys/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
