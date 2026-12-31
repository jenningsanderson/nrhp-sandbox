#!/usr/bin/env python3
"""Westminster University (79000572), 3455 W. 83rd Ave., Westminster, Colorado.
Evidence: Section7+Photos: Richardsonian Romanesque sandstone, 4 stories, 6-story south tower + 4-story tower pyramidal roofs, crenellated turrets, conical end towers, Roman arcade centre south facade 22 bays, arched entrances, dentil/corbelling machicolations.
MATCH: score106.2 point-in+name Westminster Castle; L footprint, main block modelled + east tower block.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -0.9deg, W=37.0m D=23.0m centred CU=-13.5 CV=-6.5 (footprint extents); front facade S side.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="79000572"; NAME='Westminster University'; GERS="a3396b2a-f76e-4b8f-b20c-a05f9231aa97"
ANG=-0.9; EAVE=13.5; TOTAL=24.0; W=37.0; D=23.0; CU=-13.5; CV=-6.5
WALL=[0.58, 0.47, 0.38, 1]; ROOF=[0.3, 0.28, 0.28, 1]; ACCENT=[0.75, 0.66, 0.55, 1]; TEXTURE="stone"
ANCHOR=(-105.03199348000001,39.84730562)
FOOTPRINTS=[
 {'gersId': 'a3396b2a-f76e-4b8f-b20c-a05f9231aa97', 'version': 2, 'outline': [[-105.0319434, 39.8473491], [-105.0323695, 39.8473542], [-105.0323736, 39.8471513], [-105.0319386, 39.8471461], [-105.0319378, 39.8471844], [-105.0318161, 39.847183], [-105.0318108, 39.8474452], [-105.0319008, 39.8474462], [-105.0319018, 39.8473981], [-105.0319424, 39.8473986], [-105.0319434, 39.8473491]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000ad94545c0b425ac0c46570ef75ec4340d3f8855712425ac06a90381a76ec43403e50b86812425ac0c7212c746fec4340b99e32480b425ac08c378d486fec434065a0d7440b425ac038d7d58970ec43401f3f654609425ac0145d177e70ec4340376a2a3009425ac07b93951579ec4340d72da7a90a425ac04b0ff91d79ec4340bfebd8ad0a425ac0a5187b8a77ec4340c5d622580b425ac08dd6ac8e77ec4340ad94545c0b425ac0c46570ef75ec4340",-105.03199348000001,39.84730562)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+CU,-D2+CV),(W2+CU,-D2+CV)); Bk=((W2+CU,D2+CV),(-W2+CU,D2+CV)); Lf=((-W2+CU,D2+CV),(-W2+CU,-D2+CV)); Rt=((W2+CU,-D2+CV),(W2+CU,D2+CV))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,9.0,over=0.35)
    s.walls(CU+W2-1,CU+W2+11,CV-D2+3,CV+D2+8,0,13.5)
    s.roof_hip(CU+W2-1,CU+W2+11,CV-D2+3,CV+D2+8,13.5,17.5,5.0,over=0.3)
    for (tu,th) in ((CU+W2+5,24.0),(CU-W2+9,18.5)):
        s.walls(tu-3.4,tu+3.4,CV-D2-1.5,CV-D2+5.5,0,th-4.5)
        s.pyramid(tu,CV-D2+2,3.9,3.9,th-4.5,th)
    for tu in (CU-W2+1.5,CU+W2+9.5):
        s.cyl(tu,CV-D2+1,2.6,0,10.5,mat='wall',seg=10)
        s.cone(tu,CV-D2+1,3.0,10.5,14.5,seg=10)
    # STAGE2 openings/features
    for i in range(9):
        t=0.08+i*0.105
        s.win(F,t,1.6,1.0,4.2,'arch'); s.win(F,t,1.5,5.2,8.2,'arch'); s.win(F,t,1.5,9.2,12.2,'arch')
    s.win(F,0.5,3.4,0.2,5.0,'arch')
    for seg in (Lf,Rt):
        for t in (0.25,0.5,0.75):
            s.win(seg,t,1.5,2.0,5.0,'arch'); s.win(seg,t,1.5,6.0,9.0,'arch'); s.win(seg,t,1.5,10.0,12.6,'arch')
    for t in (0.2,0.4,0.6,0.8):
        s.win(Bk,t,1.5,3.0,6.0,'arch'); s.win(Bk,t,1.5,8.0,11.5,'arch')
    # STAGE3 materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,12.8,13.5,mat='trim',off=0.16)
    for tu in (CU-W2+4.5,CU+W2+1.5,CU+W2+8.5):
        s.cyl(tu,CV-D2-0.5,1.1,0,12.0,mat='wall',seg=8)
        s.cone(tu,CV-D2-0.5,1.35,12.0,15.0,seg=8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 13.5m (4 stories), total 24m 6-story tower pyramid, photo proportion; Overture 7.53m not credible for 4-6 stories.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
