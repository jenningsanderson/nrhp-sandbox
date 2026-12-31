#!/usr/bin/env python3
"""Sargent, Mrs. M. P., House (86001167), 426 Topeka, Kingman.
Evidence: 1897 Mrs M.P. Sargent House, Queen Anne Cottage, 1 story 40x48ft, wood wide clapboard, wood-post foundation, steep-pitch gable asphalt roof boxed eaves, 2/2 double-hung paired windows, two single original doors on porch, concrete porches with wood posts (2 porches), shingles under gable (inventory pp.1-2, photo NW). Text not digitized.
MATCH: score39.5 d0.5m area182.0 rect17.5x15 close to 40x48ft plan, margin25.2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 14.6m at -93.4deg, v depth 12.2m, front facade at +v; openings only on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001167"; NAME='Sargent, Mrs. M. P., House'; GERS="f3d1ce8e-d597-40d5-a025-34f3c8084f89"
ANG=-93.43; EAVE=3.6; TOTAL=6.4; W=14.6; D=12.2; CU=0.0; CV=0.0
WALL=[0.85, 0.8, 0.7, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.23,0.25,0.27,1]; TEXTURE="clapboard"
ANCHOR=(-114.05191109,35.18739911)
FOOTPRINTS=[
 {'gersId': 'f3d1ce8e-d597-40d5-a025-34f3c8084f89', 'version': 4, 'outline': [[-114.0518254, 35.187389], [-114.0518196, 35.1874677], [-114.052012, 35.1874772], [-114.0520175, 35.1874029], [-114.0519507, 35.1873996], [-114.0519552, 35.1873384], [-114.0518991, 35.1873357], [-114.0518949, 35.1873925], [-114.0518254, 35.187389]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000089867b1b51835cc0a950dd5cfc974140add2270351835cc036470cf1fe974140f9bf232a54835cc0715fbd40ff9741407654354154835cc0795677d1fc9741404760072953835cc049a4c8b5fc974140db36e73b53835cc07aa466b4fa974140474c9a5052835cc0c76fc09dfa9741401195fc3e52835cc00282397afc97414089867b1b51835cc0a950dd5cfc974140",-114.05191109,35.18739911)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (gable_u roof, 1 floor(s))
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features on modelled walls (front bays [0.18, 0.82], door t=0.38, 3 side bays/floor)
    s.win(F,0.18,0.95,1.00,2.70,'rect')
    s.win(F,0.82,0.95,1.00,2.70,'rect')
    s.win(Lf,0.25,0.9,1.00,2.70,'rect')
    s.win(Lf,0.50,0.9,1.00,2.70,'rect')
    s.win(Lf,0.75,0.9,1.00,2.70,'rect')
    s.win(Rt,0.25,0.9,1.00,2.70,'rect')
    s.win(Rt,0.50,0.9,1.00,2.70,'rect')
    s.win(Rt,0.75,0.9,1.00,2.70,'rect')
    s.win(Bk,0.3,0.9,1.00,2.70,'rect'); s.win(Bk,0.7,0.9,1.00,2.70,'rect')
    s.win(F,0.38,1.15,0.25,2.55,'door')
    s.win(Bk,0.5,1.05,0.25,2.45,'door')
    # Stage 3: porch/features/materials refinement
    s.box(-7.30,7.30,V1,V1+2.0,0,0.28,mat='trim')  # porch deck
    s.column(-7.05,V1+1.75,0.28,3.15,0.13)
    s.column(-4.70,V1+1.75,0.28,3.15,0.13)
    s.column(-2.35,V1+1.75,0.28,3.15,0.13)
    s.column(0.00,V1+1.75,0.28,3.15,0.13)
    s.column(2.35,V1+1.75,0.28,3.15,0.13)
    s.column(4.70,V1+1.75,0.28,3.15,0.13)
    s.column(7.05,V1+1.75,0.28,3.15,0.13)
    s.box(-7.55,7.55,V1-0.2,V1+2.25,3.15,3.4299999999999997,mat='roof')  # porch roof
    s.steps(F,0.38,w=2.2,top=0.35,n=2)
    s.win(F,0.62,1.0,0.25,2.5,'door')  # second original porch door
    s.win(F,0.5,0.8,4.7,5.5)  # shingled gable window
    s.band(U0,U1,V0,V1,0.0,0.45,mat='trim',off=0.05)  # foundation band
    # Stage 5 fix (judge largest discrepancy): two distinct porches (partition, separate roofs/steps) with two doors, paired 2/2 windows, shingled gable band
    s.box(-0.22,0.22,V1,V1+2.0,0.28,3.15,mat='wall')  # partition between the two porches
    s.box(U0-0.25,-0.1,V1-0.2,V1+2.3,3.18,3.52,mat='roof'); s.box(0.1,U1+0.25,V1-0.2,V1+2.3,3.18,3.52,mat='roof')  # two porch roofs
    s.win(F,0.38,1.25,0.2,2.65,'door'); s.win(F,0.62,1.25,0.2,2.65,'door')  # two single porch doors
    s.steps(F,0.62,w=2.0,top=0.35,n=2)
    for _t in (0.10,0.20,0.80,0.90): s.win(F,_t,0.85,0.95,2.8,'rect')  # paired 2/2 windows
    s.band(U0,U1,V0,V1,3.62,4.35,mat='accent',off=0.05)  # shingles under gable
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.4m from inventory stories/form and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Photos PDF (Arizona inventory form)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
