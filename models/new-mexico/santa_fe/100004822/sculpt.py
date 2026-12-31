#!/usr/bin/env python3
"""Nordfeldt, B. J. O. and Margaret Doolittle, House (100004822), 460 Camino de las Animas, Santa Fe.
Evidence read/viewed: Nomination not digitized at NPS; secondary nomination text (DocsLib copy) read: one-story Spanish Pueblo Revival adobe, cement stucco rounded corners, recessed entrance portal on posts/corbels with coved ceiling, large sash-and-casement windows, flat roof drained by canales, irregular plan, dining/kitchen/living north end and three bedrooms south, carved lintels/corbels/doors, garage and stone walls, terraced site above Camino de las Animas.
MATCH: Chosen top GERS, score 90.0 point-in-footprint, 322m2. No reassignment.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 25.1m at 90deg, v depth 17.2m, centre offset (3.7,-0.1) from anchor; front/entry side per door spec.
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF='100004822'; NAME='Nordfeldt, B. J. O. and Margaret Doolittle, House'; GERS='ddbb45bd-dfa2-479f-8f5c-2bce69c0ef8c'
ANG=90; EAVE=3.7; TOTAL=4.2; W=25.1; D=17.2; CU=3.7; CV=-0.1
WALL=[0.8, 0.66, 0.52, 1]; ROOF=[0.68, 0.6, 0.5, 1]; ACCENT=[0.34, 0.24, 0.16, 1]; TEXTURE='stucco'; TRIM=[0.48, 0.34, 0.22, 1]
ANCHOR=(-105.93492417894737,35.676863910526315)
FOOTPRINTS=[
 {'gersId': 'ddbb45bd-dfa2-479f-8f5c-2bce69c0ef8c', 'version': 2, 'outline': [[-105.9348884, 35.6767839], [-105.9348849, 35.6767681], [-105.9348418, 35.6767744], [-105.9348457, 35.6767915], [-105.9348435, 35.6767918], [-105.9348453, 35.6767995], [-105.9348155, 35.6768039], [-105.9348655, 35.6770266], [-105.9349636, 35.677012], [-105.9349518, 35.6769592], [-105.9349793, 35.6769552], [-105.9350314, 35.6769474], [-105.9350239, 35.676914], [-105.934978, 35.6769208], [-105.9349697, 35.6768838], [-105.9349591, 35.6768854], [-105.934943, 35.6768137], [-105.9349686, 35.6768099], [-105.9349604, 35.6767732], [-105.9348884, 35.6767839]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000140000003ada2736d57b5ac0cb7ad6daa0d641408dc17927d57b5ac0ef3c4c56a0d64140c37bb372d47b5ac09062258ba0d6414099130f83d47b5ac0fb5a971aa1d6414034d8d479d47b5ac0b9991b1da1d6414070946181d47b5ac07e39b35da1d64140cf126404d47b5ac013279c82a1d64140282a1bd6d47b5ac0d3c2c0cea8d64140d43c9171d67b5ac0f17f4754a8d6414086151340d67b5ac0f85c5c99a6d64140f7fb6ab3d67b5ac0b76dce77a6d64140ebeef08dd77b5ac05e0e6036a6d641409ede7b6ed77b5ac02e1a321ea5d64140b01ef7add67b5ac0b7fd3c57a5d641400f10278bd67b5ac09a18dc20a4d641403f66b15ed67b5ac0e811482ea4d64140f2272a1bd67b5ac00c7ed1d4a1d641405df28986d67b5ac0f50df1b4a1d6414086432564d67b5ac096671481a0d641403ada2736d57b5ac0cb7ad6daa0d64140',-105.93492417894737,35.676863910526315)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2; OU,OV=CU,CV
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing - One-story irregular adobe mass, flat roof
    s.walls(U0+W*0.0,U0+W*1.0,V0+D*0.05,V0+D*1.0,0,3.7); s.box(U0+W*0.0-0.12,U0+W*1.0+0.12,V0+D*0.05-0.12,V0+D*1.0+0.12,3.42,3.9200000000000004,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.55,U0+W*1.0,V0+D*0.0,V0+D*0.3,0,3.02); s.box(U0+W*0.55-0.12,U0+W*1.0+0.12,V0+D*0.0-0.12,V0+D*0.3+0.12,2.76,3.24,mat='roof')  # stage6: bedroom wing demoted, roof stepping  # flat roof/parapet cap
    # Stage 2: openings/features - Large sash/casement windows, recessed entry
    for t in (0.071, 0.214, 0.357, 0.643, 0.786, 0.929): s.win(F,t,1.05,1.05,2.85,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Bk,t,1.05,1.05,2.85,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Lf,t,1.05,1.05,2.85,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Rt,t,1.05,1.05,2.85,'rect')
    s.win(F,0.5,1.3,0.15,3.2,'door')  # principal entry
    # Stage 3: materials/refinement - Entrance portal posts/roof, three fireplace chimneys
    s.box(U0+W*0.35,U0+W*0.65,V1,V1+1.9,2.92,3.2,mat='roof')  # portal/portale roof
    for i in range(3): s.column(U0+W*0.35+i*W*0.15,V1+1.65,0,2.92,0.12)  # portal posts
    s.box(U0+W*0.35,U0+W*0.65,V1,V1+1.9,0,0.16,mat='accent')  # portal floor/banco slab
    s.chimney(U0+W*0.2,V0+D*0.55,3.4999999999999996,4.6,0.72,mat='wall')
    s.chimney(U0+W*0.5,V0+D*0.55,3.4999999999999996,4.6,0.72,mat='wall')
    s.chimney(U0+W*0.8,V0+D*0.55,3.4999999999999996,4.6,0.72,mat='wall')

    # Stage 5: recessed portal at scale, canales, carved lintels, rounded corners.
    for i in range(4): s.column(U0+W*(0.36+i*0.093),V1+1.68,0,2.98,0.19,mat='accent')  # portal posts at scale
    s.box(U0+W*0.33,U0+W*0.67,V1+1.45,V1+1.95,2.92,3.24,mat='accent')  # portal beam/corbels
    for i in range(4): s.box(U0+W*(0.36+i*0.093)-0.24,U0+W*(0.36+i*0.093)+0.24,V1+1.5,V1+1.9,2.6,2.92,mat='trim')  # carved corbels
    for t in (0.15,0.35,0.65,0.85): s.box(U0+W*t-0.14,U0+W*t+0.14,V1-0.15,V1+0.85,3.35,3.62,mat='accent')  # canales
    for t in (0.071,0.214,0.357,0.643,0.786,0.929): s.box(U0+W*t-0.78,U0+W*t+0.78,V1-0.03,V1+0.15,2.85,3.1,mat='accent')  # carved lintels, regular
    for (u,v) in ((U0,V1),(U1,V1),(U0,V0+D*0.05),(U1,V0+D*0.05)): s.cyl(u,v,0.42,0,3.7,mat='wall')  # rounded adobe corners
    s.band(U0,U1,V0+D*0.05,V1,3.34,3.72,mat='wall',off=0.12)  # parapet mass

    # Stage 6: break plain roof slab - stepped parapets, canales/vigas all round.
    s.band(U0,U0+W*0.55,V0+D*0.05,V1,3.55,3.9,mat='wall',off=0.16)  # north living mass parapet, higher
    s.band(U0+W*0.55,U1,V0,V0+D*0.3,2.82,3.14,mat='wall',off=0.14)  # south bedroom parapet, lower
    for t in (0.12,0.3,0.7,0.88): s.box(U0+W*t-0.13,U0+W*t+0.13,V0+D*0.05-0.8,V0+D*0.05+0.1,3.3,3.58,mat='accent')  # canales, rear
    for i in range(9): s.box(U0+W*(0.08+i*0.105)-0.11,U0+W*(0.08+i*0.105)+0.11,V1-0.15,V1+0.72,3.02,3.28,mat='accent')  # viga ends, front
    s.box(U0+W*0.38,U0+W*0.62,V1-0.25,V1+0.05,0.1,2.95,mat='accent')  # recessed portal shadow/entry bay
    for t in (0.071,0.214,0.357,0.643,0.786,0.929): s.win(F,t,1.35,0.95,2.92,'rect',mat='trim')  # large sash/casements at scale
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One-story from secondary nomination text; Overture height 2.95m low, parapet height from form.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # stage 6: every material explicit baseColorFactor
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
