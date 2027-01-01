#!/usr/bin/env python3
"""Devils Kitchen Picnic Shelter (94000309), Colorado National Monument, Grand Junction, Colorado.
Evidence: Section 7 + Photo 1 viewed: Devils Kitchen picnic shelter one-story irregular native red sandstone cedar shake roof CCC NPS Rustic, open shelter bays massive stone fireplace/chimney terrace.
MATCH: score36 dist4m margin36; 204m2 shelter+terrace.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -85.2deg, W=23.7m D=17.9m centred CU=-2.27 CV=-2.44 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="94000309"; NAME='Devils Kitchen Picnic Shelter'; GERS="a23febde-5bfa-43ca-b6e9-3435b09a8f82"
ANG=-85.2; EAVE=3.4; TOTAL=5.6; W=23.7; D=17.9; CU=-2.27; CV=-2.44
WALL=[0.72, 0.54, 0.42, 1]; ROOF=[0.52, 0.46, 0.4, 1]; ACCENT=[0.7, 0.56, 0.44, 1]; TEXTURE='sandstone'
ANCHOR=(-108.63377542,39.032838170000005)
FOOTPRINTS=[
 {'gersId': 'a23febde-5bfa-43ca-b6e9-3435b09a8f82', 'version': 1, 'outline': [[-108.6337038, 39.0328473], [-108.633717, 39.03297], [-108.633785, 39.0329656], [-108.6337719, 39.0328442], [-108.6338167, 39.0328029], [-108.6339032, 39.0327973], [-108.6338974, 39.0327434], [-108.6337611, 39.0327523], [-108.6336971, 39.0328113], [-108.633701, 39.0328474], [-108.6337038, 39.0328473]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000B0000007616629A8E285BC086A11F5734844340D57ABFD18E285BC0E3DF675C3884434081ECF5EE8F285BC04EF27E3738844340ECE703B88F285BC0806E1E3D34844340278AEB7390285BC0635BABE2328443401B35BADE91285BC0D472B1B3328443403E8166C691285BC076148CEF30844340877EB78A8F285BC034AF343A318443407C04487E8E285BC03938222933844340529CA38E8E285BC01B61F657348443407616629A8E285BC086A11F5734844340",-108.63377542,39.032838170000005)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=4; SB=3
    for i,(h0,h1) in enumerate([(0.9, 2.85)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,2.0,h0,h1,'rect')
            s.win(Bk,t,2.0,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,2.0,h0,h1,'rect')
            s.win(Rt,t,2.0,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.chimney(CU,CV,3.0,7.6,1.5,mat='accent')
    for u in (CU-W2+1,CU-4,CU+4,CU+W2-1): s.column(u,CV+D2+0.4,0.3,3.4,0.28)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'one-story shelter form/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
