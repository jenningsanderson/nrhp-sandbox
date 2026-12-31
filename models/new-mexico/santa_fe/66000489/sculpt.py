#!/usr/bin/env python3
"""Palace of the Governors (66000489), Palace Avenue at Santa Fe Plaza, Santa Fe.
Evidence read/viewed: Large one-story adobe Spanish-Pueblo Revival, rooms enclosing long interior placita, tan cement stucco, slightly pitched metal roofs behind parapets south/west and flat asphalt north/east, main south facade long portal on 15 massive posts with carved corbels, projecting viga ends and 19 canales, white wall under portal, dark-green Territorial doors/windows (9/6, 15/15 double-hung, panel doors with transoms), east library wing 1930, north rooms 1909-13. Photo 1 viewed (south portal facade); Section 7/NHL description read.
MATCH: Chosen top GERS, score 115.0 point-in-footprint, name-sim 1.00 'Palace of the Governors', 1942m2 courtyard ring. Separate portal-strip candidate 187c4025 (408m2, 0.9m) noted as portal footprint, not chosen; portal modelled in front of south wing.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 81.3m at 180deg, v depth 53.0m, centre offset (2.4,7.2) from anchor; front/entry side per door spec.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='66000489'; NAME='Palace of the Governors'; GERS='f394e5cc-49d0-4ddd-9cf6-a7dc5925c3d4'
ANG=180; EAVE=4.6; TOTAL=5.1; W=81.3; D=53.0; CU=2.4; CV=7.2
WALL=[0.8, 0.68, 0.54, 1]; ROOF=[0.7, 0.64, 0.55, 1]; ACCENT=[0.2, 0.32, 0.24, 1]; TEXTURE='stucco'
ANCHOR=(-105.93812971304347,35.68800522608696)
FOOTPRINTS=[
 {'gersId': 'f394e5cc-49d0-4ddd-9cf6-a7dc5925c3d4', 'version': 2, 'outline': [[-105.9384733, 35.6880978], [-105.938551, 35.688117], [-105.9386346, 35.6878945], [-105.9377901, 35.6876852], [-105.9376849, 35.6879651], [-105.9376776, 35.6879846], [-105.9376858, 35.6879866], [-105.9378054, 35.6880163], [-105.9379821, 35.6880601], [-105.9379874, 35.6880461], [-105.9380129, 35.6880525], [-105.9380847, 35.6880703], [-105.938079, 35.6880855], [-105.9385223, 35.6881954], [-105.9385432, 35.6881398], [-105.938028, 35.6880121], [-105.9378424, 35.687966], [-105.9378887, 35.6878428], [-105.9379183, 35.6878502], [-105.938311, 35.6879475], [-105.9385065, 35.687996], [-105.9384848, 35.6880538], [-105.9384894, 35.688055], [-105.9384733, 35.6880978]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000018000000d4ea50f20f7c5ac08bb9b59613d8414033a83638117c5ac02b69c53714d841403879db96127c5ac0944c4eed0cd84140ce80c4c0047c5ac0bbf8911106d84140fedc8607037c5ac00aa58a3d0fd84140468ce8e8027c5ac069931ee10fd841401c3b4d0b037c5ac00a8be5f10fd84140c8c0f000057c5ac0b6ce09eb10d84140f0ee12e6077c5ac05c97755a12d84140d8c34dfc077c5ac0f7d104e511d84140792e4267087c5ac02cb7b41a12d8414031d86894097c5ac0a9ec05b012d841401f84807c097c5ac008ad872f13d841404544d6bf107c5ac0fa2070c916d8414086787f17117c5ac0ba0908f714d84140deae97a6087c5ac04b60cec710d841405633219c057c5ac0466117450fd841406e72535e067c5ac000659d3b0bd841407a347ada067c5ac006c6b0790bd84140889e94490d7c5ac0b7eee6a90ed841405725917d107c5ac0b0e3bf4010d84140c2f28c22107c5ac0bb719c2512d841402129d835107c5ac0b56cad2f12d84140d4ea50f20f7c5ac08bb9b59613d84140',-105.93812971304347,35.68800522608696)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2; OU,OV=CU,CV
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing - Courtyard ring: south/west/east/north wings
    s.walls(U0+W*0.0,U0+W*1.0,V0+D*0.68,V0+D*1.0,0,4.6); s.box(U0+W*0.0-0.12,U0+W*1.0+0.12,V0+D*0.68-0.12,V0+D*1.0+0.12,4.319999999999999,4.819999999999999,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.0,U0+W*0.16,V0+D*0.0,V0+D*0.78,0,4.4); s.box(U0+W*0.0-0.12,U0+W*0.16+0.12,V0+D*0.0-0.12,V0+D*0.78+0.12,4.12,4.62,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.84,U0+W*1.0,V0+D*0.0,V0+D*0.78,0,4.4); s.box(U0+W*0.84-0.12,U0+W*1.0+0.12,V0+D*0.0-0.12,V0+D*0.78+0.12,4.12,4.62,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.0,U0+W*1.0,V0+D*0.0,V0+D*0.2,0,4.2); s.box(U0+W*0.0-0.12,U0+W*1.0+0.12,V0+D*0.0-0.12,V0+D*0.2+0.12,3.92,4.42,mat='roof')  # flat roof/parapet cap
    # Stage 2: openings/features - Territorial doors/windows on all facades
    for t in (0.038, 0.115, 0.192, 0.269, 0.346, 0.423, 0.577, 0.654, 0.731, 0.808, 0.885, 0.962): s.win(F,t,1.05,1.1,3.1,'rect')
    for t in (0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955): s.win(Bk,t,1.05,1.1,3.1,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Lf,t,1.05,1.1,3.1,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Rt,t,1.05,1.1,3.1,'rect')
    s.win(F,0.5,2.0,0.15,3.45,'door')  # principal entry
    # Stage 3: materials/refinement - 15-post south portal, viga/canale ends
    s.box(U0+W*0.04,U0+W*0.96,V1,V1+3.2,3.62,3.9,mat='roof')  # portal/portale roof
    s.box(U0+W*0.04,U0+W*0.96,V1,V1+3.2,0,0.16,mat='accent')  # portal floor/banco slab
    for i in range(15): s.column(U0+W*0.06+i*W*0.063,V1+3.0,0,3.85,0.3,mat='trim')  # stage5: 15 massive portal posts at scale
    for i in range(10): s.box(U0+W*0.08+i*W*0.09-0.13,U0+W*0.08+i*W*0.09+0.13,V1,V1+0.7,4.25,4.5,mat='accent')  # viga ends / canales through parapet (19 documented, 10 modelled)

    # Stage 5: south portal at scale - white wall, corbels, vigas, canales.
    s.box(U0+W*0.03,U0+W*0.97,V1-0.06,V1+0.14,0,3.62,mat='trim')  # white wall under portal
    for t in (0.115,0.192,0.269,0.346,0.423,0.577,0.654,0.731,0.808,0.885):  # dark-green Territorial openings on white wall
        s.win(((U0+W*0.03,V1+0.14),(U0+W*0.97,V1+0.14)),t,1.15,0.9,3.15,'rect',mat='accent')
    s.win(((U0+W*0.03,V1+0.14),(U0+W*0.97,V1+0.14)),0.5,2.1,0.12,3.4,'door',mat='accent')  # central panel doors
    for i in range(15):
        u=U0+W*0.06+i*W*0.063
        s.box(u-0.42,u+0.42,V1+2.62,V1+3.38,3.42,3.85,mat='accent')  # carved corbel capital
        s.box(u-0.34,u+0.34,V1+2.7,V1+3.3,0,0.5,mat='trim')  # post base/banco
    s.box(U0+W*0.03,U0+W*0.97,V1+2.68,V1+3.32,3.8,4.18,mat='accent')  # portal beam
    for i in range(19): s.box(U0+W*(0.05+i*0.05)-0.13,U0+W*(0.05+i*0.05)+0.13,V1-0.2,V1+0.95,4.28,4.56,mat='accent')  # 19 canales
    for i in range(24): s.box(U0+W*(0.045+i*0.04)-0.1,U0+W*(0.045+i*0.04)+0.1,V1-0.15,V1+0.7,3.98,4.24,mat='trim')  # projecting viga ends
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One-story from description; Overture height 5.0m consistent with parapet.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage 5: explicit baseColorFactor on every material
if __name__=="__main__":
    main()
