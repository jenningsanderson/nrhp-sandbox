#!/usr/bin/env python3
"""Holly City Hall (03001010), 119 E. Cheyenne St., Holly, Colorado.
Evidence: Section7: 1938 one-story Niobrara chalk stone 49x73ft rear-sloping roof, sandstone coping/sills/lintels, stepped facade parapet, symmetrical 3-bay facade central entry sidelights/transom lanterns, paired windows side bays, east 5 windows+doors west 7 windows.
MATCH: assumptive nearest score27.6 dist12.4; named fire-dept rival rejected; text dims modelled in oversize outline.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -88.7deg, W=22.3m D=14.9m centred CU=-2.0 CV=0.0 (footprint extents); front facade E side.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="03001010"; NAME='Holly City Hall'; GERS="7f391d95-d81b-4873-8dc1-1f0446829bac"
ANG=-88.7; EAVE=4.6; TOTAL=5.6; W=22.3; D=14.9; CU=-2.0; CV=0.0
WALL=[0.82, 0.76, 0.64, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.7, 0.6, 0.48, 1]; TEXTURE="stone"
ANCHOR=(-102.121964225,38.051761075)
FOOTPRINTS=[
 {'gersId': '7f391d95-d81b-4873-8dc1-1f0446829bac', 'version': 4, 'outline': [[-102.1218899, 38.0516251], [-102.1218977, 38.0518995], [-102.1220385, 38.0518971], [-102.1220308, 38.0516226], [-102.1218899, 38.0516251]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009d8d4b0bcd8759c08d13baa69b0643404abd022ccd8759c0e1968fa4a40643409696917acf8759c0eda06d90a4064340b4c6455acf8759c0045ec1919b0643409d8d4b0bcd8759c08d13baa69b064340",-102.121964225,38.051761075)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2+CU,-D2+CV),(W2+CU,D2+CV)); Bk=((-W2+CU,D2+CV),(-W2+CU,-D2+CV)); Lf=((-W2+CU,-D2+CV),(W2+CU,-D2+CV)); Rt=((W2+CU,D2+CV),(-W2+CU,D2+CV))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_shed_v(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,over=0.3)
    s.box(CU+W2-0.6,CU+W2+0.3,CV-3.2,CV+3.2,4.4,5.7,mat='wall')
    # STAGE2 openings/features
    s.win(F,0.5,1.9,0.5,3.5,'door')
    for t in (0.18,0.32,0.68,0.82):
        s.win(F,t,1.25,1.3,3.5)
    for seg in (Lf,Rt):
        for t in (0.18,0.36,0.54,0.72,0.88):
            s.win(seg,t,1.2,1.4,3.4)
    for t in (0.25,0.5,0.75):
        s.win(Bk,t,1.2,1.4,3.3)
    # STAGE3 materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,4.15,4.5,mat='trim',off=0.11)
    s.steps(F,0.5,w=3.4,top=0.5,n=3)
    s.column(CU+W2+0.55,CV-1.7,2.6,3.7,0.09); s.column(CU+W2+0.55,CV+1.7,2.6,3.7,0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m/total 5.6m parapet photo/text; Overture 2.94m artefact.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
