#!/usr/bin/env python3
"""US Post Office--Trinidad Main (86000188), 301 E. Main St., Trinidad, Colorado.
Evidence: Nomination + Photo 1 viewed: Beaux-Arts one-story full basement brick post office metal hipped roof, massive Ionic portico four smooth columns pediment bullseye dentils, arched windows brick arches oversized keystones, granite foundation/steps, pilasters.
MATCH: assumptive nearest score32 dist8m name Trinidad Post Office 580m2; flagged <34 name convergence.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -68.6deg, W=30.5m D=23.8m centred CU=3.55 CV=-2.92 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86000188"; NAME='US Post Office--Trinidad Main'; GERS="dabd1f91-f7c2-4560-8c82-4c3455a5091b"
ANG=-68.6; EAVE=6.2; TOTAL=8.8; W=30.5; D=23.8; CU=3.55; CV=-2.92
WALL=[0.6, 0.38, 0.31, 1]; ROOF=[0.45, 0.52, 0.5, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE='brick'
ANCHOR=(-104.5031030625,37.1697813125)
FOOTPRINTS=[
 {'gersId': 'dabd1f91-f7c2-4560-8c82-4c3455a5091b', 'version': 3, 'outline': [[-104.5031226, 37.1698881], [-104.5033065, 37.1698311], [-104.5031815, 37.1695749], [-104.5029927, 37.1696334], [-104.5030727, 37.1697972], [-104.5030116, 37.1698161], [-104.5030355, 37.1698651], [-104.5031014, 37.1698446], [-104.5031226, 37.1698881]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000003938222933205AC063BDACE4BE9542404F57772C36205AC0FF2B8606BD954240F19C2D2034205AC07ADC5CA1B49542401C284B0831205AC097A7188CB6954240AB80D65732205AC0E77926EABB9542408DE0905731205AC0C9EAB188BC954240874ECFBB31205AC0AB9DBC23BE95424099E436D032205AC07B33C577BD9542403938222933205AC063BDACE4BE954240",-104.5031030625,37.1697813125)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,5,over=0.4)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=4
    for i,(h0,h1) in enumerate([(0.9, 5.65)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'arch')
            s.win(Bk,t,1.05,h0,h1,'arch')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'arch')
            s.win(Rt,t,1.05,h0,h1,'arch')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.box(CU-6,CU+6,CV+D2,CV+D2+3.2,6.0,6.5,mat='trim')
    s.roof_gable(CU-6,CU+6,CV+D2,CV+D2+3.2,6.5,8.4,axis='u',over=0.2)
    for u in (CU-5,CU-1.8,CU+1.8,CU+5): s.column(u,CV+D2+2.7,0.8,6.0,0.32)
    s.steps(F,0.5,w=5.0,top=0.8,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 5.86m ~eave; hip total form.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
