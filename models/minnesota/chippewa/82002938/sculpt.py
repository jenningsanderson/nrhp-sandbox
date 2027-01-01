#!/usr/bin/env python3
"""Montevideo Carnegie Library (82002938), 125 N. 3rd St., Montevideo.
Evidence: 1906 Montevideo Carnegie Library: essentially square 30x32 ft frame structure with pressed-brick veneer and Bedford stone trim, one story on high basement, low hipped asphalt-shingle roof, central entry in pedimented portico with paired Ionic columns on high brick plinths, garland-and-swag tympanum with dentils, double door with brick quoins and semicircular arch, brick quoins at all corners, symmetrical Neo-Classical east facade. Section 7 read; Photos PDF viewed (east facade).
MATCH: Assumptive match: candidate 1, dist 22.4 m west of NRHP point on N 3rd St, score 17.6, area 197.4 m2. Address alignment (125 N 3rd, between Budd 219 to the north and lower numbers south) favours this middle footprint over the smaller northern candidate (107 m2, closer to documented 30x32 ft) and L-shaped southern candidate; footprint is about twice documented area, likely including later addition/merged rear volume. Identity_held and footprint-too-big flagged.
Frame: u width 12.8 m at -90 deg, v depth 15.2 m, front facade at +v; bounds U0..U1/V0..V1 are projected footprint extents about the anchor.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82002938"; NAME="Montevideo Carnegie Library"; GERS="5f5de005-cc19-4fba-a84d-a528b184a71c"
ANG=-90; EAVE=5.6; TOTAL=8.0
U0=-6.4; U1=6.4; V0=-7.6; V1=7.6; CU=(U0+U1)/2; CV=(V0+V1)/2
WALL=[0.56, 0.34, 0.28, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.84, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-95.723429, 44.946479)
FOOTPRINTS=[
 {'gersId': '5f5de005-cc19-4fba-a84d-a528b184a71c', 'version': 3, 'outline': [[-95.723526, 44.946537], [-95.723526, 44.946421], [-95.723332, 44.946421], [-95.723332, 44.946537], [-95.723526, 44.946537]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000091f3fe3f4eee57c01bbad91f2879464091f3fe3f4eee57c0b29fc552247946409e094d124bee57c0b29fc552247946409e094d124bee57c01bbad91f2879464091f3fe3f4eee57c01bbad91f28794640",-95.723429,44.946479)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,3.0,over=0.4)
 
    # Stage 2: openings/features
    s.win(F,0.5,1.6,1.15,3.9,'door')
    for t in (0.18,0.82):
        s.win(F,t,1.25,1.9,4.7)
    for seg in (Lf,Rt):
        for t in (0.24,0.5,0.76):
            s.win(seg,t,1.15,1.9,4.7)
    for t in (0.3,0.55,0.8):
        s.win(Bk,t,1.1,2.0,4.6)
    for t in (0.18,0.5,0.82):
        s.win(F,t,0.9,0.35,1.15)  # high-basement windows
 
    # Stage 3: materials/refinement
    s.box(CU-3.0,CU+3.0,V1,V1+2.4,0.9,1.2,mat='trim')  # portico deck/plinth
    for u in (CU-2.5,CU-1.7,CU+1.7,CU+2.5):
        s.column(u,V1+2.05,1.2,5.15,0.17)  # paired Ionic columns
    s.box(CU-3.25,CU+3.25,V1-0.1,V1+2.55,5.15,5.65,mat='trim')  # entablature with dentils
    s.pyramid(CU,V1+1.2,3.35,1.4,5.65,6.9,mat='trim')  # pediment, garland tympanum not modelled in relief
    for u,v in ((U0,V0),(U0,V1),(U1,V0),(U1,V1)):
        s.box(u-0.35,u+0.35,v-0.35,v+0.35,0,EAVE,mat='accent')  # brick corner quoins
    s.band(U0,U1,V0,V1,1.15,1.45,mat='trim',off=0.09)  # Bedford stone water table
    s.steps(F,0.5,w=2.8,top=1.0,n=5)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6 m over high basement / low hip total 8.0 m from photo proportion.",photo_credit="NRHP nomination Photos PDF / Section 7 (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
