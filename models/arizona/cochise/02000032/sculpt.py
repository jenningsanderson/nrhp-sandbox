#!/usr/bin/env python3
"""Sacred Heart Church (02000032), 592 East Safford St., Tombstone.
Evidence read/viewed: Sacred Heart complex, 3 contributing buildings; modelled building is the 1947 church (named footprint): stucco over concrete block, concrete foundation, gable roof corrugated metal, south front gable with cross, tall narrow side windows, entry porch. 1881 rectory/parish office and 1882 hall are separate footprints, not modelled here. Photos 6-7 (1947 bldg) viewed.
MATCH: Named 'Sacred Heart Catholic Church' score 51.0, dist 9.2m, area 273.4m2, margin 25.4 over parish-office footprint; complex flag: only 1947 church modelled. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 15.1m at 157.6deg, v depth 18.2m, modelled block offset (1.5,1.8) within footprint; openings sit on modelled walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02000032"; NAME='Sacred Heart Church'; GERS="36ba3637-5887-47cd-9708-f48f9a69f9f5"
ANG=157.6; EAVE=4.6; TOTAL=7.4; W=15.1; D=18.2; OX=1.5; OY=1.8
WALL=[0.93, 0.9, 0.84, 1]; ROOF=[0.55, 0.56, 0.58, 1]; ACCENT=[0.3, 0.26, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-110.06409686,31.71414014)
FOOTPRINTS=[
 {'gersId': '36ba3637-5887-47cd-9708-f48f9a69f9f5', 'version': 1, 'outline': [[-110.0640087, 31.7141803], [-110.0641562, 31.7142316], [-110.0642291, 31.7140799], [-110.0640816, 31.7140286], [-110.0640087, 31.7141803]]},
 {'gersId': '92a9054b-7877-49e8-9f55-aca9426d36e2', 'version': 1, 'outline': [[-110.0643622, 31.7142529], [-110.0644045, 31.714165], [-110.0643014, 31.7141291], [-110.0642591, 31.7142171], [-110.0643622, 31.7142529]]},
 {'gersId': 'aea190bc-05aa-43a8-a577-a0f15ab26838', 'version': 4, 'outline': [[-110.063715, 31.714094], [-110.06357, 31.714038], [-110.06352, 31.714132], [-110.063665, 31.714188], [-110.063715, 31.714094]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000354af2b718845bc08df22785d4b63f407b359b221b845bc00fc5d3e1d7b63f40e6fc5e541c845bc0203bb9f0cdb63f409f11b6e919845bc09e680d94cab63f40354af2b718845bc08df22785d4b63f40",-110.06409686,31.71414014)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+OX,D2+OY),(W2+OX,D2+OY)); Bk=((W2+OX,-D2+OY),(-W2+OX,-D2+OY))
Lf=((-W2+OX,-D2+OY),(-W2+OX,D2+OY)); Rt=((W2+OX,D2+OY),(W2+OX,-D2+OY))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2+OX,W2+OX,-D2+OY,D2+OY,0,EAVE)
    s.roof_gable(-W2+OX,W2+OX,-D2+OY,D2+OY,EAVE,TOTAL,axis='v',over=0.4)
    # Stage 2: openings/features on modelled walls
    s.win(F,0.5,1.7,0.2,3.0,'door'); s.win(F,0.22,0.9,1.4,3.6,'gothic'); s.win(F,0.78,0.9,1.4,3.6,'gothic')
    for t in (0.18,0.38,0.58,0.78):
        s.win(Lf,t,0.85,1.3,3.7,'gothic'); s.win(Rt,t,0.85,1.3,3.7,'gothic')
    s.win(Bk,0.5,1.1,0.2,2.6,'door')
    # Stage 3: materials/refinement (porches attached, documented features only)
    s.box(OX-1.7,OX+1.7,D2+OY,D2+OY+1.7,0,0.3,mat='trim')
    for u in (-1.45,1.45): s.column(OX+u,D2+OY+1.45,0.3,3.15,0.14)
    s.roof_gable(OX-1.9,OX+1.9,D2+OY,D2+OY+1.85,3.15,3.95,axis='v',over=0.15)
    s.box(OX-0.09,OX+0.09,D2+OY+0.1,D2+OY+0.28,TOTAL-0.1,TOTAL+1.25,mat='accent')  # front-gable cross
    s.box(OX-0.55,OX+0.55,D2+OY+0.1,D2+OY+0.28,TOTAL+0.55,TOTAL+0.75,mat='accent')
    # Stage 5 fix: contributing complex modelled on its own footprints (uv from outlines).
    # 1881 rectory/parish office (named Overture footprint, uv 17.4..28.0 x -2.0..8.6):
    # 1.5-storey adobe, gable roof, 2 dormers, full-width porch + upper veranda (photos 1-3)
    s.walls(17.4,28.0,-2.0,8.6,0,4.4)
    s.roof_gable(17.4,28.0,-2.0,8.6,4.4,6.6,axis='u',over=0.35)
    RF=((17.4,-2.0),(28.0,-2.0))
    s.win(RF,0.5,1.1,0.2,2.6,'door')
    for t in (0.2,0.8): s.win(RF,t,0.95,0.95,2.6); s.win(RF,t,0.95,3.0,4.25)
    for t in (0.25,0.5,0.75):
        s.win(((28.0,-2.0),(28.0,8.6)),t,0.9,0.95,2.6)
        s.win(((17.4,8.6),(17.4,-2.0)),t,0.9,0.95,2.6)
    s.box(17.6,27.8,-3.9,-2.0,0,0.3,mat='trim')
    for u in (18.1,20.6,23.1,25.6,27.5): s.column(u,-3.65,0.3,3.15,0.12)
    s.box(17.6,27.8,-3.9,-2.0,3.15,3.35,mat='trim')  # veranda floor
    s.rail(((17.7,-3.8),(27.7,-3.8)),3.35,4.15,n=15)
    s.roof_shed_v(17.5,27.9,-4.0,-2.0,4.55,5.05,over=0.12)
    for du in (19.8,25.4): s.dormer(du,-0.6,'S',4.75,w=1.1,h=1.25,depth=1.5)
    # 1882 Old Church / parish hall (unnamed candidate footprint east, identity_held for
    # this footprint; uv -50.8..-35.4 x -20.5..-8.6): 1-storey, high gable, gothic windows
    s.walls(-50.8,-35.4,-20.5,-8.6,0,3.9)
    s.roof_gable(-50.8,-35.4,-20.5,-8.6,3.9,6.4,axis='u',over=0.4)
    HF=((-35.4,-20.5),(-35.4,-8.6))
    s.win(HF,0.5,1.5,0.2,3.3,'gothic')
    for t in (0.18,0.82): s.win(HF,t,0.8,1.2,3.3,'gothic')
    for t in (0.16,0.38,0.62,0.84):
        s.win(((-50.8,-8.6),(-35.4,-8.6)),t,0.85,1.2,3.3,'gothic')
        s.win(((-35.4,-20.5),(-50.8,-20.5)),t,0.85,1.2,3.3,'gothic')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.4m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
