#!/usr/bin/env python3
"""Newbury Town House (83003213), Newbury, Orange County, VT.
Evidence: 1839 Newbury Town House, vernacular Greek Revival 3x5 bay 1.5-story clapboard, ~20x50ft, gable roof asphalt, cornice returns, central entrance recessed surround fretwork+bulls-eye corner blocks, double-leaf eight-panel doors, four gable-front windows molded surrounds, plain corner boards/cornice, side windows simple, 2/2 sash (orig 6/6), stone foundation, 1-story rear lean-to vertical board, Scotch Hollow Rd west, cemeteries north/south (Sec.7). Photos 1-2 viewed (front+side looking NE, entrance detail).
Match: assumptive nearest 6.9m score 33.1 (<34) on Scotch Hollow Rd between cemeteries; next candidate 131m rejected.
Footprint problem: assumptive identity (score<34); blob outline 293m2 is ~3x documented 93m2 (canopy/ML merge); documented block modelled inside.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -68.0 deg; front at -v.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent stage-3 judge's largest discrepancy (see JUDGE.md); pending independent re-judge, no score claimed."""
import math, sys
from pathlib import Path
REF='83003213'; NAME='Newbury Town House'; GERS='954553d5-1bd8-4938-8c70-f4965f39ada5'
ANG=-68.0; EAVE=4.2; TOTAL=7.4
WALL=[0.94, 0.93, 0.9]; ROOF=[0.34, 0.35, 0.38]; ACCENT=[0.4, 0.4, 0.42]; TEXTURE='clapboard'
ANCHOR=(-72.12570514464286, 44.10641979464286)
FOOTPRINTS=[
 {'gersId': '954553d5-1bd8-4938-8c70-f4965f39ada5', 'version': 1, 'outline': [[-72.1257941, 44.1063], [-72.1257927, 44.1063004], [-72.1255541, 44.106372], [-72.1255557, 44.1063747], [-72.1255599, 44.106382], [-72.1255619, 44.1063855], [-72.1255673, 44.1063947], [-72.1255714, 44.1064018], [-72.1255747, 44.1064075], [-72.1255777, 44.1064126], [-72.1255821, 44.1064202], [-72.125584, 44.1064234], [-72.1255895, 44.106433], [-72.1255934, 44.1064396], [-72.1255969, 44.1064458], [-72.1255997, 44.1064505], [-72.1256044, 44.1064585], [-72.1256091, 44.1064667], [-72.1256118, 44.1064713], [-72.1256154, 44.1064775], [-72.1256192, 44.106484], [-72.1256217, 44.1064883], [-72.1256221, 44.106489], [-72.1256241, 44.1064883], [-72.1256267, 44.1064876], [-72.125676, 44.1064728], [-72.1256792, 44.1064718], [-72.1256954, 44.106467], [-72.1257017, 44.1064651], [-72.1257132, 44.1064616], [-72.1257168, 44.1064605], [-72.125731, 44.1064563], [-72.1257318, 44.106456], [-72.1257488, 44.1064509], [-72.1257543, 44.1064493], [-72.1257666, 44.1064456], [-72.1257693, 44.1064448], [-72.1257844, 44.1064403], [-72.1257919, 44.106438], [-72.1258022, 44.1064349], [-72.1258069, 44.1064335], [-72.12582, 44.1064296], [-72.1258294, 44.1064268], [-72.1258378, 44.1064242], [-72.1258444, 44.1064223], [-72.1258556, 44.1064189], [-72.1258621, 44.106417], [-72.1258349, 44.1063702], [-72.1258298, 44.1063615], [-72.1258255, 44.106354], [-72.1258224, 44.1063487], [-72.1258192, 44.1063432], [-72.125815, 44.106336], [-72.1258129, 44.1063324], [-72.1258028, 44.1063151], [-72.1257972, 44.1063053], [-72.1257941, 44.1063]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder, P
PANEL=[True,1.8]; install_panelization(Builder,PANEL)  # panelized walls/openings: painter renderers mis-sort single-quad walls over windows
PTS=footprint_from_wkb('01030000000100000039000000e761b2020d0852c04bc8073d9b0d4640d624d3fc0c0852c09fc662409b0d46403d581014090852c0e59a02999d0d4640e454c61a090852c098cfa8af9d0d4640190c642c090852c00971e5ec9d0d4640e987c734090852c062a2410a9e0d46409cbc6d4b090852c0df7b6e579e0d46400714a05c090852c0269efd929e0d46401f6d776a090852c04a46cec29e0d4640d7a60c77090852c0f07096ed9e0d4640a21d8189090852c02051572d9f0d4640a8397991090852c0ba432f489f0d464025ce8aa8090852c08b1bb7989f0d4640fb65e6b8090852c0ea7f14d09f0d4640a87e94c7090852c0f6e51604a00d4640cbf852d3090852c04912842ba00d4640f58e09e7090852c0ccf09f6ea00d46401f25c0fa090852c0784e69b3a00d4640783f13060a0852c037bbffd9a00d4640efb72c150a0852c04221020ea10d4640fbef1c250a0852c00dc68844a10d4640bf4a992f0a0852c00df49a68a10d4640e9c946310a0852c01f317a6ea10d4640b945aa390a0852c00df49a68a10d4640480092440a0852c0fbb6bb62a10d4640187959130b0852c0eff494e6a00d46406572c5200b0852c01f7931dea00d46407d10b8640b0852c0378dedb5a00d46404da3247f0b0852c02b55fda5a00d46403cab60af0b0852c0d223a188a00d4640b3237abe0b0852c06ce8667fa00d4640fa4509fa0b0852c0017a2b5ca00d46404d4464fd0b0852c0433ba759a00d4640b8e0b1440c0852c09c10df2ea00d46403575c35b0c0852c04f177321a00d4640777b5a8f0c0852c0cc666902a00d4640d095ad9a0c0852c0256ab3fb9f0d4640351603da0c0852c0fcbcf3d59f0d4640822678f90c0852c09c86a8c29f0d4640f3b0ab240d0852c09753a7a89f0d46401d4762380d0852c073d9e89c9f0d4640b24b546f0d0852c0c6a9317c9f0d46400578c1960d0852c07fb5b4649f0d464070e6fcb90d0852c06140e54e9f0d4640a098abd50d0852c05508f53e9f0d46402e81a5040e0852c091966f229f0d464094d3e81f0e0852c0855e7f129f0d4640820cd3ad0d0852c06e22e9899d0d46402ff76e980d0852c0d906ee409d0d46402fe065860d0852c03fe603029d0d4640ac4665790d0852c06e3c8ed59c0d46405e4df96b0d0852c074136ba79c0d464029965b5a0d0852c09831056b9c0d46408eba8c510d0852c0aa40d24c9c0d4640b2ef2f270d0852c016c9b2bb9b0d46406afbb20f0d0852c01c727d699b0d4640e761b2020d0852c04bc8073d9b0d4640',-72.12570514464286,44.10641979464286)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-3.05,3.05,-7.6,7.6,0,4.2)
    s.roof_gable(-3.05,3.05,-7.6,7.6,4.2,7.4,axis="v")
    s.walls(-2.7,2.7,7.6,9.6,0,2.7,mat="accent")  # vertical-board rear lean-to
    s.roof_shed_v(-2.7,2.7,7.6,9.6,3.5,2.7)
    s.win(((-3.05,-7.6),(3.05,-7.6)),0.5,1.65,0.15,2.65,"door")
    for u in (-2.05,2.05): s.win(((-3.05,-7.6),(3.05,-7.6)),(u+3.05)/6.1,0.95,0.95,2.85)
    for u in (-1.35,1.35): s.win(((-3.05,-7.6),(3.05,-7.6)),(u+3.05)/6.1,0.9,3.35,5.05)
    for x in (-3.05,3.05):
        for v in (-5.4,-2.7,0,2.7,5.4): s.win(((x,-7.6),(x,7.6)),(v+7.6)/15.2,0.95,1.05,3.15)
    s.win(((-2.7,9.6),(2.7,9.6)),0.5,0.9,0.85,2.35)
    s.steps(((-3.05,-7.6),(3.05,-7.6)),0.5,w=2.1,top=0.4,n=3)
    s.band(-3.05,3.05,-7.6,7.6,0,0.4,mat="accent",off=0.05)
    s.band(-3.05,3.05,-7.6,7.6,3.92,4.2,mat="trim",off=0.04)  # flush cornice/returns
    for u in (-1.05,1.05):  # fretwork entry surround: pilasters, bull's-eye corner blocks
        s.box(u-0.18,u+0.18,-7.88,-7.55,0.15,3.05,mat="trim")
        s.win(((-3.05,-7.6),(3.05,-7.6)),(u+3.05)/6.1,0.52,2.52,3.02,"disc")
        s.box(u-0.34,u+0.34,-7.9,-7.72,0.15,0.55,mat="trim")
    s.box(-1.28,1.28,-7.92,-7.55,2.95,3.22,mat="trim")
    s.cone(0,-7.82,0.34,2.95,3.28,mat="trim",seg=4)  # raised pyramidal central door-head block
    for u in (-0.62,0.62):  # recessed rectangular blocks with horizontal moldings
        s.box(u-0.26,u+0.26,-7.86,-7.68,2.6,2.92,mat="accent")
        for h in (2.68,2.82): s.box(u-0.28,u+0.28,-7.9,-7.7,h,h+0.06,mat="trim")
    for u in (-1.35,1.35):  # gable-window corner blocks
        for du in (-0.58,0.58): s.box(u+du-0.13,u+du+0.13,-7.78,-7.55,4.82,5.12,mat="trim")
    # no chimney: none appears in the nomination photos (stage-3 ridge chimney removed)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2m, gable ridge 7.4m, no chimney in photos; Overture height 8.1m near ridge. Documented 20x50ft modelled inside blob outline.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
