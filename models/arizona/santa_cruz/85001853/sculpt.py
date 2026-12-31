#!/usr/bin/env python3
"""Dunbar, George, House (85001853), 118 Sierra, Nogales.
Evidence read/viewed: NPS Text inventory form + Photos PDF photo viewed. c.1918 George Dunbar House, 1-story 45x30ft Bungalow, concrete-brick stucco, gable roof rolled sheathing, exposed rafters, central arched paneled entry door, entry porch on piers (photo: wide porch, low hip/gable roof, cypress row), 1/1 wood double-hung windows.
MATCH: identity_held fragmented: chosen e3aa2457 score39.6 dist0.4m area61.4m2 is primary fragment; near-tied fragments e541a602 (38.6m2) and 69b680f7 (47.4m2) listed in FOOTPRINTS, together ~147m2 vs documented 45x30ft=125m2. Larger 429.9m2 L-shaped candidate NW rejected. House block modelled spanning fragment cluster, openings on its walls only.
Frame: u at 42deg, modelled block u[-3,10] v[-2,7] m about anchor;
openings placed only on modelled wall segments below, never on footprint bbox.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001853"; NAME='Dunbar, George, House'; GERS="e3aa2457-153e-4b22-a0bb-89609518d8bd"
ANG=42; EAVE=3.4; TOTAL=5.2
WALL=[0.84, 0.78, 0.68, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.32, 0.27, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-110.93673508,31.34294375)
FOOTPRINTS=[{'gersId': 'e3aa2457-153e-4b22-a0bb-89609518d8bd', 'version': 1, 'outline': [[-110.9367288, 31.3428937], [-110.9366764, 31.3429416], [-110.9367414, 31.3429938], [-110.9367937, 31.3429459], [-110.9367288, 31.3428937]]}, {'gersId': 'e541a602-f83f-449c-914c-e01974d87d2b', 'version': 1, 'outline': [[-110.9367386, 31.3429851], [-110.9366693, 31.3430402], [-110.9367, 31.3430687], [-110.9367694, 31.3430136], [-110.9367386, 31.3429851]]}, {'gersId': '69b680f7-32d5-467c-8542-9382ecd8154e', 'version': 1, 'outline': [[-110.9366689, 31.3429472], [-110.9366187, 31.3429808], [-110.9366695, 31.3430367], [-110.9367197, 31.3430031], [-110.9366689, 31.3429472]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002a4e5a5df3bb5bc02381abe1c7573f40d73b9281f2bb5bc01b704c05cb573f40cb733392f3bb5bc013bb1171ce573f405326906df4bb5bc01bcc704dcb573f402a4e5a5df3bb5bc02381abe1c7573f40",-110.93673508,31.34294375)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-3,10,-2,7
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.55)
    s.roof_hip(-1,8,-4.6,V0,2.75,3.7,1.7,over=0.3)  # wide low hip porch roof (photo), not flat slab
    # Stage 2
    s.win(Bk,0.5,1.15,0.15,2.75,'arch')
    for t in (0.16,0.84): s.win(Bk,t,1.05,1.1,2.75)
    for seg in (Lf,Rt):
        for t in (0.32,0.68): s.win(seg,t,0.95,1.1,2.7)
    for t in (0.3,0.7): s.win(F,t,0.95,1.1,2.7)
    # Stage 3
    for u in (-0.6,2.2,5.0,7.6): s.box(u-0.28,u+0.28,-4.55,-3.95,0,2.75,mat='wall')
    s.rail(((-1,-4.55),(8,-4.55)),0.55,1.05,n=10)
    s.band(U0,U1,V0,V1,3.18,3.4,mat='trim',off=0.1)
    s.brackets(Bk,3.35,n=9); s.brackets(F,3.35,n=9)  # exposed rafter tails
    s.chimney(7.5,4.5,4.2,5.9,0.6)
    s.steps(Bk,0.5,w=1.9,top=0.3,n=2)
    # Stage 5 fix: see README fix round (judge largest discrepancy)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.4m one-story, gable total 5.2m photo proportion.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
