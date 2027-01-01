#!/usr/bin/env python3
"""Melvin School (84000790), 4950 S. Laredo St., Aurora, Colorado.
Evidence: Nomination + Photo 1 viewed: 1922 one-story rectangular 60x25ft school central projecting vestibule 10x17ft, nine bays main facade double-door entry, rear six bays, cedar shingle high gable projecting rafters, narrow white clapboard, square belfry with bell above entry, 1/1 windows dark green trim.
MATCH: name-convergence: exact name Melvin School score25 dist55m (moved/recreated setting, point off), 189m2/19.6x11.7m vs documented 155m2+vestibule; huge Laredo/Smoky Hill school footprints explicitly rejected. Flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 88.6deg, W=19.6m D=11.7m centred CU=0.0 CV=1.41 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84000790"; NAME='Melvin School'; GERS="2a5e8634-7984-44a3-b7f3-ae319eca8cce"
ANG=88.6; EAVE=3.6; TOTAL=6.2; W=19.6; D=11.7; CU=0.0; CV=1.41
WALL=[0.9, 0.88, 0.84, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.25, 0.4, 0.32, 1]; TEXTURE='wood'
ANCHOR=(-104.803517075,39.626696725)
FOOTPRINTS=[
 {'gersId': '2a5e8634-7984-44a3-b7f3-ae319eca8cce', 'version': 2, 'outline': [[-104.8034979, 39.626785], [-104.8035991, 39.6267869], [-104.8036046, 39.6266098], [-104.8035033, 39.626608], [-104.8035014, 39.6266692], [-104.8034661, 39.6266685], [-104.8034644, 39.6267229], [-104.8034998, 39.6267235], [-104.8034979, 39.626785]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000E6B974826C335AC0CA4FAA7D3AD043401566EB2A6E335AC0D6879A8D3AD0434092FAFC416E335AC0322DFBBF34D0434099EE1A996C335AC0BBB4E1B034D0434093D222916C335AC08BB443B236D0434075BC13FD6B335AC0797764AC36D043400460F2F56B335AC0BF93BB7438D04340ECD56C8A6C335AC03C11C47938D04340E6B974826C335AC0CA4FAA7D3AD04340",-104.803517075,39.626696725)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=9; SB=1
    for i,(h0,h1) in enumerate([(0.9, 3.05)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,0.9,h0,h1,'rect')
            s.win(Bk,t,0.9,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,0.9,h0,h1,'rect')
            s.win(Rt,t,0.9,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.box(CU-1.6,CU+1.6,CV+D2,CV+D2+2.2,0,3.2,mat='wall')
    s.roof_gable(CU-1.6,CU+1.6,CV+D2,CV+D2+2.2,3.2,4.6,axis='v',over=0.2)
    s.box(CU-0.55,CU+0.55,CV+D2-0.6,CV+D2+0.5,5.4,6.7,mat='trim')
    s.pyramid(CU,CV+D2-0.05,0.75,0.75,6.7,7.6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 3.66m ~eave; total ridge 6.2 belfry above.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
