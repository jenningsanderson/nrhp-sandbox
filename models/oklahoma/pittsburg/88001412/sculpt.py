#!/usr/bin/env python3
"""McAlester Armory (88001412), Third and Polk Sts., McAlester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-0), except where noted. McAlester Armory: single-story rectangular 203x120ft rusticated/coursed native sandstone, high central arched/barrel roof, lower flat-roof side sections, parapets dominating roofline especially center, segmental arches above doorways and eight garage openings; photo front NE distant.
MATCH: score 90.0 point-in-footprint area 2246.1 vs nomination 2263m2 - near exact. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 74.8deg from east; model rect u[-30.35,30.35] v[-18.55,18.54] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="88001412"; NAME='McAlester Armory'; GERS="cfe27613-308c-432d-a861-ff7f31b8a266"
ANG=74.80; EAVE=7.0; TOTAL=10.5
U0,U1,V0,V1=-30.35,30.35,-18.55,18.54
WALL=[0.64, 0.52, 0.38, 1]; ROOF=[0.36, 0.35, 0.34, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE="stone"
ANCHOR=(-95.76097223,34.94321520)
FOOTPRINTS=[
 {'gersId': 'cfe27613-308c-432d-a861-ff7f31b8a266', 'version': 4, 'outline': [[-95.7612555, 34.9429942], [-95.7608629, 34.9429074], [-95.760689, 34.9434362], [-95.7610815, 34.943523], [-95.7612555, 34.9429942]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009c19fd68b8f057c0aaa8b008b4784140580f4efab1f057c005148f30b1784140535bea20aff057c0676e7484c2784140cd052e8fb5f057c00c03965cc57841409c19fd68b8f057c0aaa8b008b4784140",-95.76097223,34.94321520)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0+8,V1-8,EAVE,TOTAL,axis='u',over=0.3); s.box(U0,U1,V0,V0+8,EAVE-1.2,EAVE-0.8,mat='roof'); s.box(U0,U1,V1-8,V1,EAVE-1.2,EAVE-0.8,mat='roof')
    [s.win(F,t,3.0,0.2,3.6,'arch') for t in (0.12,0.24,0.36,0.64,0.76,0.88)]; s.win(F,0.5,2.2,0.2,3.8,'arch'); [s.win(F,t,1.2,4.6,6.2) for t in (0.2,0.35,0.65,0.8)]; [s.win(Bk,t,3.0,0.2,3.6,'arch') for t in (0.25,0.5,0.75)]
    s.band(U0,U1,V0,V1,6.5,7.0,mat='trim',off=0.1); s.box((U0+U1)/2-6,(U0+U1)/2+6,V1-0.2,V1+0.4,7.0,8.2,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.5m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
