#!/usr/bin/env python3
"""U.S. Courthouse (73001152), Federal Pl., Santa Fe.
Evidence read/viewed: Stone U.S. Courthouse begun 1853, completed 1889, 60x140ft original, basement plus two floors, Greek Revival stone porticoes (west original remains), first-floor flat-arch windows, second-floor arched heads, dressed-stone quoins/lintels, pedimented roof hipped at east/west ends, central entrance; 1926 50x140ft north building and connecting vestibule, south portico replaced by classic-revival entrance with engaged Doric pilasters, east entrance added. Photos viewed (south pediment facade, arched windows, stone walls).
MATCH: Chosen top/nearest GERS, score 39.6, dist 0.4m, named 'Santiago E. Campos United States Courthouse', 1696m2 merging 1889 block + 1926 north building + vestibule. Anchor unverified (merged).
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 48.8m at 175deg, v depth 52.1m, centre offset (1.1,-5.5) from anchor; front/entry side per door spec.
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF='73001152'; NAME='U.S. Courthouse'; GERS='dac865f9-dac7-4cd3-9c05-bd29e730ebfd'
ANG=175; EAVE=9.2; TOTAL=11.8; W=48.8; D=52.1; CU=1.1; CV=-5.5
WALL=[0.68, 0.58, 0.48, 1]; ROOF=[0.48, 0.46, 0.44, 1]; ACCENT=[0.82, 0.76, 0.66, 1]; TEXTURE='ashlar'; TRIM=[0.85, 0.80, 0.70, 1]
ANCHOR=(-105.93757256842106,35.690916873684216)
FOOTPRINTS=[
 {'gersId': 'dac865f9-dac7-4cd3-9c05-bd29e730ebfd', 'version': 2, 'outline': [[-105.9372622, 35.6911163], [-105.9377097, 35.6912391], [-105.937768, 35.6911105], [-105.9375673, 35.6910505], [-105.9376212, 35.6909241], [-105.9378371, 35.690978], [-105.9378973, 35.6908044], [-105.9376987, 35.690759], [-105.9376725, 35.6907531], [-105.9376453, 35.6907468], [-105.9376169, 35.6907403], [-105.9374033, 35.6906915], [-105.9373696, 35.6907782], [-105.937339, 35.6908567], [-105.937559, 35.6909173], [-105.9375531, 35.6909327], [-105.9375271, 35.6910003], [-105.9375133, 35.691037], [-105.9373182, 35.6909848], [-105.9372622, 35.6911163]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000014000000bb31981afc7b5ac0c31db97f76d8414016a98b6f037c5ac0b51bd8857ad8414010cf1264047c5ac00bb6114f76d8414023d3461a017c5ac036b1c05774d84140528259fc017c5ac055c26e3370d841406e5ee685057c5ac0b42094f771d841406ea06582067c5ac069f750476cd841401c806841037c5ac0763579ca6ad84140f37684d3027c5ac0290efb986ad84140e1af6e61027c5ac088e821646ad84140526b50ea017c5ac0be439b2d6ad84140662a696afe7b5ac006103e9468d84140ef1010ddfd7b5ac016e5886b6bd84140fb90b75cfd7b5ac07a5c0afe6dd8414082c476f7007c5ac0cdde63fa6fd84140dcb0b7de007c5ac0551e937b70d841404767aa71007c5ac05a03a5b272d841402ac4c837007c5ac0b9a981e673d8414085bc7905fd7b5ac03d049f3072d84140bb31981afc7b5ac0c31db97f76d84140',-105.93757256842106,35.690916873684216)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2; OU,OV=CU,CV
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing - 1889 stone block with pedimented roof plus 1926 north block
    s.walls(U0+W*0.0,U0+W*1.0,V0+D*0.42,V0+D*1.0,0,9.2); s.roof_hip(U0+W*0.0,U0+W*1.0,V0+D*0.42,V0+D*1.0,9.2,TOTAL,8.0,over=0.35)  # stage6: pedimented hip, hipped ends
    s.walls(U0+W*0.05,U0+W*0.95,V0+D*0.0,V0+D*0.48,0,6.95); s.box(U0+W*0.05-0.12,U0+W*0.95+0.12,V0+D*0.0-0.12,V0+D*0.48+0.12,6.68,7.16,mat='roof')  # stage6: 1926 north addition demoted further
    # Stage 2: openings/features - Flat-arch first floor, arched second floor
    for t in (0.045, 0.136, 0.227, 0.318, 0.409, 0.591, 0.682, 0.773, 0.864, 0.955): s.win(F,t,1.05,1.3,3.9,'arch')
    for t in (0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955): s.win(F,t,1.05,5.2,8.2,'arch')
    for t in (0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955): s.win(Bk,t,1.05,1.3,3.9,'arch')
    for t in (0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955): s.win(Bk,t,1.05,5.2,8.2,'arch')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Lf,t,1.05,1.3,3.9,'arch')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Lf,t,1.05,5.2,8.2,'arch')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Rt,t,1.05,1.3,3.9,'arch')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Rt,t,1.05,5.2,8.2,'arch')
    s.win(F,0.5,2.0,0.15,4.25,'door')  # principal entry
    # Stage 3: materials/refinement - South entrance projection, quoin-tone band, steps
    s.band(U0+W*0.0,U0+W*1.0,V0+D*0.42,V0+D*1.0,8.78,9.12,mat='accent',off=0.09)  # coping/cornice band
    for t in (0.14,0.26,0.38,0.62,0.74,0.86): s.win(F,t,1.3,5.2,8.4,'arch')  # second-floor arched heads
    s.box(U0+W*0.42,U0+W*0.58,V1,V1+1.6,0,4.6,mat='accent')  # south entrance, engaged Doric pilasters simplified
    s.win(((U0+W*0.42,V1+1.6),(U0+W*0.58,V1+1.6)),0.5,2.0,0.25,3.8,'door')
    s.steps(F,0.5,w=3.0,top=0.7,n=3)  # exterior stone stair to entrance level

    # Stage 5: Greek Revival west portico/pediment, quoins, pilaster entrance.
    for i in range(6): s.column(U0-2.7,V0+D*(0.5+i*0.096),0,7.6,0.34,mat='accent')  # west portico columns at scale
    s.box(U0-3.3,U0+0.1,V0+D*0.44,V1-0.5,7.6,8.25,mat='accent')  # portico entablature
    s.roof_gable(U0-3.3,U0+0.1,V0+D*0.44,V1-0.5,8.25,10.4,axis='v',over=0.25)  # pedimented portico roof
    s.box(U0-3.3,U0,V0+D*0.44,V1-0.5,0,0.55,mat='trim')  # portico podium/steps base
    for (u,v) in ((U0,V1),(U1,V1),(U0,V0+D*0.42),(U1,V0+D*0.42)):  # dressed-stone quoins
        for h in (0.6,2.2,3.8,5.4,7.0): s.box(u-0.42,u+0.42,v-0.42,v+0.42,h,h+0.85,mat='accent')
    for i in range(4): s.box(U0+W*(0.44+i*0.04)-0.2,U0+W*(0.44+i*0.04)+0.2,V1+1.55,V1+1.85,0,4.6,mat='trim')  # Doric pilasters, south entrance
    s.box(U0+W*0.4,U0+W*0.6,V1+1.45,V1+1.95,4.6,5.05,mat='accent')  # south entrance entablature/pediment band
    s.band(U0,U1,V0+D*0.42,V1,8.75,9.18,mat='accent',off=0.11)  # cornice at scale, 1889 block

    # Stage 6: pedimented hip roof; 1926 addition demoted; junction reads.
    s.box(U0+W*0.44,U0+W*0.56,V0+D*0.4,V0+D*0.52,0,5.2,mat='trim')  # connecting vestibule, plain/demoted
    s.band(U0+W*0.05,U0+W*0.95,V0,V0+D*0.48,6.55,6.95,mat='accent',off=0.1)  # 1926 cornice, below 1889 cornice
    for t in (0.16,0.32,0.68,0.84): s.win(((U0+W*0.05,V0),(U0+W*0.95,V0)),t,1.15,3.9,6.1,'arch',mat='trim')  # 1926 windows, plainer
    s.box(U0+W*0.18,U0+W*0.82,V1-0.4,V1+0.05,9.05,9.55,mat='accent')  # pediment base band, south front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Basement plus two tall floors from nomination; Overture height 8.88m consistent with eave.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # stage 6: every material explicit baseColorFactor
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
