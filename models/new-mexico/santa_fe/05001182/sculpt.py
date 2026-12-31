#!/usr/bin/env python3
"""Kelly, Daniel T., House (05001182), 531 E. Palace Ave., Santa Fe.
Evidence read/viewed: One-story flat-roof Territorial Revival house, Meem additions 1925-29, roughly H-shaped footprint, U-shaped front enclosing flagstone terrace, recessed central solar wall with three pairs of ten-light French doors between masonry piers behind four-bay post-corbel-beam framework, solid front door in fourth bay, set back 150ft from E Palace Ave behind masonry garden wall. Photos 1-3,5 viewed (wall/garden, house through trees).
MATCH: REASSIGNED: top candidate be525b4d (54m2 fragment, 4.9m, score 35.1) rejected as a fragment/auxiliary; chosen second b3af50c0, 496m2, 15.8m, score 24.2, long H-plan mass north of E Palace Ave. Assumptive; anchor unverified.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 19.7m at 180deg, v depth 41.6m, centre offset (1.7,-0.7) from anchor; front/entry side per door spec.
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF='05001182'; NAME='Kelly, Daniel T., House'; GERS='b3af50c0-7b04-45df-abe9-7c3eb03e8386'
ANG=180; EAVE=3.8; TOTAL=4.3; W=19.7; D=41.6; CU=1.7; CV=-0.7
WALL=[0.8, 0.68, 0.52, 1]; ROOF=[0.68, 0.6, 0.5, 1]; ACCENT=[0.32, 0.24, 0.17, 1]; TEXTURE='stucco'; TRIM=[0.52, 0.42, 0.32, 1]
ANCHOR=(-105.92924764347826,35.68723413913044)
FOOTPRINTS=[
 {'gersId': 'b3af50c0-7b04-45df-abe9-7c3eb03e8386', 'version': 2, 'outline': [[-105.9292236, 35.6872371], [-105.9291435, 35.6874183], [-105.9291748, 35.6874235], [-105.9292042, 35.6874594], [-105.9292372, 35.6873885], [-105.9292292, 35.6873837], [-105.9292579, 35.6873173], [-105.9292876, 35.687299], [-105.9292927, 35.6873045], [-105.9293603, 35.6872647], [-105.9293569, 35.6872582], [-105.9293929, 35.6872396], [-105.9293475, 35.6871868], [-105.9293114, 35.687141], [-105.9293503, 35.6870462], [-105.9292602, 35.6870218], [-105.9292379, 35.6870761], [-105.9292038, 35.6870664], [-105.9291676, 35.6871503], [-105.9291748, 35.6871523], [-105.9291395, 35.6871677], [-105.9291587, 35.6871968], [-105.9291833, 35.687186], [-105.9292236, 35.6872371]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000018000000f82a4366787b5ac0878ca262f7d741409f724c16777b5ac00196a652fdd741401c919499777b5ac03d80457efdd741409393e414787b5ac0f5296cabfed74140810e4e9f787b5ac0c092ab58fcd741403f1fc07d787b5ac0d8a66730fcd741402d8320f6787b5ac0cdbc6603fad7414003a5b272797b5ac069c9e369f9d7414057ba1688797b5ac063f20698f9d74140d9ac9fa37a7b5ac0fe18294af8d74140f7f35c957a7b5ac03474a213f8d741409da85b2c7b7b5ac010429b77f7d74140a4c7ef6d7a7b5ac0171fb0bcf5d7414033b385d6797b5ac0d05e7d3cf4d74140c741ae797a7b5ac0a8eb3f21f1d741405d1ec6ff787b5ac0cc519154f0d741400aad3da2787b5ac07eae111cf2d7414069143713787b5ac01917b3caf1d741402ea0617b777b5ac0e2f7808af4d741401c919499777b5ac083ef479bf4d74140ff7a8505777b5ac00c2f771cf5d74140cf520d56777b5ac03bf59210f6d74140525f3bbd777b5ac07022fab5f5d74140f82a4366787b5ac0878ca262f7d74140',-105.92924764347826,35.68723413913044)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2; OU,OV=CU,CV
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing - H-plan five-volume one-story massing
    s.walls(U0+W*0.0,U0+W*0.38,V0+D*0.4,V0+D*1.0,0,3.8); s.box(U0+W*0.0-0.12,U0+W*0.38+0.12,V0+D*0.4-0.12,V0+D*1.0+0.12,3.5199999999999996,4.02,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.62,U0+W*1.0,V0+D*0.4,V0+D*1.0,0,3.8); s.box(U0+W*0.62-0.12,U0+W*1.0+0.12,V0+D*0.4-0.12,V0+D*1.0+0.12,3.5199999999999996,4.02,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.25,U0+W*0.75,V0+D*0.3,V0+D*0.92,0,3.42); s.box(U0+W*0.25-0.12,U0+W*0.75+0.12,V0+D*0.3-0.12,V0+D*0.92+0.12,3.16,3.62,mat='roof')  # stage6: H crossbar demoted below wings  # flat roof/parapet cap
    s.walls(U0+W*0.05,U0+W*0.45,V0+D*0.0,V0+D*0.35,0,3.4); s.box(U0+W*0.05-0.12,U0+W*0.45+0.12,V0+D*0.0-0.12,V0+D*0.35+0.12,3.12,3.62,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.55,U0+W*0.95,V0+D*0.0,V0+D*0.35,0,3.4); s.box(U0+W*0.55-0.12,U0+W*0.95+0.12,V0+D*0.0-0.12,V0+D*0.35+0.12,3.12,3.62,mat='roof')  # flat roof/parapet cap
    # Stage 2: openings/features - French-door solar wall and casements
    for t in (0.1, 0.3, 0.7, 0.9): s.win(F,t,1.05,1.1,2.8,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Bk,t,1.05,1.1,2.8,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Lf,t,1.05,1.1,2.8,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Rt,t,1.05,1.1,2.8,'rect')
    s.win(F,0.5,1.3,0.15,3.15,'door')  # principal entry
    # Stage 3: materials/refinement - Four-bay portal framework, coping band, chimneys
    s.band(U0+W*0.0,U0+W*0.38,V0+D*0.4,V0+D*1.0,3.38,3.7199999999999998,mat='accent',off=0.09)  # coping/cornice band
    s.band(U0+W*0.62,U0+W*1.0,V0+D*0.4,V0+D*1.0,3.38,3.7199999999999998,mat='accent',off=0.09)  # coping/cornice band
    s.band(U0+W*0.25,U0+W*0.75,V0+D*0.3,V0+D*0.92,3.38,3.7199999999999998,mat='accent',off=0.09)  # coping/cornice band
    # (stage 5: detached front portal strip removed; framework rebuilt in terrace court below)
    s.chimney(U0+W*0.3,V0+D*0.6,3.6,4.7,0.72,mat='wall')
    s.chimney(U0+W*0.7,V0+D*0.6,3.6,4.7,0.72,mat='wall')
    for t in (0.32,0.5,0.68): s.win(F,t,1.5,0.25,2.9,'door')  # three French-door pairs of solar wall (centre pair is entry)

    # Stage 5: H-plan/U terrace court + French-door solar wall at scale.
    s.box(U0+W*0.36,U0+W*0.64,V0+D*0.88,V1+0.4,0,0.2,mat='trim')  # flagstone terrace in U court
    s.box(U0+W*0.36,U0+W*0.64,V1+0.15,V1+0.4,0,0.55,mat='wall')  # terrace garden wall, gate gap implied centre
    SF=((U0+W*0.25,V0+D*0.92),(U0+W*0.75,V0+D*0.92))  # recessed solar wall face
    for t in (0.2,0.5,0.8): s.win(SF,t,1.7,0.22,2.95,'door',mat='trim')  # three pairs ten-light French doors
    s.win(SF,0.95,1.05,0.15,2.9,'door',mat='accent')  # solid front door, fourth bay
    for i in range(5): s.column(U0+W*(0.27+i*0.115),V0+D*0.965,0,3.05,0.17,mat='accent')  # four-bay post framework
    s.box(U0+W*0.24,U0+W*0.76,V0+D*0.945,V0+D*0.985,3.05,3.34,mat='accent')  # corbel beam over bays
    for i in range(5): s.box(U0+W*(0.27+i*0.115)-0.22,U0+W*(0.27+i*0.115)+0.22,V0+D*0.94,V0+D*0.99,2.72,3.05,mat='trim')  # corbels
    for (a,b) in ((0.0,0.38),(0.62,1.0)): s.band(U0+W*a,U0+W*b,V0+D*0.4,V0+D*1.0,3.42,3.8,mat='wall',off=0.12)  # parapet mass, front wings

    # Stage 6: H-plan reads - demoted crossbar, inner U-court faces.
    for (a,b) in ((0.38,0.4),(0.6,0.62)): s.box(U0+W*a,U0+W*b,V0+D*0.4,V1,0,3.85,mat='wall')  # court return piers
    for t in (0.25,0.55,0.85):
        s.win(((U0+W*0.38,V0+D*0.55),(U0+W*0.38,V1)),t,1.15,1.0,2.75,'rect',mat='trim')  # inner court windows, west wing
        s.win(((U0+W*0.62,V1),(U0+W*0.62,V0+D*0.55)),t,1.15,1.0,2.75,'rect',mat='trim')  # inner court windows, east wing
    s.box(U0+W*0.34,U0+W*0.66,V0+D*0.86,V1+0.55,0,0.24,mat='trim')  # flagstone terrace, full U court
    s.box(U0+W*0.34,U0+W*0.46,V1+0.3,V1+0.55,0,0.85,mat='wall'); s.box(U0+W*0.54,U0+W*0.66,V1+0.3,V1+0.55,0,0.85,mat='wall')  # garden wall, gate gap centre
    for i in range(5): s.column(U0+W*(0.27+i*0.115),V0+D*0.965,0,3.1,0.21,mat='accent')  # solar-wall posts, thicker
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One-story from Section 7; Overture height 4.31m consistent with parapet.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # stage 6: every material explicit baseColorFactor
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
