#!/usr/bin/env python3
"""US Post Office--Valley City, 149 NE. Third St., Valley City.
Evidence: US Post Office, 149 NE Third St, Valley City. Section 7 + Photos 1-3: Classical Revival dark red wire-faced brick, limestone portico/entablature/cornice/parapet coping/water table/sills, one story over raised basement, symmetrical south facade with slightly projecting portico and ten giant-order Doric limestone columns, large windows between columns, dentilled cornice, rear workroom/dock north. Footprint named USPS, T-plan; assumptive nearest 13m.
Match: assumptive nearest 13.0m (score 27); Overture name USPS, T-plan converges. GERS 8218c5e8-1253-40db-b2d6-61bec5d93c74 v2, score 27.0, 13.0m from NRHP point, 668.0m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-98.00204067499999, 46.925562025), never the NRHP point. Frame u at 0deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='89001758'; NAME='US Post Office--Valley City'; GERS='8218c5e8-1253-40db-b2d6-61bec5d93c74'
ANG=0; EAVE=7.2; TOTAL=8.4
WALL=[0.52, 0.3, 0.25, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE='brick'
ANCHOR=(-98.00204067499999,46.925562025)
FOOTPRINTS=[
 {"gersId": '8218c5e8-1253-40db-b2d6-61bec5d93c74', "version": 2, "outline": [[-98.0022252, 46.9255379], [-98.0022472, 46.9255375], [-98.0022422, 46.9254154], [-98.0018305, 46.9254232], [-98.0018355, 46.9255453], [-98.001858, 46.9255449], [-98.0018603, 46.9256016], [-98.0019873, 46.9255992], [-98.0019904, 46.9256747], [-98.0020935, 46.9256728], [-98.0020904, 46.9255972], [-98.0022276, 46.9255946], [-98.0022252, 46.9255379]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d000000884e2a75248058c0b1daa106787647407ca070d1248058c05ddc460378764740f3ea77bc248058c07d1b070374764740a968acfd1d8058c0d67a754474764740321ea5121e8058c0b73bb544787647401a4f04711e8058c0633d5a41787647404aeaa97a1e8058c00990fc1c7a7647407820578f208058c0159ada087a764740fbb9579c208058c0089e31827c7647403082c64c228058c0fc6541727c764740ade8c53f228058c074a213f87976474082493b7f248058c0562d44e279764740884e2a75248058c0b1daa10678764740',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-15.5,15.8,-16,4,0,7.2)
    s.box(-15.5,15.8,-16,4,7.2,7.45,mat="roof")
    s.walls(-4,4,4,12.5,0,6.2)
    s.box(-4,4,4,12.5,6.2,6.45,mat="roof")

def identity(s):
    row(s,((-15.5,-16),(15.8,-16)),[0.1,0.22,0.34,0.66,0.78,0.9],1.8,2.2,6.2)
    s.win(((-15.5,-16),(15.8,-16)),0.5,2.4,0.5,4.8,"door")
    for seg in [((15.8,-16),(15.8,4)),((-15.5,4),(-15.5,-16))]:
        row(s,seg,[0.3,0.6,0.88],1.7,2.2,6.0)
    row(s,((4,12.5),(-4,12.5)),[0.3,0.7],1.8,2.0,5.2)

def finish(s):
    s.band(-15.5,15.8,-16,4,6.65,7.25,mat="trim",off=0.16)
    s.band(-15.5,15.8,-16,4,1.7,2.0,mat="trim",off=0.09)
    for u in [-13.5,-10.5,-7.5,-4.5,-1.5,1.5,4.5,7.5,10.5,13.5]:
        s.column(u,-16.7,0.6,7.0,0.34)
    s.box(-15.5,15.8,-17.1,-16.3,7.0,7.7,mat="trim")
    s.steps(((-15.5,-16),(15.8,-16)),0.5,w=4.4,top=0.7,n=4)
    s.box(-0.8,0.8,5.5,7.1,6.45,8.2,mat="wall")

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m tall story + basement, parapet 8.4m; Overture height 6.20m mean.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
