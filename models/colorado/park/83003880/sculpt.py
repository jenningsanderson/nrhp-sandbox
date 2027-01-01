#!/usr/bin/env python3
"""Como Roundhouse, Railroad Depot and Hotel Complex (83003880), Off U.S. 285, Como, Colorado.
Evidence: Nomination + Photo 1 hotel viewed: complex = rusticated stone roundhouse six arch stalls 125x62ft, Georgian Revival hotel two 2-story brick sections central 1-story wing hipped roofs six chimneys, one-story frame depot. Modelled matched footprint section only.
MATCH: score56 dist14m 176m2/18.1x9.7m (hotel/depot section); named roundhouse 775m2 at 97m is separate complex building, not this footprint — flagged complex partial.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.2deg, W=18.1m D=9.7m centred CU=0.0 CV=0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83003880"; NAME='Como Roundhouse, Railroad Depot and Hotel Complex'; GERS="2af40ea8-7847-4615-9bf7-96824125d1af"
ANG=0.2; EAVE=6.6; TOTAL=9.8; W=18.1; D=9.7; CU=0.0; CV=0.0
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='brick'
ANCHOR=(-105.8921694,39.31682995)
FOOTPRINTS=[
 {'gersId': '2af40ea8-7847-4615-9bf7-96824125d1af', 'version': 2, 'outline': [[-105.8922749, 39.3168733], [-105.8922745, 39.316786], [-105.8920639, 39.3167866], [-105.8920643, 39.3168739], [-105.8922749, 39.3168733]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ABA22E081B795AC0E03CE64D8FA84340812381061B795AC053EA92718CA843404D1C2F9317795AC0D0679B768CA84340779BDC9417795AC05DBAEE528FA84340ABA22E081B795AC0E03CE64D8FA84340",-105.8921694,39.31682995)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,3.4,over=0.4)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=4; SB=3
    for i,(h0,h1) in enumerate([(0.9, 2.75), (4.3, 6.05)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'rect')
            s.win(Bk,t,1.05,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'rect')
            s.win(Rt,t,1.05,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.chimney(CU-W2+2,CV,8.4,10.8,0.75); s.chimney(CU+W2-2,CV,8.4,10.8,0.75)
    s.box(CU+W2,CU+W2+5,CV-3,CV+3,0,3.4,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 2.58m is wing height rejected; 2-story section form.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
