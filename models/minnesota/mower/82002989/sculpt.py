#!/usr/bin/env python3
"""Cook-Hormel House (82002989), 208 4th Ave., NW, Austin.
Evidence: NPS nomination Section 7 + Photos PDF viewed. 1871 Italianate red-brick house remodelled 1902 Neoclassical: two-story Ionic portico with pediment/oval vent, intersecting gables replacing hip, multi-bracketed cornice retained, segmental-arched double-hung windows, stucco over brick, one-story SE enclosed sunroom porch, bay extensions, arched entry. Photo viewed.
MATCH: Candidate score38.7 dist1.3m area245m2, margin10.9; rambling outline includes porches/bays. Identity confident.
Frame: u width 23.22m at 180.65deg, v depth 10.5m, front facade at +v, centre offset (-0.0,-0.0).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82002989"; NAME='Cook-Hormel House'; GERS="1399a667-29b0-4f1e-a128-debacbaf1933"
ANG=180.65; EAVE=7.0; TOTAL=10.2; W=23.22; D=10.5; CU=-0.0; CV=-0.0
WALL=[0.8, 0.74, 0.64, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.92, 0.9, 0.84, 1]; TEXTURE="stucco"
ANCHOR=(-92.994152125,43.6710134)
FOOTPRINTS=[{'gersId': '1399a667-29b0-4f1e-a128-debacbaf1933', 'version': 4, 'outline': [[-92.994297, 43.6710597], [-92.9942955, 43.6709647], [-92.9940072, 43.6709671], [-92.9940088, 43.6710621], [-92.994297, 43.6710597]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b360e28fa23f57c0f094c448e5d54540d7c39789a23f57c09ea2d92be2d5454044ff5fd09d3f57c09298fb3fe2d54540ebfb15d79d3f57c0e48ae65ce5d54540b360e28fa23f57c0f094c448e5d54540",-92.994152125,43.6710134)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# shift frame origin to building centre within footprint
_T0=T
def T(u,v): return _T0(u+CU,v+CV)
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-6,6,-4.6,4.6,0,EAVE); s.roof_gable(-6,6,-4.6,4.6,EAVE,TOTAL,axis='u',over=0.45)
    s.walls(-2.8,2.8,1.5,5.2,0,EAVE); s.roof_gable(-2.8,2.8,1.5,5.2,EAVE,TOTAL,axis='v',over=0.4)
    # Stage 2: openings/features
    for t in (0.14,0.86): s.win(F,t,1.05,1.1,3.4,'arch'); s.win(F,t,1.05,4.1,6.4,'arch')
    s.win(F,0.5,1.4,0.25,3.2,'arch')
    for t in (0.2,0.5,0.8): s.win(Lf,t,1.0,1.1,3.3,'arch'); s.win(Rt,t,1.0,1.1,3.3,'arch'); s.win(Lf,t,1.0,4.1,6.3,'arch'); s.win(Rt,t,1.0,4.1,6.3,'arch')
    # Stage 3: materials/refinement
    for u in (-2.45,-0.85,0.85,2.45): s.column(u,6.6,0.5,7.0,0.24)
    s.box(-3.1,3.1,5.0,6.95,7.0,7.45,mat='trim'); s.pyramid(0,5.95,3.3,1.05,7.45,9.3,mat='wall')
    s.win(((-2.8,5.21),(2.8,5.21)),0.5,0.8,7.9,8.6,'disc')
    s.brackets(F,6.95,n=14); s.band(-6,6,-4.6,4.6,6.65,7.0,mat='trim',off=0.1)
    s.walls(6,8.6,1.8,4.6,0,3.1); s.roof_hip(6,8.6,1.8,4.6,3.1,4.0,1.0,over=0.25)
    for t in (0.25,0.55,0.85): s.win(((8.6,1.8),(8.6,4.6)),t,1.0,0.9,2.7)
    s.steps(F,0.5,w=2.2,top=0.5,n=3); s.chimney(-4,-2,8.6,10.6,0.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.2m from nomination dimensions/storeys + photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
