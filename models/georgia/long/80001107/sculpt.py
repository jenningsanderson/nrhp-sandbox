#!/usr/bin/env python3
"""Long County Courthouse (80001107), GA 99, Ludowici.
Evidence: 1926 Neoclassical brick courthouse, essentially rectangular/box-like, two stories, central section projecting slightly forward+rearward flanked by wings, front central two-story pedimented portico with Tuscan columns, rear ell from one wing. Photos PDF NOT digitized - text-only.
MATCH: chosen GERS db284d48-27d0-446d-ad35-4a5181b9aa73 v4, score 90.0, dist 0.0m, area 494.5m2. Margin 51.5 over next candidate; evidence ['point-in-footprint', 'dist 0.0m']; name=None.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=22.9m at -148.5deg, v=21.6m, front +v.
No procedural generator; explicit dimensions/features from evidence above. Gaps: Text-only; roof form inferred Neoclassical hip; footprint irregular (wings/ell) scaled rectangle+projections."""
import math, sys
from pathlib import Path
REF="80001107"; NAME="Long County Courthouse"; GERS="db284d48-27d0-446d-ad35-4a5181b9aa73"
ANG=-148.54; EAVE=7.3; TOTAL=9.6; W=22.94; D=21.55
WALL=[0.56, 0.34, 0.28, 1]; ROOF=[0.4, 0.41, 0.43, 1]; ACCENT=[0.2, 0.24, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-81.74140533,31.70774053)
FOOTPRINTS=[{'gersId': 'db284d48-27d0-446d-ad35-4a5181b9aa73', 'version': 4, 'outline': [[-81.7414681, 31.7076497], [-81.741435, 31.707667], [-81.7413979, 31.7076157], [-81.7411801, 31.7077298], [-81.741234, 31.7078043], [-81.741334, 31.7077519], [-81.7414262, 31.7078793], [-81.741546, 31.7078165], [-81.7415004, 31.7077537], [-81.7415316, 31.7077374], [-81.7414681, 31.7076497]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000bf219e36746f54c03386de8728b53f400647c9ab736f54c05c751daa29b53f40ad742d10736f54c0dba2714d26b53f408b7ca87e6f6f54c09567b9c72db53f40bb2bbb60706f54c0da77a0a932b53f406c5a2904726f54c08f2e803a2fb53f407259e086736f54c0ef03eb9337b53f40b29e5a7d756f54c0b6114f7633b53f4024fe17be746f54c07d1fb3582fb53f40d6bcf440756f54c0f4273b472eb53f40bf219e36746f54c03386de8728b53f40",-81.74140533,31.70774053)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # Stage 5 fix: massing inside outline extents (wings recessed, centre projects, ell within envelope); hip roof is inference (text silent)
    s.walls(-W2,-W*0.19,-D2*0.78,D2*0.78,0,EAVE); s.walls(W*0.19,W2,-D2*0.78,D2*0.78,0,EAVE)
    s.walls(-W*0.19,W*0.19,-D2,D2,0,EAVE); s.walls(W*0.22,W2,-D2,-D2*0.78,0,EAVE*0.82)
    s.roof_hip(-W2,-W*0.19,-D2*0.78,D2*0.78,EAVE,TOTAL,2.6,over=0.4); s.roof_hip(W*0.19,W2,-D2*0.78,D2*0.78,EAVE,TOTAL,2.6,over=0.4)
    s.roof_hip(-W*0.19,W*0.19,-D2,D2,EAVE,TOTAL+0.2,2.2,over=0.4); s.roof_hip(W*0.22,W2,-D2,-D2*0.78,EAVE*0.82,EAVE*0.82+1.1,1.4,over=0.3)
    # Stage 2: openings/features
    Fw=((-W2,D2*0.78),(W2,D2*0.78))  # recessed wing front plane
    for t in (0.09,0.21,0.33,0.67,0.79,0.91):
        s.win(Fw,t,1.1,1.2,3.3); s.win(Fw,t,1.1,4.5,6.7)
    Fc=((-W*0.19,D2),(W*0.19,D2)); s.win(Fc,0.5,2.0,0.2,3.5,'door'); s.win(Fc,0.5,1.4,4.5,6.7)
    Lm=((-W2,-D2*0.78),(-W2,D2*0.78)); Rm=((W2,D2*0.78),(W2,-D2*0.78))
    for t in (0.25,0.5,0.75):
        s.win(Lm,t,1.1,1.2,3.3); s.win(Lm,t,1.1,4.5,6.7); s.win(Rm,t,1.1,1.2,3.3); s.win(Rm,t,1.1,4.5,6.7)
    s.win(((-W*0.19,-D2),(W*0.19,-D2)),0.5,1.8,0.2,3.3,'door')
    # Stage 3: materials/refinement
    for u in (-3.4,-1.15,1.15,3.4): s.column(u,D2+2.7,0.3,EAVE-0.6,0.28)
    s.box(-4.4,4.4,D2+0.6,D2+3.1,EAVE-0.6,EAVE,mat='trim'); s.pyramid(0,D2+1.85,4.4,1.25,EAVE,EAVE+1.5,mat='trim')
    s.band(-W2,W2,-D2*0.78,D2*0.78,EAVE-0.35,EAVE,mat='trim',off=0.08); s.steps(((-W*0.19,D2),(W*0.19,D2)),0.5,w=3.2,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.3m/total 9.6m from stories + nomination/photo proportion; Overture height 7.215340614318848 not used as eave.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
