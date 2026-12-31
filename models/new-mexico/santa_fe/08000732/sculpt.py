#!/usr/bin/env python3
"""El Zaguan (08000732), 545 Canyon Rd., Santa Fe.
Evidence read/viewed: One-story Territorial adobe, long linear facade over 150ft along north side of Canyon Road, prominent red-brick parapets/coping varying 2-8 courses, light-pink plaster wall mass, tall shuttered turquoise wood windows (9/6, 2/2, casements), bull-nosed door/window openings, entry patio and zaguan passage near west end, west porch. Photos 1,5 viewed (Canyon Rd facade, zaguan).
MATCH: REASSIGNED by name/address: top candidate 4f61d816 (2090m2, 13.7m, score 26.3) at NRHP point rejected - point is ~190m south of 545 Canyon Rd; chosen second 0f4c4179 named 'El Zaguan' (name-sim 1.00), 697m2, 163.9m from displaced point, 60m long axis matching 150ft+ facade on Canyon Road. Anchor unverified due displaced NRHP point.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 55.6m at 151deg, v depth 19.1m, centre offset (3.8,1.3) from anchor; front/entry side per door spec.
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF='08000732'; NAME='El Zaguan'; GERS='0f4c4179-00e4-49c0-9502-af1bd0e7c3d5'
ANG=151; EAVE=3.7; TOTAL=4.2; W=55.6; D=19.1; CU=3.8; CV=1.3
WALL=[0.9, 0.76, 0.68, 1]; ROOF=[0.74, 0.68, 0.60, 1]; ACCENT=[0.16, 0.42, 0.44, 1]; TEXTURE='stucco'; TRIM=[0.58, 0.36, 0.28, 1]
ANCHOR=(-105.92970216500001,35.68221231)
FOOTPRINTS=[
 {'gersId': '0f4c4179-00e4-49c0-9502-af1bd0e7c3d5', 'version': 3, 'outline': [[-105.9296983, 35.6823066], [-105.9300195, 35.6823909], [-105.9300743, 35.6822573], [-105.9299823, 35.6822303], [-105.9299627, 35.6822796], [-105.9298941, 35.6822605], [-105.9299079, 35.682216], [-105.9294927, 35.6820935], [-105.9294947, 35.6820776], [-105.9294536, 35.6820728], [-105.9294399, 35.6821126], [-105.9294732, 35.6821285], [-105.9294536, 35.6821858], [-105.9295711, 35.6822208], [-105.9295789, 35.6822048], [-105.9296474, 35.6822239], [-105.9296553, 35.6822064], [-105.9297688, 35.6822462], [-105.9297571, 35.6822732], [-105.9297179, 35.6822589], [-105.9296983, 35.6823066]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000001500000065694c2d807b5ac0276c9ad255d741401b498270857b5ac0444bc39558d7414068565b56867b5ac0887a0b3554d74140f8167bd4847b5ac08e6b8d5253d74140febf4582847b5ac02e5d1cf054d74140930f8b62837b5ac0226de34f54d74140b1b26c9c837b5ac06a6798da52d74140ba17f3ce7c7b5ac037a8fdd64ed741408b9356d77c7b5ac0c6aa9c514ed7414091c9f32a7c7b5ac0debe58294ed741403e867df17b7b5ac0439836774fd741408b20297d7c7b5ac0b39597fc4fd7414091c9f32a7c7b5ac0d66542dd51d74140a273c8177e7b5ac05353dc0253d741404ea37f387e7b5ac04d96a47c52d74140eef3ce577f7b5ac05886dd1c53d741406583f1787f7b5ac09a8f108a52d74140d635ff54817b5ac0ff68eed753d74140536eec23817b5ac0f8776cba54d741405fc0817f807b5ac0d573774254d7414065694c2d807b5ac0276c9ad255d74140',-105.92970216500001,35.68221231)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2; OU,OV=CU,CV
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing - Long linear one-story adobe block on Canyon Road axis
    s.walls(U0+W*0.0,U0+W*1.0,V0+D*0.08,V0+D*1.0,0,3.7); s.box(U0+W*0.0-0.12,U0+W*1.0+0.12,V0+D*0.08-0.12,V0+D*1.0+0.12,3.42,3.9200000000000004,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.08,U0+W*0.35,V0+D*0.0,V0+D*0.35,0,3.4); s.box(U0+W*0.08-0.12,U0+W*0.35+0.12,V0+D*0.0-0.12,V0+D*0.35+0.12,3.12,3.62,mat='roof')  # flat roof/parapet cap
    # Stage 2: openings/features - Tall shuttered windows and bull-nosed doors
    for t in (0.045, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955): s.win(F,t,1.05,0.9,2.9,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Bk,t,1.05,0.9,2.9,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Lf,t,1.05,0.9,2.9,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Rt,t,1.05,0.9,2.9,'rect')
    s.win(F,0.16,1.6,0.15,3.25,'door')  # principal entry
    # Stage 3: materials/refinement - Brick parapet band, turquoise shutters, gate wall
    s.band(U0+W*0.0,U0+W*1.0,V0+D*0.08,V0+D*1.0,3.2800000000000002,3.62,mat='trim',off=0.09)  # stage6: brick coping only (trim=brick), roof pale
    s.chimney(U0+W*0.3,V0+D*0.6,3.4999999999999996,4.6,0.72,mat='wall')
    s.chimney(U0+W*0.65,V0+D*0.6,3.4999999999999996,4.6,0.72,mat='wall')
    s.box(U0+W*0.10,U0+W*0.22,V1,V1+0.25,0,3.9,mat='wall')  # entry gate wall / zaguan mouth at west end
    for t in (0.30,0.45,0.60,0.75,0.90): s.box(U0+W*t-0.55,U0+W*t+0.55,V1,V1+0.12,0.85,2.95,mat='accent')  # turquoise shutters beside tall windows

    # Stage 5: red-brick parapet/coping (ROOF=brick), zaguan, west porch.
    s.band(U0,U1,V0+D*0.08,V1,3.3,3.78,mat='trim',off=0.13)  # stage6: brick parapet band only, not roof slab
    s.band(U0+W*0.08,U0+W*0.35,V0,V0+D*0.35,3.05,3.48,mat='trim',off=0.12)  # stage6: brick coping, west block
    s.box(U0+W*0.115,U0+W*0.205,V1-0.3,V1+0.32,0,3.35,mat='accent')  # zaguan passage mouth, dark recess
    s.win(((U0+W*0.115,V1+0.32),(U0+W*0.205,V1+0.32)),0.5,1.9,0.1,3.15,'arch',mat='trim')  # bull-nosed zaguan arch
    s.box(U0+W*0.02,U0+W*0.13,V1,V1+2.1,2.85,3.12,mat='roof')  # west porch roof
    for i in range(3): s.column(U0+W*(0.03+i*0.045),V1+1.85,0,2.85,0.17,mat='accent')  # west porch posts
    for t in (0.227,0.318,0.409,0.5,0.591,0.682,0.773,0.864,0.955):  # tall shuttered windows, regular pairs
        s.box(U0+W*t-1.05,U0+W*t-0.62,V1-0.02,V1+0.13,0.82,3.0,mat='accent')
        s.box(U0+W*t+0.62,U0+W*t+1.05,V1-0.02,V1+0.13,0.82,3.0,mat='accent')
        s.box(U0+W*t-0.68,U0+W*t+0.68,V1-0.02,V1+0.15,2.95,3.18,mat='trim')  # stage6: brick lintel

    # Stage 6: pale flat roof; brick confined to parapet/coping/lintels (trim).
    for i,h in enumerate((3.86,4.02,3.78,3.94,3.82,4.06)):  # parapet 2-8 courses, stepped segments
        s.box(U0+W*(i/6),U0+W*((i+1)/6),V1-0.05,V1+0.22,3.62,h,mat='trim')
    s.box(U0+W*0.02,U0+W*0.13,V1,V1+2.1,2.85,3.12,mat='roof')  # west porch roof, pale (re-skin)
    for t in (0.1,0.28,0.46,0.64,0.82): s.box(U0+W*t-0.13,U0+W*t+0.13,V1-0.1,V1+0.8,3.35,3.62,mat='trim')  # canales through brick parapet
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One-story from Section 7; Overture height 3.58m consistent.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # stage 6: every material explicit baseColorFactor
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
