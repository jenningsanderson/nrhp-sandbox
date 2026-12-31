#!/usr/bin/env python3
"""Vigil, Donaciano, House (72000811), 518 Alto St., Santa Fe.
Evidence read/viewed: Single-story adobe house, natural adobe plaster, built around large interior patio, Territorial-period window/door frames from Loretto Academy, brick coping, large double doors on street entrance, tall arched windows with pedimented surrounds in photos, stone foundation. Photos 1-2 viewed (street facade, arched windows).
MATCH: Chosen top/nearest GERS, score 37.4, dist 2.6m, 776m2 patio-house trace at 518 Alto St. Assumptive nearest with patio plan matching description; anchor unverified.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 41.7m at 0deg, v depth 28.0m, centre offset (1.5,3.9) from anchor; front/entry side per door spec.
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF='72000811'; NAME='Vigil, Donaciano, House'; GERS='b16b41c2-39ec-4f98-87bf-bd5defa5615d'
ANG=0; EAVE=3.9; TOTAL=4.4; W=41.7; D=28.0; CU=1.5; CV=3.9
WALL=[0.78, 0.63, 0.47, 1]; ROOF=[0.74, 0.68, 0.60, 1]; ACCENT=[0.52, 0.29, 0.21, 1]; TEXTURE='adobe'; TRIM=[0.60, 0.52, 0.44, 1]
ANCHOR=(-105.94657045909092,35.68769077272727)
FOOTPRINTS=[
 {'gersId': 'b16b41c2-39ec-4f98-87bf-bd5defa5615d', 'version': 3, 'outline': [[-105.9466848, 35.6878546], [-105.9466843, 35.6878561], [-105.9467451, 35.6878699], [-105.9468162, 35.6876618], [-105.9467648, 35.6876502], [-105.946766, 35.6876467], [-105.9467642, 35.6876463], [-105.946776, 35.6876052], [-105.9467075, 35.6875923], [-105.9466961, 35.6876322], [-105.9465192, 35.6875955], [-105.9464997, 35.6876575], [-105.9465004, 35.6876576], [-105.9464829, 35.6876979], [-105.946415, 35.6876821], [-105.9464434, 35.6876052], [-105.9463471, 35.6875818], [-105.9462922, 35.687731], [-105.9463884, 35.6877544], [-105.9464019, 35.6877178], [-105.9464384, 35.6877263], [-105.9464165, 35.6877746], [-105.9466848, 35.6878546]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000200000017000000b3e7d77b967c5ac09bb3999e0bd84140bf08bf79967c5ac053ed2eab0bd841407d89c278977c5ac08f33f21e0cd84140ac94f9a2987c5ac0b0da464d05d84140414063cb977c5ac03f0bf8eb04d84140bebd6bd0977c5ac0e6d99bce04d841408301dfc8977c5ac092db40cb04d84140d0285dfa977c5ac09f477b7203d8414030d80ddb967c5ac09fbd440603d841400c303dab967c5ac09956f95404d841404f4244c5937c5ac03ab01c2103d84140204b7a73937c5ac0b0ac342905d84140a9e96976937c5ac0456c0b2a05d841404a6e032d937c5ac092031b7c06d84140685c3810927c5ac0b6c590f705d84140f7a05687927c5ac09f477b7203d84140864a6df3907c5ac0932930ae02d841406fdd280d907c5ac002b9c49107d8414015d4a6a0917c5ac00ed70f5608d84140d35746d9917c5ac044f0092307d841406eeb5d72927c5ac0af8c576a07d8414044f98216927c5ac07e0283ff08d84140b3e7d77b967c5ac09bb3999e0bd8414007000000ca3d1350977c5ac0261f16c506d841405a40b2ca967c5ac0d7193ad109d841404363dcc3947c5ac04ff4af9b08d8414096198057957c5ac0a488b1f105d8414018f5ff60967c5ac0cd91955f06d84140ef75525f967c5ac05c4c7d6a06d84140ca3d1350977c5ac0261f16c506d84140',-105.94657045909092,35.68769077272727)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2; OU,OV=CU,CV
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing - Patio ring, single-story adobe wings
    s.walls(U0+W*0.0,U0+W*1.0,V0+D*0.62,V0+D*1.0,0,3.9); s.box(U0+W*0.0-0.12,U0+W*1.0+0.12,V0+D*0.62-0.12,V0+D*1.0+0.12,3.62,4.12,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.0,U0+W*0.22,V0+D*0.0,V0+D*0.72,0,3.7); s.box(U0+W*0.0-0.12,U0+W*0.22+0.12,V0+D*0.0-0.12,V0+D*0.72+0.12,3.42,3.9200000000000004,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.78,U0+W*1.0,V0+D*0.0,V0+D*0.72,0,3.7); s.box(U0+W*0.78-0.12,U0+W*1.0+0.12,V0+D*0.0-0.12,V0+D*0.72+0.12,3.42,3.9200000000000004,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.0,U0+W*1.0,V0+D*0.0,V0+D*0.22,0,3.7); s.box(U0+W*0.0-0.12,U0+W*1.0+0.12,V0+D*0.0-0.12,V0+D*0.22+0.12,3.42,3.9200000000000004,mat='roof')  # flat roof/parapet cap
    # Stage 2: openings/features - Tall arched Territorial windows, double street doors
    for t in (0.056, 0.167, 0.278, 0.389, 0.611, 0.722, 0.833, 0.944): s.win(F,t,1.25,0.75,3.25,'arch',mat='trim')  # stage5: tall arched windows at scale
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Bk,t,1.05,1.05,2.95,'arch')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Lf,t,1.05,1.05,2.95,'arch')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Rt,t,1.05,1.05,2.95,'arch')
    s.win(F,0.5,1.9,0.15,3.3000000000000003,'door')  # principal entry
    # Stage 3: materials/refinement - Brick coping band, stone base, chimneys
    s.band(U0+W*0.0,U0+W*1.0,V0+D*0.62,V0+D*1.0,3.48,3.82,mat='accent',off=0.09)  # coping/cornice band
    s.chimney(U0+W*0.25,V0+D*0.8,3.6999999999999997,4.8,0.72,mat='wall')
    s.chimney(U0+W*0.75,V0+D*0.8,3.6999999999999997,4.8,0.72,mat='wall')
    s.box(U0,U1,V1,V1+0.18,0,0.55,mat='accent')  # stone foundation / banco along street facade

    # Stage 5: pedimented surrounds, brick coping (accent=brick), double doors.
    for t in (0.056,0.167,0.278,0.389,0.611,0.722,0.833,0.944):
        s.box(U0+W*t-0.85,U0+W*t+0.85,V1-0.03,V1+0.2,3.22,3.52,mat='accent')  # pedimented surround head
        s.box(U0+W*t-0.78,U0+W*t-0.6,V1-0.03,V1+0.16,0.7,3.25,mat='accent')  # surround jamb L
        s.box(U0+W*t+0.6,U0+W*t+0.78,V1-0.03,V1+0.16,0.7,3.25,mat='accent')  # surround jamb R
    s.band(U0,U1,V0+D*0.62,V1,3.48,3.92,mat='accent',off=0.13)  # brick coping at scale, street wing
    s.band(U0,U1,V0,V0+D*0.22,3.3,3.72,mat='accent',off=0.11)  # brick coping, rear wing
    s.win(F,0.5,2.2,0.1,3.45,'door',mat='trim')  # large street double doors at scale
    s.box(U0+W*0.5-1.35,U0+W*0.5+1.35,V1-0.03,V1+0.22,3.42,3.74,mat='accent')  # door pediment
    s.band(U0,U1,V0+D*0.62,V1,0,0.6,mat='trim',off=0.09)  # stone foundation, street wing

    # Stage 6: pale flat roofs; brick coping only (accent); patio reads.
    s.box(U0+W*0.22,U0+W*0.78,V0+D*0.22,V0+D*0.62,0,0.22,mat='trim')  # interior patio floor
    for i in range(6): s.column(U0+W*(0.26+i*0.096),V0+D*0.56,0,2.85,0.16,mat='accent')  # patio portal posts, street wing
    s.box(U0+W*0.24,U0+W*0.76,V0+D*0.52,V0+D*0.62,2.85,3.12,mat='roof')  # patio portal roof, pale
    for t in (0.25,0.5,0.75): s.win(((U0+W*0.22,V0+D*0.62),(U0+W*0.78,V0+D*0.62)),t,1.15,0.85,2.9,'arch',mat='trim')  # patio-facing arched windows
    for t in (0.12,0.32,0.68,0.88): s.box(U0+W*t-0.13,U0+W*t+0.13,V1-0.1,V1+0.82,3.45,3.74,mat='accent')  # canales through brick coping
    s.band(U0,U0+W*0.22,V0,V0+D*0.72,3.3,3.72,mat='accent',off=0.11); s.band(U0+W*0.78,U1,V0,V0+D*0.72,3.3,3.72,mat='accent',off=0.11)  # brick coping, side wings
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Single-story from nomination; Overture height 3.17m low for parapet.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # stage 6: every material explicit baseColorFactor
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
