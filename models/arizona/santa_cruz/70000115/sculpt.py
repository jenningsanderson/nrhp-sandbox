#!/usr/bin/env python3
"""Old Tubac Schoolhouse (70000115), Address unknown at this time, Tubac.
Evidence read/viewed: NPS Text Section 7 + Photos 1,3 viewed. Adobe 1-story roughly cruciform schoolhouse, long N-S axis ~104ft, short E-W ~63ft, pitched metal-sheet roof, double-hung windows wood trim, front (south) main entry in gable end with small arched vent above, side windows 3+ on long elevation, apartment at far (north) end, small chimney. Original 1885 one-room north portion, additions 1907/1914.
MATCH: Score115.0 point-in-footprint, name-sim 1.00 'Old Tubac Schoolhouse', margin 100.7; footprint 458.1m2 cruciform outline matches documented plan (bbox 32.8x19.6m vs 104x63ft axes incl. yard walls).
Frame: u at 89.9deg, modelled block u[-10,21] v[-4.5,7.5] m about anchor;
openings placed only on modelled wall segments below, never on footprint bbox.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="70000115"; NAME='Old Tubac Schoolhouse'; GERS="6169d5ae-0cb1-4d8c-b9a9-6332b60c1d4a"
ANG=89.9; EAVE=3.6; TOTAL=6.5
WALL=[0.85, 0.78, 0.66, 1]; ROOF=[0.55, 0.56, 0.58, 1]; ACCENT=[0.3, 0.24, 0.18, 1]; TEXTURE="adobe"
ANCHOR=(-111.04680632,31.61200304)
FOOTPRINTS=[{'gersId': '6169d5ae-0cb1-4d8c-b9a9-6332b60c1d4a', 'version': 2, 'outline': [[-111.0468118, 31.6121964], [-111.0468872, 31.6121965], [-111.0468874, 31.6120573], [-111.0469182, 31.6120573], [-111.0469184, 31.6119357], [-111.0468996, 31.6119356], [-111.0468996, 31.611911], [-111.0468996, 31.6119002], [-111.0468341, 31.6119002], [-111.0468141, 31.6119001], [-111.0468141, 31.6119332], [-111.0467597, 31.6119332], [-111.0467334, 31.6119332], [-111.0467334, 31.6119776], [-111.0467119, 31.6119776], [-111.0467119, 31.611996], [-111.0467119, 31.6120144], [-111.0467306, 31.6120144], [-111.0467306, 31.6120488], [-111.0467627, 31.6120488], [-111.0467625, 31.6121964], [-111.0468118, 31.6121964]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000160000004884ebf6fec25bc09bba3ce7b89c3f4077a62b3300c35bc0c539eae8b89c3f400c66023400c35bc02fc786c9af9c3f4094a531b500c35bc02fc786c9af9c3f40296508b600c35bc03fc16ad1a79c3f40830c2e6700c35bc01542bdcfa79c3f40830c2e6700c35bc00a100533a69c3f40830c2e6700c35bc0766ad37da59c3f409bf57354ffc25bc0766ad37da59c3f40781f9100ffc25bc04ceb257ca59c3f40781f9100ffc25bc02d5679a7a79c3f405491651cfec25bc02d5679a7a79c3f40602816aefdc25bc02d5679a7a79c3f40602816aefdc25bc073e26190aa9c3f4061b5e853fdc25bc073e26190aa9c3f4061b5e853fdc25bc0674815c5ab9c3f4061b5e853fdc25bc05aaec8f9ac9c3f403dae57a2fdc25bc05aaec8f9ac9c3f403dae57a2fdc25bc0598eeb3aaf9c3f400dcbfa28fec25bc0598eeb3aaf9c3f40780b2428fec25bc09bba3ce7b89c3f404884ebf6fec25bc09bba3ce7b89c3f40",-111.04680632,31.61200304)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-10,21,-4.5,7.5
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.35)
    s.walls(-2,6,-9,10.5,0,3.3)
    s.roof_gable(-2,6,-9,10.5,3.3,5.4,axis='v',over=0.3)
    # Stage 2
    s.win(Lf,0.5,1.15,0.15,2.6,'door'); s.win(Lf,0.5,0.7,4.5,5.3,'arch')
    for t in (0.12,0.3,0.82,0.94): s.win(F,t,0.95,1.2,2.7)
    for t in (0.15,0.85): s.win(Bk,t,0.95,1.2,2.7)
    s.win(Rt,0.5,1.0,0.15,2.55,'door')
    for seg in (((-2,-9),(6,-9)),((-2,10.5),(6,10.5))):
        for t in (0.3,0.7): s.win(seg,t,0.9,1.2,2.6)
    # Stage 3
    s.chimney(17,1.5,4.6,6.9,0.55)
    s.band(U0,U1,V0,V1,3.35,3.6,mat='trim',off=0.06)
    s.steps(Lf,0.5,w=1.8,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Total 6.5m matches Overture height 6.48m; eave 3.6m photo proportion.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
