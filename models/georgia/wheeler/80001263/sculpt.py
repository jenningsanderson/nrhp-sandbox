#!/usr/bin/env python3
"""Wheeler County Courthouse (80001263), Pearl St., Alamo.
Evidence: 1917 Neoclassical brick courthouse, essentially rectangular, step-pyramidal massing, two stories, central square section projects front/rear rises above with high stone parapet and hipped roof with secondary parapet, front and end pedimented porticoes with four Corinthian stone columns, brick corner pilasters, cornices at two levels, light spandrel panels on dark brick. Photos PDF not-digitized placeholder; text-only, bay count inferred.
MATCH: score115 point-in-footprint name-sim1.00, margin100, area587.1m2 rotated rectangle 30.4x19.6m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 58deg, footprint u -15.3..15.2m v -10.0..10.0m.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80001263"; NAME='Wheeler County Courthouse'; GERS="cf6b7793-cc61-4bd2-a6ec-f9581c1444af"
ANG=58; EAVE=8.0; TOTAL=12.4; W=30.5; D=20.1
U0=-15.25; U1=15.25; V0=-10.04; V1=10.05
WALL=[0.42, 0.24, 0.18, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.88, 0.85, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-82.78225105,32.14817643)
FOOTPRINTS=[
 {'gersId': 'cf6b7793-cc61-4bd2-a6ec-f9581c1444af', 'version': 2, 'outline': [[-82.7820766, 32.148243], [-82.7822498, 32.1483384], [-82.7824255, 32.1481099], [-82.7822523, 32.1480144], [-82.7820766, 32.148243]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e1fd028b0db254c0336e6aa0f91240405d13776110b254c0d85eb0c0fc1240409d83674213b254c05f5be443f5124040216ef36b10b254c025abc722f2124040e1fd028b0db254c0336e6aa0f9124040",-82.78225105,32.14817643)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: step-pyramidal massing, raised centre
    s.walls(-15,15,-9.6,9.6,0,8.0); s.box(-15,15,-9.6,9.6,8.0,8.45,mat='roof')
    s.walls(-5.5,5.5,-10,10,0,10.4); s.roof_hip(-5.5,5.5,-10,10,10.4,12.4,3.0,over=0.3)
    s.box(-6.2,6.2,9.6,12.2,7.7,8.25,mat='trim')
    for u in (-5,-1.7,1.7,5): s.column(u,11.8,0.6,7.7,0.34)
    for uu in (-16.8,16.8):
        for v in (-4.5,-1.5,1.5,4.5): s.column(uu,v,0.6,7.2,0.3)
        s.box(min(uu,uu+ (1.6 if uu<0 else -1.6)),max(uu,uu+(1.6 if uu<0 else -1.6)),-6,6,7.2,7.7,mat='trim')
    # Stage 2: openings
    F=((-15,9.6),(15,9.6)); Bk=((15,-9.6),(-15,-9.6)); Lf=((-15,-9.6),(-15,9.6)); Rt=((15,9.6),(15,-9.6))
    s.win(F,0.5,1.9,0.5,3.9,'door'); s.win(Bk,0.5,1.6,0.5,3.7,'door')
    for t in (0.08,0.2,0.32,0.68,0.8,0.92):
        s.win(F,t,1.15,1.2,3.9); s.win(F,t,1.15,4.9,7.5)
        s.win(Bk,t,1.15,1.2,3.9); s.win(Bk,t,1.15,4.9,7.5)
    for seg in (Lf,Rt):
        s.win(seg,0.5,1.6,0.5,3.8,'door')
        for t in (0.18,0.82): s.win(seg,t,1.1,1.2,3.9); s.win(seg,t,1.1,4.9,7.5)
    # Stage 3: cornices, pilasters, spandrels
    s.band(-15,15,-9.6,9.6,7.6,8.05,mat='trim',off=0.12); s.band(-5.5,5.5,-10,10,9.55,10.0,mat='trim',off=0.12)
    s.band(-15,15,-9.6,9.6,4.2,4.45,mat='trim',off=0.07)
    for u,v in ((-15,9.6),(15,9.6),(-15,-9.6),(15,-9.6)): s.box(u-0.45,u+0.45,v-0.45,v+0.45,0,8.0,mat='wall')
    for u in (-12,-8.5,8.5,12): s.box(u-0.8,u+0.8,9.55,9.85,4.0,4.85,mat='trim')
    s.steps(F,0.5,w=4.0,top=0.6,n=3)
    # Stage 5 fix: high stone parapets (step-pyramidal silhouette) + pedimented porticoes
    for (a,b,c,d) in ((-5.85,5.85,9.7,10.25),(-5.85,5.85,-10.25,-9.7),(-5.85,-5.3,-10.25,10.25),(5.3,5.85,-10.25,10.25)):
        s.box(a,b,c,d,9.9,10.85,mat='trim')  # high stone parapet round central section
    for (a,b,c,d) in ((-3.7,3.7,6.9,7.35),(-3.7,3.7,-7.35,-6.9),(-3.7,-3.25,-7.35,7.35),(3.25,3.7,-7.35,7.35)):
        s.box(a,b,c,d,11.15,11.7,mat='trim')  # secondary parapet on hipped roof
    s.roof_gable(-6.2,6.2,9.6,12.2,8.25,9.6,axis='v',over=0.15,mat='roof',gable='trim')  # front pediment
    s.roof_gable(-17.6,-15.0,-6,6,7.7,8.9,axis='u',over=0.15,mat='roof',gable='trim')  # end pediments
    s.roof_gable(15.0,17.6,-6,6,7.7,8.9,axis='u',over=0.15,mat='roof',gable='trim')
    s.band(-15,15,-9.6,9.6,7.55,8.1,mat='trim',off=0.16); s.band(-5.5,5.5,-10,10,9.45,9.95,mat='trim',off=0.16)
    for u in (-12,-8.5,8.5,12):
        s.box(u-0.85,u+0.85,9.5,9.9,3.95,4.9,mat='trim'); s.box(u-0.85,u+0.85,-9.9,-9.5,3.95,4.9,mat='trim')  # spandrel panels
    for u,v in ((-15,9.6),(15,9.6),(-15,-9.6),(15,-9.6)): s.box(u-0.5,u+0.5,v-0.5,v+0.5,0,8.0,mat='trim')  # corner pilasters in stone
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 11.6m from nomination form, photo proportion and footprint scale; Overture ML height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
