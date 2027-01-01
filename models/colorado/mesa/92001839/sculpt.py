#!/usr/bin/env python3
"""Coates Creek Schoolhouse (92001839), D S Rd. 16 mi. W of Glade Park, Glade Park, Colorado.
Evidence: Nomination + Photo 1 viewed: one-story peeled whole log school 29ft9x25ft6 8ft high rock/concrete foundation trough corners chinked, cloakroom log siding, pitched board/asphalt roof, two doors.
MATCH: score112 point-in+name only candidate; 96m2 vs documented 70m2 incl cloakroom.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -72.3deg, W=10.1m D=11.4m centred CU=0.97 CV=1.36 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="92001839"; NAME='Coates Creek Schoolhouse'; GERS="11110056-cbde-45ef-b760-0e6e3f591c95"
ANG=-72.3; EAVE=2.6; TOTAL=4.8; W=10.1; D=11.4; CU=0.97; CV=1.36
WALL=[0.5, 0.38, 0.29, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='log'
ANCHOR=(-108.976411025,38.9485775375)
FOOTPRINTS=[
 {'gersId': '11110056-cbde-45ef-b760-0e6e3f591c95', 'version': 2, 'outline': [[-108.9764058, 38.9485219], [-108.976312, 38.9485452], [-108.9763473, 38.9486319], [-108.9764395, 38.948609], [-108.9764343, 38.9485963], [-108.976468, 38.9485879], [-108.9764567, 38.9485601], [-108.9764246, 38.948568], [-108.9764058, 38.9485219]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000FBA7C06E7D3E5BC01805662A697943404FAC53E57B3E5BC08E63DAED697943406DC262797C3E5BC09F3825C56C79434072C119FC7D3E5BC07BD80B056C794340544C4AE67D3E5BC0A5CD829A6B794340CB65A3737E3E5BC0CFF00B546B794340721D3E447E3E5BC02FE5D76A6A794340A2009BBD7D3E5BC01D041DAD6A794340FBA7C06E7D3E5BC01805662A69794340",-108.976411025,38.9485775375)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=2
    for i,(h0,h1) in enumerate([(0.9, 2.05)]):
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
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'documented 8ft walls eave 2.6 ridge form.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
