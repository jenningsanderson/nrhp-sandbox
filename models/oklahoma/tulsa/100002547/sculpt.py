#!/usr/bin/env python3
"""Vernon A.M.E. Church (100002547), 311 N Greenwood Ave., Tulsa.
Evidence: 1919-28 Classical Revival brick church facing west, identical corner facade towers with metal arched hipped roofs/finials/dentil eaves, tripartite entry with engaged Ionic columns, entablature 'VERNON A.M.E. CHURCH', stone balustrade/pediment, stained-glass 1/1 windows, metal front-gable roof, T-shaped neon sign, 1959 education wing. Text read; Photos not digitized.
MATCH: score113.6 point-in-footprint name Vernon AME Church 961m2 incl wing. Score 113.6, dist 0.0m, area 961m2, candidate name 'Vernon AME Church'. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 89.8deg, u -16.0..15.9m, v -12.6..20.4m, front facade at +v. Fill ratio 0.92.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100002547"; NAME='Vernon A.M.E. Church'; GERS="9c98e967-a744-4a6f-b4f5-3d54b4e35d01"
ANG=89.79; EAVE=12.0; TOTAL=13.0
U0=-15.95; U1=15.90; V0=-12.63; V1=20.35
WALL=[0.56, 0.3, 0.22, 1]; ROOF=[0.32, 0.34, 0.36, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-95.98618260,36.16161052)
FOOTPRINTS=[{'gersId': '9c98e967-a744-4a6f-b4f5-3d54b4e35d01', 'version': 2, 'outline': [[-95.9860414, 36.1617539], [-95.9864044, 36.161755], [-95.9864097, 36.1614669], [-95.9860979, 36.1614674], [-95.9860992, 36.1616093], [-95.986043, 36.1616106], [-95.9860414, 36.1617539]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000002260634d1bff57c00f400f5ab41442405aa8eb3f21ff57c0747b4963b4144240427d265621ff57c0797187f2aa144240e0c95d3a1cff57c0612fb9f6aa14424027a7d13f1cff57c05f1d119daf144240c85c19541bff57c0eed7f8a7af1442402260634d1bff57c00f400f5ab4144240",-95.98618260,36.16161052)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
cx=(U0+U1)/2; cy=(V0+V1)/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.32)
    # Stage 2: openings/bay rhythm
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(F,t,1.2,1.0,3.8,'arch')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Bk,t,1.2,1.0,3.8,'arch')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Lf,t,1.2,1.0,3.8,'arch')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Rt,t,1.2,1.0,3.8,'arch')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(F,t,1.2,4.8,7.8,'arch')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Bk,t,1.2,4.8,7.8,'arch')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Lf,t,1.2,4.8,7.8,'arch')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Rt,t,1.2,4.8,7.8,'arch')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(F,t,1.1,8.6,11.2,'arch')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Bk,t,1.1,8.6,11.2,'arch')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Lf,t,1.1,8.6,11.2,'arch')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Rt,t,1.1,8.6,11.2,'arch')
    # Stage 3: materials/refinement/features
    for u in (U0+2.6,U1-2.6):
     s.box(u-2.4,u+2.4,V1-2.2,V1+1.2,0,14.2,mat='wall')
     s.pyramid(u,V1-0.5,2.75,2.05,14.2,16.4)
     s.column(u,V1-0.5,16.4,17.3,0.09,mat='trim')
    s.box(cx-4.2,cx+4.2,V1,V1+1.0,4.1,5.0,mat='trim')
    for t in (0.44,0.56): s.win(F,t,1.7,0.2,3.9,'door')
    for u in (cx-3.4,cx+3.4): s.column(u,V1+0.7,0,4.1,0.28)
    s.box(cx-0.25,cx+0.25,V1+0.8,V1+1.05,5.2,8.6,mat='accent')
    s.box(cx-1.7,cx+1.7,V1+0.8,V1+1.05,7.6,8.15,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12.0m/total 13.0m from nomination stories/form + photo proportion; Overture height 4.262468338012695.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if False else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
