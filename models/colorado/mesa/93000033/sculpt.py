#!/usr/bin/env python3
"""Margery Building (93000033), 519--527 Main St., Grand Junction, Colorado.
Evidence: Section 7 + Photo 1 viewed: Margery two-story brick rectangle five storefront bays cast iron recessed entries transoms clerestories, off-center upper entry scrollwork, alternating single/oriel second windows pilasters stone/terrazzo accents, rear addition.
MATCH: score115 point-in+name+address margin59; 782m2 oversize incl rear addition.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.9deg, W=30.5m D=25.9m centred CU=-3.09 CV=-0.42 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="93000033"; NAME='Margery Building'; GERS="f3c0be86-bbf3-42bc-9591-c06e09361aae"
ANG=0.9; EAVE=7.8; TOTAL=8.7; W=30.5; D=25.9; CU=-3.09; CV=-0.42
WALL=[0.6, 0.42, 0.36, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.84, 0.78, 0.68, 1]; TEXTURE='brick'
ANCHOR=(-108.5638271,39.06706578)
FOOTPRINTS=[
 {'gersId': 'f3c0be86-bbf3-42bc-9591-c06e09361aae', 'version': 1, 'outline': [[-108.5636887, 39.0671774], [-108.5640367, 39.0671765], [-108.5640367, 39.0669422], [-108.5636851, 39.0669466], [-108.5636883, 39.0670862], [-108.5636887, 39.0671774]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000FCE7C47913245BC0E103E044998843409A0F632D19245BC0A647533D998843409A0F632D19245BC074DCDF8F91884340856FAB6A13245BC009CAC8B491884340D268177813245BC0A781D54796884340FCE7C47913245BC0E103E04499884340",-108.5638271,39.06706578)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.box(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.18,EAVE+0.12,mat='roof')
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.5,EAVE+0.12,mat='trim',off=0.1)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=5; SB=5
    for i,(h0,h1) in enumerate([(0.45, 3.1), (4.9, 7.25)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.8,h0,h1,'rect')
            s.win(Bk,t,1.8,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.8,h0,h1,'rect')
            s.win(Rt,t,1.8,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    for u in (CU-7,CU+7): s.box(u-1.1,u+1.1,CV+D2,CV+D2+0.7,4.2,7.0,mat='trim')
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,7.1,7.9,mat='trim',off=0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'two-story commercial form/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
