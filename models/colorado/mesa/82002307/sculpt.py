#!/usr/bin/env python3
"""Clifton Community Center and Church (82002307), F and Main St., Clifton, Colorado.
Evidence: Nomination + Photo 1 viewed: Clifton church/community center two-story brick pedimented gable fronts both elevations, arched windows pilasters, raised entries exterior stairs, metal roof chimney.
MATCH: score115 point-in+name+address margin101; 390m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -0.5deg, W=24.3m D=16.0m centred CU=-0.0 CV=0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82002307"; NAME='Clifton Community Center and Church'; GERS="a2b8044a-d2b7-4717-ba67-63fda6446d14"
ANG=-0.5; EAVE=7.4; TOTAL=10.6; W=24.3; D=16.0; CU=-0.0; CV=0.0
WALL=[0.72, 0.58, 0.46, 1]; ROOF=[0.52, 0.54, 0.52, 1]; ACCENT=[0.88, 0.83, 0.72, 1]; TEXTURE='brick'
ANCHOR=(-108.44981855,39.091527725)
FOOTPRINTS=[
 {'gersId': 'a2b8044a-d2b7-4717-ba67-63fda6446d14', 'version': 2, 'outline': [[-108.4499581, 39.0916008], [-108.4499597, 39.0914565], [-108.449679, 39.0914546], [-108.4496774, 39.091599], [-108.4499581, 39.0916008]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000080040F1DCC1C5BC0CB243493B98B43402601C523CC1C5BC0D940BAD8B48B4340ACAC6D8AC71C5BC0CD08CAC8B48B434005B0B783C71C5BC054AC1A84B98B434080040F1DCC1C5BC0CB243493B98B4340",-108.44981855,39.091527725)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=5; SB=4
    for i,(h0,h1) in enumerate([(0.9, 3.15), (4.7, 6.85)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'arch')
            s.win(Bk,t,1.05,h0,h1,'arch')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'arch')
            s.win(Rt,t,1.05,h0,h1,'arch')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.box(CU-3,CU+3,CV+D2,CV+D2+1.8,7.0,7.4,mat='trim')
    s.roof_gable(CU-3,CU+3,CV+D2,CV+D2+1.8,7.4,9.2,axis='u',over=0.2)
    s.steps(F,0.25,w=2.6,top=1.6,n=7); s.steps(F,0.75,w=2.6,top=1.6,n=7)
    s.chimney(CU+4,CV,9.2,11.4,0.75)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 5.81m below eave; form/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
