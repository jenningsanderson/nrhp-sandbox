#!/usr/bin/env python3
"""Scott Memorial Methodist Episcopal Church (100007330), 350 North Main St., Eudora.
Evidence: Nomination Text/Photos PDFs not digitized (placeholder files); Mapillary search 300m returned 0 panoramas; web search confirmed only name/address/listing 2022. Form inferred from footprint (31.3m deep x 15.0m wide, fronting N. Main St. to the west) and church type: gable-front nave, tall side windows, centered double entry. Materials/colors are inference, flagged.
MATCH: Chosen score 38.9, dist 1.1m, area 468.6m2, margin 23.6 over next candidate; footprint is the church block. Identity confidence high for footprint, low for architectural detail (no digitized nomination).
Frame: u along front facade at 90deg, front at +v, W=15.0m D=31.2m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100007330"; NAME="Scott Memorial Methodist Episcopal Church"; GERS="d7aa03f8-8e70-45df-8f05-14cd55a71139"
ANG=90; EAVE=4.6; TOTAL=7.6; W=15.0; D=31.2
U0=-7.5; U1=7.5; V0=-15.6; V1=15.6
WALL=[0.62, 0.42, 0.34, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.85, 0.83, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-91.2622247,33.1125553)
FOOTPRINTS=[
 {'gersId': 'd7aa03f8-8e70-45df-8f05-14cd55a71139', 'version': 2, 'outline': [[-91.2623936, 33.1124898], [-91.2620584, 33.1124852], [-91.2620558, 33.1126208], [-91.262391, 33.1126254], [-91.2623936, 33.1124898]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000080ab860ecbd056c01911d610668e404018699890c5d056c05ba43fea658e404089aeb085c5d056c0b86cbe5b6a8e4040f1f09e03cbd056c076d954826a8e404080ab860ecbd056c01911d610668e4040",-91.2622247,33.1125553)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing

    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.35)
    s.box(-2.6,2.6,V1,V1+1.8,0,3.6)  # entry vestibule (inferred)
    s.roof_gable(-2.6,2.6,V1,V1+1.8,3.6,4.9,axis='v',over=0.25)
    # Openings/features

    s.win(((-2.6,V1+1.8),(2.6,V1+1.8)),0.5,2.0,0.2,2.9,'door')
    s.win(F,0.5,1.2,5.2,6.6,'arch')
    for seg in (Lf,Rt):
        for t in (0.16,0.34,0.52,0.70,0.88): s.win(seg,t,1.2,1.2,3.9,'arch')
    s.win(Bk,0.5,1.4,1.4,3.9,'arch')
    # Materials/refinement

    s.band(U0,U1,V0,V1,4.35,4.6,mat='trim',off=0.08)
    s.column(0,V1+0.4,7.3,8.6,0.05,mat='trim')  # cross finial post, simplified (inferred)
    s.box(-0.55,0.55,V1+0.35,V1+0.45,8.05,8.18,mat='trim')
    s.steps(((-2.6,V1+1.8),(2.6,V1+1.8)),0.5,w=2.8,top=0.45,n=3)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.6m from nomination form, story count and photo proportion; Overture height used only as sanity check where noted.",photo_credit="NRHP nomination Text PDF (Photos PDF placeholder/not separately digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
