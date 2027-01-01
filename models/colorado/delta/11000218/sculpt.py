#!/usr/bin/env python3
"""Paonia First Christian Church (11000218), 235 Box Elder Ave., Paonia, Colorado.
Evidence: Section7 (photos embedded): 1906 Romanesque Revival stone church 2-story+basement, central hip globe finial projecting gables N/W/S east wing, round 3-story crenellated NW tower buttress arched stained glass belt courses, west entrance porch steps.
MATCH: score103.2 point-in, name Sacred Heart current use; complex footprint, church modelled.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.0deg, W=24.0m D=20.0m centred CU=0.0 CV=0.0 (footprint extents); front facade W side.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="11000218"; NAME='Paonia First Christian Church'; GERS="6ada2e42-2f30-475b-85f0-86d38ba1df21"
ANG=0.0; EAVE=7.6; TOTAL=11.4; W=24.0; D=20.0; CU=0.0; CV=0.0
WALL=[0.62, 0.5, 0.4, 1]; ROOF=[0.36, 0.33, 0.31, 1]; ACCENT=[0.82, 0.74, 0.62, 1]; TEXTURE="stone"
ANCHOR=(-107.59271566,38.868274209999996)
FOOTPRINTS=[
 {'gersId': '6ada2e42-2f30-475b-85f0-86d38ba1df21', 'version': 4, 'outline': [[-107.5925692, 38.8683787], [-107.5927331, 38.8683826], [-107.5927338, 38.8683635], [-107.5929184, 38.868368], [-107.5929233, 38.8682457], [-107.5927386, 38.8682413], [-107.5927412, 38.8681749], [-107.5926123, 38.8681718], [-107.5926108, 38.8682082], [-107.5925759, 38.8682074], [-107.5925692, 38.8683787]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000007ba75da7ece55ac081858208276f43406ef0cf56efe55ac02db53929276f4340f78ebf59efe55ac022c50089266f4340964c0460f2e55ac04b72c0ae266f434054a29174f2e55ac04232d3ac226f4340eb84e16defe55ac0ad44ea87226f43407a3fc978efe55ac0a25ae95a206f434045ed235cede55ac09c27e840206f43406950d955ede55ac03c8f4072216f434075b977c3ece55ac096928a6b216f43407ba75da7ece55ac081858208276f4340",-107.59271566,38.868274209999996)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+CU,D2+CV),(-W2+CU,-D2+CV)); Bk=((W2+CU,-D2+CV),(W2+CU,D2+CV)); Lf=((W2+CU,D2+CV),(-W2+CU,D2+CV)); Rt=((-W2+CU,-D2+CV),(W2+CU,-D2+CV))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,7.0,over=0.35)
    s.roof_gable(CU-W2,CU-W2+9,CV-4.5,CV+4.5,7.6,10.8,axis='u',over=0.4)
    s.cyl(CU-W2+1.5,CV+D2-1.5,3.1,0,12.2,mat='wall',seg=12)
    s.cyl(CU-W2+1.5,CV+D2-1.5,3.35,12.2,13.0,mat='trim',seg=12)
    # STAGE2 openings/features
    s.win(F,0.5,2.4,0.6,4.0,'arch')
    for t in (0.2,0.8):
        s.win(F,t,1.5,1.6,5.2,'gothic'); s.win(F,t,1.3,5.6,7.2,'arch')
    for seg in (Lf,Rt):
        for t in (0.28,0.55,0.82):
            s.win(seg,t,1.5,1.6,5.4,'gothic')
    for t in (0.35,0.65):
        s.win(Bk,t,1.5,1.8,5.2,'gothic')
    # STAGE3 materials/refinement
    s.column(CU,CV,11.2,12.3,0.16)
    s.cone(CU,CV,0.55,12.3,13.2,mat='trim',seg=8)
    s.box(CU-W2-2.2,CU-W2,CV-3.4,CV+3.4,4.15,4.45,mat='roof')
    s.steps(F,0.5,w=3.6,top=0.6,n=4)
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,5.45,5.75,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m/total 11.4m hip, tower 13m; Overture 4.16m artefact.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
