#!/usr/bin/env python3
"""Loma Community Hall (95001338), 1341 Co. Rd. 13, Loma, Colorado.
Evidence: Section 7 + Photo 1 viewed: Loma hall one-story wood rectangular 82x48ft front vestibule barrel/rolled asphalt roof, brick chimneys north/south, pairs 6/6 windows high, basketball court stage ticket booths.
MATCH: assumptive nearest score23 dist17m 370m2 vs documented 366m2 excellent size; flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.2deg, W=26.7m D=14.5m centred CU=-5.65 CV=-0.04 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="95001338"; NAME='Loma Community Hall'; GERS="b59a3cc3-110d-48ce-ba0f-b55703296967"
ANG=0.2; EAVE=5.2; TOTAL=7.8; W=26.7; D=14.5; CU=-5.65; CV=-0.04
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.5, 0.48, 0.46, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='wood'
ANCHOR=(-108.8136524375,39.19901975)
FOOTPRINTS=[
 {'gersId': 'b59a3cc3-110d-48ce-ba0f-b55703296967', 'version': 2, 'outline': [[-108.8135873, 39.199085], [-108.8138727, 39.1990843], [-108.8138722, 39.1989534], [-108.8135867, 39.1989541], [-108.8135869, 39.1989955], [-108.8135632, 39.1989956], [-108.8135634, 39.1990451], [-108.8135871, 39.199045], [-108.8135873, 39.199085]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000387C77D011345BC0E40F069E7B994340DD66857D16345BC0D3D226987B994340E9876C7B16345BC0C936154E779943407A3DF3CD11345BC0DB73F453779943400FFDC9CE11345BC08D463EAF78994340AA4E626B11345BC0220615B0789943403F0E396C11345BC0EB76514F7A994340A4BCA0CF11345BC056B77A4E7A994340387C77D011345BC0E40F069E7B994340",-108.8136524375,39.19901975)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=6; SB=3
    for i,(h0,h1) in enumerate([(0.9, 4.65)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'rect')
            s.win(Bk,t,1.05,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'rect')
            s.win(Rt,t,1.05,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.box(CU-2.2,CU+2.2,CV+D2,CV+D2+2.0,0,3.6,mat='wall')
    s.roof_gable(CU-2.2,CU+2.2,CV+D2,CV+D2+2.0,3.6,5.0,axis='v',over=0.2)
    s.chimney(CU-W2+2,CV,6.2,9.2,0.8); s.chimney(CU+W2-2,CV,6.2,9.2,0.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 4.43m below eave; barrel approximated gable.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
