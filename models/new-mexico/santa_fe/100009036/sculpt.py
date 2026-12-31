#!/usr/bin/env python3
"""Laboratory of Anthropology Director’s Residence (100009036), 750 Camino Lejo, Santa Fe.
Evidence read/viewed: Nomination not digitized at NPS. Secondary sources (Spanish Colonial Arts Society / Nuevo Mexicano Heritage Arts Museum, UNM guide): 1930 John Gaw Meem Pueblo-Spanish Revival Director's Residence, 5,560sqft, pentile hollow-tile walls three feet thick, battered, tinted plaster resembling adobe, east portal with window wall toward Sun Mountain, maid's quarters and garage, later 6,000sqft collections/research center attached by enclosed breezeway (in footprint).
MATCH: Chosen top GERS, score 90.0 point-in-footprint, 898m2 - larger than 5,560sqft residence (516m2) because footprint merges attached collections center/breezeway. Modelled as residence plus attached wing, flagged merged.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 57.2m at -90deg, v depth 37.7m, centre offset (0.4,3.0) from anchor; front/entry side per door spec.
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF='100009036'; NAME='Laboratory of Anthropology Director’s Residence'; GERS='2fd59842-5743-459f-886b-7128bd6c8e6b'
ANG=-90; EAVE=4.0; TOTAL=4.6; W=57.2; D=37.7; CU=0.4; CV=3.0
WALL=[0.78, 0.62, 0.48, 1]; ROOF=[0.68, 0.6, 0.5, 1]; ACCENT=[0.34, 0.25, 0.17, 1]; TEXTURE='stucco'; TRIM=[0.30, 0.38, 0.40, 1]
ANCHOR=(-105.92410576578948,35.66590843421053)
FOOTPRINTS=[
 {'gersId': '2fd59842-5743-459f-886b-7128bd6c8e6b', 'version': 2, 'outline': [[-105.9242232, 35.6656964], [-105.9242465, 35.6656512], [-105.9241653, 35.6656236], [-105.924135, 35.6656824], [-105.9241237, 35.6656786], [-105.9240806, 35.6657624], [-105.9240883, 35.665765], [-105.9240753, 35.6657903], [-105.924106, 35.6658007], [-105.9241714, 35.6658229], [-105.9241461, 35.6658721], [-105.9240762, 35.6658484], [-105.9240556, 35.6658884], [-105.9240621, 35.6658906], [-105.9240332, 35.6659465], [-105.9241082, 35.6659721], [-105.9240461, 35.6660922], [-105.923937, 35.6660549], [-105.9239188, 35.6660901], [-105.9238872, 35.6660793], [-105.9238735, 35.6661058], [-105.923846, 35.6661589], [-105.9239246, 35.6661857], [-105.9239387, 35.6661592], [-105.9239471, 35.6661427], [-105.9240658, 35.6661833], [-105.9240993, 35.6661186], [-105.9241548, 35.6661376], [-105.92425, 35.6659537], [-105.9242065, 35.6659389], [-105.924229, 35.6658955], [-105.9241932, 35.6658833], [-105.9242172, 35.6658368], [-105.9242568, 35.6658503], [-105.9242983, 35.6657698], [-105.9242777, 35.6657628], [-105.9242988, 35.665722], [-105.924256, 35.6657075], [-105.9242232, 35.6656964]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000027000000168d1079267b5ac05088258a35d5414051bccada267b5ac08645fb0e34d5414046e63686257b5ac010b9742733d54140b2852007257b5ac0ebc2b41435d54140583dbbd7247b5ac0d352d4f434d541408ef7f422247b5ac00774cbb337d5414070c74043247b5ac025e99ac937d54140a622ba0c247b5ac03c3fd69d38d5414064027e8d247b5ac0b31314f538d5414082b9cc9f257b5ac0c5364eaf39d54140760eaf35257b5ac0d068064c3bd54140c4808010247b5ac0060c37853ad54140e26b19ba237b5ac09464c2d43bd5414047be5cd5237b5ac05edb36e73bd54140c49a255c237b5ac05d3123bc3dd54140ca3db896247b5ac033c6e2923ed54140c4df4092237b5ac0738f5b8242d541401ea4a7c8217b5ac0976b764941d54140368a517c217b5ac03dd8bd7042d541405a4cc7f7207b5ac07305251642d54140070951be207b5ac0845671f442d541409622f94a207b5ac03cb8e0b144d54140133ea594217b5ac00c48b19245d541408f00c9cf217b5ac0fbf664b444d54140fb6e04f3217b5ac00d7cfb2944d541408896e1e4237b5ac018528f7e45d541406af06371247b5ac0ef20d15f43d54140409c2c5a257b5ac0665133ff43d54140fed478e9267b5ac03a1389f83dd541400a100533267b5ac02e51627c3dd54140f2406491267b5ac0db8651103cd54140e14b3cfb257b5ac0ed39faa93bd54140a519e65f267b5ac0953ce8233ad54140c246fe05277b5ac0124427953ad54140e68f0eb4277b5ac00dd5def137d54140047ba75d277b5ac05b7226b737d54140da6e27b6277b5ac0261de56036d541406f48a302277b5ac0d99942e735d54140168d1079267b5ac05088258a35d54140',-105.92410576578948,35.66590843421053)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2; OU,OV=CU,CV
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing - Residence mass plus attached collections wing
    s.walls(U0+W*0.05,U0+W*0.62,V0+D*0.05,V0+D*1.0,0,4.0); s.box(U0+W*0.05-0.12,U0+W*0.62+0.12,V0+D*0.05-0.12,V0+D*1.0+0.12,3.7199999999999998,4.22,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.55,U0+W*1.0,V0+D*0.0,V0+D*0.75,0,2.78)  # stage6: later collections wing demoted further; s.box(U0+W*0.55-0.12,U0+W*1.0+0.12,V0+D*0.0-0.12,V0+D*0.75+0.12,3.42,3.9200000000000004,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.0,U0+W*0.25,V0+D*0.0,V0+D*0.4,0,3.4); s.box(U0+W*0.0-0.12,U0+W*0.25+0.12,V0+D*0.0-0.12,V0+D*0.4+0.12,3.12,3.62,mat='roof')  # flat roof/parapet cap
    # Stage 2: openings/features - Casements and east portal window wall
    for t in (0.08, 0.18, 0.28, 0.38, 0.48, 0.58): s.win(F,t,1.05,1.05,2.9,'rect')  # stage5: on residence face only (was floating past u=.62)
    for t in (0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95): s.win(Bk,t,1.05,1.05,2.9,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Lf,t,1.05,1.05,2.9,'rect')
    for t in (0.3, 0.5, 0.7, 0.9): s.win(Rt,t,1.05,1.05,2.9,'rect')
    s.win(F,0.42,1.4,0.15,3.25,'door')  # principal entry
    # Stage 3: materials/refinement - Portal posts/roof, chimneys
    s.box(U0+W*0.145,U0+W*0.695,V1,V1+2.0,3.0199999999999996,3.3,mat='roof')  # portal/portale roof
    for i in range(12): s.column(U0+W*0.145+i*W*0.05,V1+1.75,0,3.0199999999999996,0.12)  # portal posts
    s.box(U0+W*0.145,U0+W*0.695,V1,V1+2.0,0,0.16,mat='accent')  # portal floor/banco slab
    s.chimney(U0+W*0.3,V0+D*0.55,3.8000000000000003,4.9,0.72,mat='wall')
    s.chimney(U0+W*0.7,V0+D*0.4,3.4999999999999996,4.6,0.72,mat='wall')
    # stage5: floating east window-wall panels removed; rebuilt on residence face below

    # Stage 5: no floating windows; east portal/window wall on residence face.
    s.box(U0+W*0.55,U1,V0,V0+D*0.75,2.78,3.06,mat='roof')  # stage6: demoted collections wing flat cap
    s.box(U0+W*0.5,U0+W*0.62,V0+D*0.3,V0+D*0.55,0,2.7,mat='wall')  # enclosed breezeway link, low/plain
    PW=((U0+W*0.3,V1),(U0+W*0.6,V1))  # east portal window wall, on wall plane
    for t in (0.18,0.5,0.82): s.win(PW,t,1.65,0.55,2.95,'rect',mat='trim')
    for i in range(7): s.column(U0+W*(0.14+i*0.075),V1+1.78,0,3.05,0.18,mat='accent')  # portal posts at scale, attached roof above
    s.band(U0+W*0.05,U0+W*0.62,V0+D*0.05,V1,3.62,4.02,mat='wall',off=0.13)  # battered parapet mass, residence
    s.band(U0+W*0.05,U0+W*0.62,V0+D*0.05,V1,0,0.7,mat='accent',off=0.1)  # thick-wall base

    # Stage 6: residence vs later collections centre boundary reads.
    s.box(U0+W*0.60,U0+W*0.64,V0,V0+D*0.78,0,4.15,mat='wall')  # residence east junction pier
    s.box(U0+W*0.5,U0+W*0.62,V0+D*0.3,V0+D*0.55,0,2.35,mat='accent')  # breezeway link, low/plain demoted
    for i in range(7): s.box(U0+W*(0.315+i*0.045)-0.07,U0+W*(0.315+i*0.045)+0.07,V1-0.04,V1+0.18,0.5,3.0,mat='accent')  # portal window-wall mullions
    s.box(U0+W*0.3,U0+W*0.6,V1-0.04,V1+0.18,1.68,1.9,mat='accent')  # window-wall transom
    s.band(U0+W*0.05,U0+W*0.62,V0+D*0.05,V1,0,0.42,mat='wall',off=0.22)  # battered thick-wall base step
    for t in (0.2,0.45,0.7,0.9): s.win(((U0+W*0.62,V0+D*0.75),(U1,V0+D*0.75)),t,1.0,0.95,2.35,'rect',mat='trim')  # collections wing windows, smaller/plain
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One-story residence form from secondary sources; Overture height 3.30m low for parapet.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # stage 6: every material explicit baseColorFactor
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
