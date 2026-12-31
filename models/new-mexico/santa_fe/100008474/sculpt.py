#!/usr/bin/env python3
"""U.S. Post Office and Federal Building (100008474), 120 South Federal Pl., Santa Fe.
Evidence read/viewed: Nomination not digitized at NPS. Secondary sources: Joseph M. Montoya Federal Building and U.S. Post Office, 120 South Federal Place, listed 2022, modernist design by Willard C. Kruger, built by 1979/named 1980. Mapillary panorama 1726572837752046 by quickness805 (CC BY-SA 4.0) viewed: tan/yellow stucco, largely blank walls, vertical slit windows, flat roof, sign band, stepped two-to-three-story massing on Federal Oval.
MATCH: Chosen top GERS, score 105.9 point-in-footprint, name-sim 0.64 'Joseph M. Montoya Federal Building', 4720m2. No reassignment.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 91.2m at -49deg, v depth 81.0m, centre offset (1.7,-0.1) from anchor; front/entry side per door spec.
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF='100008474'; NAME='U.S. Post Office and Federal Building'; GERS='8251f5d5-d82e-4e8e-9409-1261a7585073'
ANG=-49; EAVE=8.3; TOTAL=8.8; W=91.2; D=81.0; CU=1.7; CV=-0.1
WALL=[0.84, 0.7, 0.48, 1]; ROOF=[0.7, 0.64, 0.55, 1]; ACCENT=[0.3, 0.26, 0.22, 1]; TEXTURE='stucco'; TRIM=[0.92, 0.88, 0.78, 1]
ANCHOR=(-105.93871136363636,35.6913403)
FOOTPRINTS=[
 {'gersId': '8251f5d5-d82e-4e8e-9409-1261a7585073', 'version': 3, 'outline': [[-105.9388569, 35.6916454], [-105.939033, 35.6916987], [-105.9392503, 35.6912252], [-105.938988, 35.6911458], [-105.93844, 35.6909801], [-105.9384282, 35.6909765], [-105.9383661, 35.6909576], [-105.938149, 35.6914306], [-105.9386933, 35.6915954], [-105.9387282, 35.6915192], [-105.938892, 35.6915688], [-105.9388569, 35.6916454]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000c000000ef47403b167c5ac0e4b622d687d841405837de1d197c5ac0c6973f9589d8414086504aad1c7c5ac0e5153e117ad8414088d51f61187c5ac046e22f7777d841408750a5660f7c5ac0e9d7310972d841403a2927350f7c5ac0fbe6feea71d8414034cbaf300e7c5ac01976734c71d841409b711aa20a7c5ac0113a43cc80d841405b1e108d137c5ac03288b43286d841404fb5711f147c5ac02e477eb383d84140779e78ce167c5ac08c77915385d84140ef47403b167c5ac0e4b622d687d84140',-105.93871136363636,35.6913403)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2; OU,OV=CU,CV
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing - Stepped modernist federal block, flat roofs
    s.walls(U0+W*0.0,U0+W*1.0,V0+D*0.08,V0+D*1.0,0,8.3); s.box(U0+W*0.0-0.12,U0+W*1.0+0.12,V0+D*0.08-0.12,V0+D*1.0+0.12,8.020000000000001,8.520000000000001,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.08,U0+W*0.55,V0+D*0.0,V0+D*0.35,0,4.6)  # stage5: side wing demoted/stepped down; s.box(U0+W*0.08-0.12,U0+W*0.55+0.12,V0+D*0.0-0.12,V0+D*0.35+0.12,5.319999999999999,5.819999999999999,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.6,U0+W*0.95,V0+D*0.0,V0+D*0.3,0,5.9)  # stage5: side wing demoted/stepped; s.box(U0+W*0.6-0.12,U0+W*0.95+0.12,V0+D*0.0-0.12,V0+D*0.3+0.12,6.52,7.02,mat='roof')  # flat roof/parapet cap
    # Stage 2: openings/features - Slit-window rows, entry bay
    for t in (0.038, 0.115, 0.192, 0.269, 0.346, 0.423, 0.577, 0.654, 0.731, 0.808, 0.885, 0.962): s.win(F,t,1.05,1.4,3.6,'rect')
    for t in (0.038, 0.115, 0.192, 0.269, 0.346, 0.423, 0.5, 0.577, 0.654, 0.731, 0.808, 0.885, 0.962): s.win(F,t,1.05,4.9,7.3,'rect')
    for t in (0.038, 0.115, 0.192, 0.269, 0.346, 0.423, 0.5, 0.577, 0.654, 0.731, 0.808, 0.885, 0.962): s.win(Bk,t,1.05,1.4,3.6,'rect')
    for t in (0.038, 0.115, 0.192, 0.269, 0.346, 0.423, 0.5, 0.577, 0.654, 0.731, 0.808, 0.885, 0.962): s.win(Bk,t,1.05,4.9,7.3,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Lf,t,1.05,1.4,3.6,'rect')
    for t in (0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Lf,t,1.05,4.9,7.3,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Rt,t,1.05,1.4,3.6,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833): s.win(Rt,t,1.05,4.9,7.3,'rect')
    s.win(F,0.5,2.4,0.15,3.95,'door')  # principal entry
    # Stage 3: materials/refinement - Sign band, parapet band
    s.band(U0+W*0.0,U0+W*1.0,V0+D*0.08,V0+D*1.0,7.880000000000001,8.22,mat='accent',off=0.09)  # coping/cornice band
    s.box(U0+W*0.30,U0+W*0.70,V1,V1+0.22,7.35,7.95,mat='trim')  # federal building sign band (lettering not modelled)
    s.box(U0+W*0.44,U0+W*0.56,V1,V1+2.4,0,4.1,mat='wall')  # projecting entry bay
    s.win(((U0+W*0.44,V1+2.4),(U0+W*0.56,V1+2.4)),0.5,2.6,0.2,3.4,'door')

    # Stage 5: stepped modernist massing reads; fins, sign band, entry canopy.
    for i in range(13): s.box(U0+W*(0.04+i*0.077)-0.22,U0+W*(0.04+i*0.077)+0.22,V1-0.12,V1+0.3,0,8.3,mat='wall')  # vertical piers/fins between slit windows
    s.box(U0+W*0.26,U0+W*0.74,V1-0.05,V1+0.42,7.25,8.05,mat='trim')  # sign band at scale (lettering not modelled)
    s.box(U0+W*0.4,U0+W*0.6,V1,V1+3.4,4.05,4.38,mat='roof')  # entry canopy
    for i in range(4): s.column(U0+W*(0.42+i*0.053),V1+3.1,0,4.05,0.16,mat='accent')  # canopy columns
    s.band(U0,U1,V0+D*0.08,V1,7.95,8.32,mat='wall',off=0.12)  # parapet mass, main block
    s.box(U0+W*0.08,U0+W*0.55,V0,V0+D*0.35,4.6,4.92,mat='roof')  # demoted wing flat cap at new height
    s.box(U0+W*0.6,U0+W*0.95,V0,V0+D*0.3,5.9,6.22,mat='roof')  # demoted wing flat cap at new height

    # Stage 6: decompose merged complex - roof fields, joints, courtyard void.
    for a in (0.33,0.66): s.box(U0+W*a-0.55,U0+W*a+0.55,V0+D*0.08,V1,0,8.55,mat='accent')  # deep vertical reveal/joint dividing slab
    s.box(U0+W*0.02,U0+W*0.31,V0+D*0.12,V0+D*0.96,8.52,8.78,mat='roof')  # west roof field, stepped
    s.box(U0+W*0.69,U0+W*0.98,V0+D*0.12,V0+D*0.96,8.52,8.92,mat='roof')  # east roof field, stepped higher
    s.box(U0+W*0.4,U0+W*0.6,V0+D*0.38,V0+D*0.72,8.53,8.68,mat='trim')  # interior courtyard floor read in roof field
    s.band(U0+W*0.4,U0+W*0.6,V0+D*0.38,V0+D*0.72,8.68,9.05,mat='wall',off=0.18)  # courtyard inner parapet
    for i in range(13): s.box(U0+W*(0.04+i*0.077)-0.3,U0+W*(0.04+i*0.077)+0.3,V1-0.15,V1+0.42,0,8.35,mat='wall')  # piers/fins, deeper
    s.box(U0+W*0.08,U0+W*0.55,V0,V0+D*0.35,4.6,5.05,mat='wall')  # demoted wing parapet step
    s.box(U0+W*0.6,U0+W*0.95,V0,V0+D*0.3,5.9,6.38,mat='wall')  # demoted wing parapet step, higher
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture height 8.29m used for main mass; stepped lower wings from panorama proportion.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # stage 6: every material explicit baseColorFactor
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
