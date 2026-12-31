#!/usr/bin/env python3
"""Coalgate School Gymnasium--Auditorium (88001382), Fox and Frey Sts., Coalgate.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok2-1). 1936 Coalgate School Gymnasium-Auditorium: single-story rectangular 91x59ft rusticated roughly-coursed native sandstone, gabled composition-shingle roof, entryways recessed behind arched parapet facades, pilasters front/rear, reduced window openings, lean-to metal addition NW corner. Photos: west front long elevation, central arched entry projection, 6 tall windows, chimney at north gable end, rear NE view gable end with paired windows.
MATCH: candidates are split fragments (169/295/68m2) + 691.1m2 at 13.7m score 26.3; nomination area 499m2, so 691 candidate is gym+attached school mass (merged/too-big), chosen by size convergence over fragments, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 8.9deg from east; model rect u[-9,9] v[-13.85,13.85] m about anchor.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="88001382"; NAME='Coalgate School Gymnasium--Auditorium'; GERS="61fabcfa-98fd-4aa1-a44b-f9d804d5d328"
ANG=8.9; EAVE=5.2; TOTAL=8.6
U0,U1,V0,V1=-9,9,-13.85,13.85
WALL=[0.62, 0.5, 0.4, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.28, 0.3, 0.32, 1]; TEXTURE="stone"
ANCHOR=(-96.22041331,34.53387651)
FOOTPRINTS=[
 {'gersId': '61fabcfa-98fd-4aa1-a44b-f9d804d5d328', 'version': 2, 'outline': [[-96.2202161, 34.5339901], [-96.2204857, 34.5340291], [-96.2205146, 34.533894], [-96.2204696, 34.5338874], [-96.2204503, 34.5338846], [-96.2204811, 34.5337401], [-96.2202758, 34.5337103], [-96.2202161, 34.5339901]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000080000005fe34405180e58c0a2f19fc95944414015af0d701c0e58c060cec7105b44414098d244e91c0e58c0ebc37aa356444140c870862c1c0e58c08c5f1d6c564441402d3993db1b0e58c0456ba05456444140b678c25c1c0e58c02a087998514441406a46abff180e58c0e9047e9e504441405fe34405180e58c0a2f19fc959444140",-96.22041331,34.53387651)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.4)  # ridge N-S
    [s.win(Lf,t,1.15,2.0,4.5) for t in (0.12,0.26,0.4,0.6,0.74,0.88)]  # west front windows
    [s.win(Rt,t,1.15,2.0,4.5) for t in (0.15,0.32,0.5,0.68,0.85)]  # rear
    [s.win(F,t,1.15,2.0,4.5) for t in (0.35,0.65)]
    [s.win(Bk,t,1.15,2.0,4.5) for t in (0.35,0.65)]
    s.walls(U0-1.1,U0,-2.2,2.2,0,6.1)  # arched entry projection W
    s.win(((U0-1.1,-2.2),(U0-1.1,2.2)),0.5,1.7,0.2,4.0,'arch')
    s.box(U0-1.35,U0+0.2,-2.5,2.5,6.1,6.55,mat='wall')  # entry parapet
    [s.box(U0-0.22,U0+0.12,v-0.35,v+0.35,0,EAVE,mat='wall') for v in (-13.85,-7,7,13.85)]  # pilasters W
    [s.box(U1-0.12,U1+0.22,v-0.35,v+0.35,0,EAVE,mat='wall') for v in (-13.85,-4.6,4.6,13.85)]
    s.chimney(0,V1-1.2,6.8,9.6,0.95)  # north gable chimney
    s.box(U0-2.6,U0,V1-5,V1,0,2.9,mat='accent')  # NW lean-to metal addition
    # stage5: arched parapet trim, sloped lean-to metal roof, reduced-opening infill panels
    s.win(((U0-1.45,-2.5),(U0-1.45,2.5)),0.5,2.3,4.1,6.3,'arch')
    s.roof_shed_u(U0-2.7,U0+0.1,V1-5.1,V1+0.1,2.55,3.15,mat='accent')
    for v in (-10.5,-3.5,3.5,10.5): s.box(U0-0.06,U0+0.04,v-0.55,v+0.55,3.6,4.6,mat='wall')
    s.steps(Lf,0.5,w=2.4,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 8.6m from nomination dimensions/storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
