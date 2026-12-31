#!/usr/bin/env python3
"""Rock County Courthouse (90000968), State St. between Caroline and Bertha Sts., Bassett.
Evidence: Section 7 + Photos 1-2 viewed (S+W facades; W facade). Art Deco County Citadel, 78x53ft, two stories on raised basement, flat roof, white-painted concrete walls, prominent slightly projecting west entry pavilion with raised parapet, incised 'Rock County Court House' panel, three-part stair window with tall transoms, three geometric panels over wood double doors with multi-pane transom, single flanking windows, chevron-panel cornice, three bays of rectangular windows flanking pavilion, recessed panels between stories on all facades, paired-window repetition + raised parapet on other sides, steps to centered entrance. Separate 30x84ft stucco utility/storage building on site is the second contributing building (not this footprint; not modelled).
MATCH: Chosen named candidate score 36.6 dist 28.4m exact name 'Rock County Courthouse' area 388.6m2; nearest unnamed 257.6m2/h3.73m at 3.6m (score 36.4) explicitly REJECTED as the one-story utility/storage building, not the two-story courthouse. 23.5m west facade matches documented 78ft; depth 17.9m incl. pavilion vs 53ft. Identity confident by name+size convergence despite score margin only 0.2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 17.9m at 0.0deg, v depth 23.5m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90000968"; NAME="Rock County Courthouse"; GERS="9242492d-fc4c-4a15-ba94-c736e00a2de5"
ANG=0.0; EAVE=9.2; TOTAL=9.9; W=17.9; D=23.5
WALL=[0.9, 0.89, 0.85, 1]; ROOF=[0.42, 0.43, 0.45, 1]; ACCENT=[0.2, 0.23, 0.27, 1]; TEXTURE="stucco"
ANCHOR=(-99.53611055,42.58264715)
FOOTPRINTS=[
 {'gersId': '9242492d-fc4c-4a15-ba94-c736e00a2de5', 'version': 2, 'outline': [[-99.5360165, 42.5827538], [-99.5362065, 42.5827529], [-99.536206, 42.5826947], [-99.5362204, 42.5826946], [-99.5362196, 42.5826019], [-99.5362054, 42.582602], [-99.5362049, 42.5825416], [-99.5360129, 42.5825424], [-99.5360134, 42.582606], [-99.5360022, 42.582606], [-99.5360029, 42.582685], [-99.5360159, 42.5826849], [-99.5360165, 42.5827538]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000736726184ee258c0534f30ad974a4540c559113551e258c01893a3a5974a4540d17af83251e258c0b9066cbd954a4540ad5c5e6f51e258c0254795bc954a4540595e036c51e258c0328bf5b2924a4540123c743051e258c0c74accb3924a45401e5d5b2e51e258c09e4720b9904a4540fcee0c094ee258c04544d6bf904a4540f0cd250b4ee258c0083a5ad5924a454061e52bdc4de258c0083a5ad5924a4540ea831bdf4de258c0546f0d6c954a4540b428a2154ee258c0bfaf366b954a4540736726184ee258c0534f30ad974a4540",-99.53611055,42.58264715)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,-D2),(W2,D2))
Nn=((-W2,D2),(W2,D2)); Ss=((W2,-D2),(-W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (prism outline incl. pavilion bumps)
    s.prism(PTS,0,EAVE,mat='wall')
    s.box(-7.9,7.9,-11.7,11.8,EAVE,TOTAL-0.25,mat='roof')
    s.box(-9.15,-7.7,-5.0,5.2,0,TOTAL,mat='wall')  # raised west entry pavilion
    # Stage 2: openings/features
    Wseg=((-7.9,11.8),(-7.9,-11.8)); Eseg=((7.9,-11.8),(7.9,11.8))
    for t in (0.07,0.15,0.23,0.77,0.85,0.93):
        s.win(Wseg,t,1.15,5.6,8.3); s.win(Wseg,t,1.15,2.6,5.0); s.win(Wseg,t,1.0,0.7,1.9)
    Pseg=((-9.15,5.2),(-9.15,-5.0))
    s.win(Pseg,0.5,2.0,0.9,3.6,'door')
    s.win(Pseg,0.5,1.9,4.6,8.6)   # three-part stair window
    s.win(Pseg,0.18,1.0,5.6,8.3); s.win(Pseg,0.82,1.0,5.6,8.3)
    for t in (0.14,0.30,0.46,0.62,0.78,0.92):
        s.win(Eseg,t,1.15,5.6,8.3); s.win(Eseg,t,1.15,2.6,5.0)
    for seg in (Nn,Ss):
        for t in (0.28,0.72):
            s.win(seg,t,1.3,5.6,8.3); s.win(seg,t,1.3,2.6,5.0); s.win(seg,t,1.1,0.7,1.9)
    # Stage 3: materials/refinement
    s.band(-7.9,7.9,-11.8,11.8,5.15,5.5,mat='trim',off=0.07)   # recessed spandrel panels band
    s.band(-7.9,7.9,-11.8,11.8,8.75,9.2,mat='trim',off=0.12)   # chevron cornice
    s.box(-9.3,-9.05,-1.9,1.9,8.75,9.55,mat='trim')            # incised name panel (lettering not modelled)
    s.steps(Pseg,0.5,w=3.2,top=0.9,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.2m/total 9.9m from raised-basement+two-story form + photo proportion; Overture height 6.76m not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
