#!/usr/bin/env python3
""" Wentworth--Gardner House (68000012), 140 Mechanic St., Portsmouth.
Evidence read/viewed: NPS nomination Text Section 7/description + photos (see README). 1760 Wentworth-Gardner, 2.5-story frame hipped roof dormers, Georgian center-hall, 2 interior chimneys, ell southwest, north elevation ornate entrance 12-panel door Corinthian pilasters modillioned architrave gooseneck pediment pineapple, 9/9 ground windows triangular pediments, upper flat lintels modillioned cornice, 3 dormers pair triangular flanking segmental 6/6, broad beveled clapboards imitating stone, prominent wooden quoins, other sides narrow clapboard. Photo viewed east/north: pale 5-bay hip dormers chimneys.
MATCH: confident: top score93.4 dist1.6 area232.2; main block + SW ell in footprint; 84.3m2 south neighbour rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -50deg, front facade at +v unless noted in dimensions. Stage 3 of 3 in rounds/.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="68000012"; NAME="Wentworth--Gardner House"; GERS="a9141d6f-36b4-4732-8248-87fa5aeefa77"
ANG=-50; EAVE=7.4; TOTAL=10.6
WALL=[0.86, 0.8, 0.7, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.4, 0.36, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-70.7502220000,43.0744858333)
FOOTPRINTS=[{'gersId': 'a9141d6f-36b4-4732-8248-87fa5aeefa77', 'version': 2, 'outline': [[-70.750136, 43.0745865], [-70.7503757, 43.0745006], [-70.7503415, 43.0744496], [-70.7502335, 43.0744883], [-70.7501885, 43.0744214], [-70.7500568, 43.0744686], [-70.750136, 43.0745865]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000058e36c3a02b051c08f1ce90c8c894540a4cdcc2706b051c02544543c8989454039d55a9805b051c0a39982908789454045b75ed303b051c0a23726d5888945407555a01603b051c0af8ff3a3868945401d893cee00b051c01acae42f8889454058e36c3a02b051c08f1ce90c8c894540",-70.7502220000,43.0744858333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-3.8,9.6,-1.8,11.8,0,EAVE)
    s.roof_hip(-3.8,9.6,-1.8,11.8,EAVE,10.3,3.6,over=0.38)
    s.walls(-9.0,-1.2,-9.6,-0.6,0,5.4)
    s.roof_gable(-9.0,-1.2,-9.6,-0.6,5.4,7.8,axis='v',over=0.28)

    F=((-3.8,11.8),(9.6,11.8)); E=((9.6,-1.8),(9.6,11.8)); W=((-3.8,11.8),(-3.8,-1.8)); Bk=((9.6,-1.8),(-3.8,-1.8))
    s.win(F,0.5,1.35,0.5,3.2,'door')
    for t in (0.12,0.31,0.69,0.88):
        s.win(F,t,1.05,1.0,3.6); s.win(F,t,1.05,4.4,6.8)
    s.win(F,0.5,1.05,4.4,6.8)
    for t in (0.25,0.55,0.85):
        s.win(E,t,1.0,1.0,3.6); s.win(E,t,1.0,4.4,6.8); s.win(W,t,1.0,1.0,3.6); s.win(W,t,1.0,4.4,6.8); s.win(Bk,t,1.0,1.0,3.6)
    for u in (-0.5,2.9,6.3): s.dormer(u,10.6,'N',8.3,w=1.15,h=1.45,depth=1.5)
    EF=((-9.0,-9.6),(-1.2,-9.6))
    for t in (0.3,0.7): s.win(EF,t,1.0,1.0,3.1); s.win(EF,t,1.0,3.7,5.1)

    s.band(-3.8,9.6,-1.8,11.8,7.0,7.4,mat='trim',off=0.11)
    s.brackets(((-3.8,12.15),(9.6,12.15)),7.35,n=13)
    for u in (-3.65,9.45):
        for v in (-1.65,11.65): s.box(u-0.3,u+0.3,v-0.3,v+0.3,0,7.4,mat='trim')
    for t in (0.12,0.31,0.69,0.88):
        u=-3.8+13.4*t; s.box(u-0.75,u+0.75,11.8,12.1,3.72,4.0,mat='trim')
    s.box(1.55,4.25,11.8,12.25,3.35,3.8,mat='trim')
    s.chimney(-0.8,5.0,8.5,11.2,w=1.0,mat='accent'); s.chimney(6.6,5.0,8.5,11.2,w=1.0,mat='accent')
    s.steps(F,0.5,w=2.0,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 10.6m from nomination storeys/form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
