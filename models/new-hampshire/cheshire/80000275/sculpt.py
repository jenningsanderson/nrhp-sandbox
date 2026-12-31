#!/usr/bin/env python3
"""Dublin Town Hall (80000275), NH 101, Dublin. Evidence: NPS nomination Text Section 7 + Photos PDF viewed. 1883 Shingle Style remodelled 1916 Colonial Revival, 2.5-story frame 39x58ft white clapboard; monumental Palladian window second story gable front projecting above entrance on four Doric columns with entablature; semi-octagonal second-story bays with conical roofs both sides; original tower/spire removed in remodel (not modelled). Photo p1 viewed: steep front gable, Palladian window, columned porch, double door with transom, small square windows flanking. MATCH: CONFIDENT: top candidate score 59.3 dist 5.7m, OSM name 'Dublin Town Hall' name-sim 1.00, 237.3m2, 12.1m wide matches 39ft; length incl portico/rear. Rejected Dublin Town Archives candidate SW. Anchor=footprint ring vertex-mean, never NRHP point. Frame u at 0.4deg. No procedural generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="80000275"; NAME="Dublin Town Hall"; GERS="826e9ea8-e3f2-4555-82c2-9414f1c23eb6"
ANG=0.4; EAVE=7.4; TOTAL=11.6
WALL=[0.95, 0.94, 0.9, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-72.060835767,42.905732325)
FOOTPRINTS=[{'gersId': '826e9ea8-e3f2-4555-82c2-9414f1c23eb6', 'version': 2, 'outline': [[-72.0608309, 42.9057861], [-72.0608898, 42.9057832], [-72.0608893, 42.9057773], [-72.0608898, 42.905766], [-72.0608901, 42.9057586], [-72.0608726, 42.9055923], [-72.0608717, 42.9055828], [-72.0607404, 42.9055891], [-72.0607585, 42.9057896], [-72.0607701, 42.905789], [-72.0608063, 42.9057873], [-72.0608197, 42.9057866], [-72.0608309, 42.9057861]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000858549a7e40352c0f05586ccf07345403dea549ee50352c014a232b4f0734540490b3c9ce50352c0c67ab482f07345403dea549ee50352c014eae923f07345409c09979fe50352c00e89d6e5ef7345403d8e3056e50352c03501d072ea73454020306a52e50352c0f9e81e23ea734540f1e2b32be30352c09a0ef857ea7345400f9d9e77e30352c04987e2e9f0734540c70446a8e30352c0cc09dae4f073454002791b40e40352c0ea5097d6f0734540f69c4f78e40352c0d813b8d0f0734540858549a7e40352c0f05586ccf0734540",-72.060835767,42.905732325)
T,_th=uv_transform(ANG)

def massing():
    s=UVSculptor(PTS,T,_th)
    s.walls(-4.3,7.6,-13.0,4.4,0,EAVE)  # main block, north gable front +v
    s.roof_gable(-4.3,7.6,-13.0,4.4,EAVE,TOTAL,axis='v',over=0.4)
    s.walls(-3.0,7.7,-16.3,-13.0,0,3.4)  # rear lower extension in footprint
    s.roof_gable(-3.0,7.7,-16.3,-13.0,3.4,5.0,axis='u',over=0.25)
    s.box(-4.3,7.6,4.4,6.3,4.55,5.05,mat='trim')  # portico entablature
    s.walls(-0.2,3.5,4.4,5.9,5.0,8.6)  # projecting gable-front Palladian bay above portico
    s.roof_gable(-0.2,3.5,4.4,5.9,8.6,10.25,axis='v',over=0.22)
    return s
def openings(s):
    F=((-4.3,4.4),(7.6,4.4)); Lf=((-4.3,-13.0),(-4.3,4.4)); Rt=((7.6,4.4),(7.6,-13.0)); Bk=((7.6,-13.0),(-4.3,-13.0))
    s.win(F,0.5,1.9,0.25,3.1,'door')
    B=((-0.2,5.9),(3.5,5.9))  # Palladian group on projecting bay front
    s.win(B,0.5,1.55,5.3,8.35,'arch')
    for t in (0.16,0.84): s.win(B,t,0.68,5.3,7.55)
    for t in (0.14,0.86):
        s.win(F,t,1.25,1.15,2.9); s.win(F,t,0.85,3.55,4.25)
    for seg in (Lf,Rt):
        for t in (0.18,0.42,0.82):
            s.win(seg,t,0.95,1.25,3.1); s.win(seg,t,0.95,4.6,6.6)
    for t in (0.3,0.7): s.win(Bk,t,0.95,1.3,3.2); s.win(Bk,t,0.95,4.6,6.6)
def refinement(s):
    for u in (-3.9,-0.6,3.9,7.2): s.column(u,6.05,0.25,4.55,0.17)
    s.box(-4.3,7.6,4.4,6.35,0.0,0.25,mat='trim')  # porch deck
    # semi-octagonal side bays, second story, conical roofs
    for cu,sgn in ((-4.3,-1),(7.6,1)):
        s.cyl(cu,-4.3,1.55,3.7,6.9,mat='wall',seg=8)
        s.cone(cu,-4.3,1.85,6.9,8.7,mat='roof',seg=8)
        xo=cu+sgn*1.58  # grouped semi-octagonal bay windows (centre + angled lights)
        s.win(((xo,-5.15),(xo,-3.45)),0.5,0.85,4.6,6.3)
        s.win(((cu+sgn*0.55,-5.75),(xo,-5.15)),0.5,0.7,4.6,6.3)
        s.win(((xo,-3.45),(cu+sgn*0.55,-2.85)),0.5,0.7,4.6,6.3)
    s.band(-4.3,7.6,-13.0,4.4,7.05,7.4,mat='trim',off=0.09)
    s.steps(((-4.3,6.3),(7.6,6.3)),0.5,w=3.0,top=0.3,n=2)

def build():
    s=massing(); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 11.6m from nomination form/dimensions + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
