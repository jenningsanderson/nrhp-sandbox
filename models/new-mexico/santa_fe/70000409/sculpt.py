#!/usr/bin/env python3
"""Davey, Randall, House (70000409), Upper Canyon Rd., Santa Fe.
Evidence read/viewed: 1847 Army sawmill converted by Randall Davey 1920: two-story main building, stone first floor (exposed inside, plastered outside today), adobe second floor flat roof, round ceiling beams/vigas, Territorial-style doors/windows, corner fireplaces, guesthouse adobe and former stables/studio clustered around (not modelled), walled courtyard to studio north. Photos viewed (exterior through trees, courtyard/studio, interiors).
MATCH: REASSIGNED by name from Overture dump: candidates near NRHP point all >123m score 0 (point displaced ~620m SW of 1800 Upper Canyon Road); chosen named 'Randall Davey House' GERS a8739b57 v2, 319m2, from same Overture 2026-12-16.0 dump, two floors in Overture. Anchor = that footprint vertex-mean, unverified.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 24.1m at -90deg, v depth 13.3m, centre offset (-2.7,0.5) from anchor; front/entry side per door spec.
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF='70000409'; NAME='Davey, Randall, House'; GERS='a8739b57-c543-4d02-b579-a28bf08f297e'
ANG=-90; EAVE=6.6; TOTAL=7.2; W=24.1; D=13.3; CU=-2.7; CV=0.5
WALL=[0.8, 0.68, 0.54, 1]; ROOF=[0.7, 0.64, 0.55, 1]; ACCENT=[0.34, 0.26, 0.19, 1]; TEXTURE='stucco'; TRIM=[0.62, 0.55, 0.46, 1]
ANCHOR=(-105.88853927142858,35.68951722857143)
FOOTPRINTS=[
 {'gersId': 'a8739b57-c543-4d02-b579-a28bf08f297e', 'version': 2, 'outline': [[-105.8884713, 35.6894789], [-105.8884554, 35.6896045], [-105.8884938, 35.6896077], [-105.8884876, 35.6896568], [-105.8885946, 35.6896657], [-105.8886116, 35.6895313], [-105.8886137, 35.6895151], [-105.8886172, 35.6894872], [-105.888608, 35.6894864], [-105.8886129, 35.6894476], [-105.8885365, 35.6894412], [-105.8885387, 35.6894242], [-105.888458, 35.6894175], [-105.8884505, 35.6894771], [-105.8884713, 35.6894789]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000f000000d13bbab6dc785ac01a6437d840d8414018bd0974dc785ac05456d3f544d84140b96c1915dd785ac0ef48ab1045d84140b33918fbdc785ac065bb8cac46d84140be99e2bbde785ac0235635f746d8414029363003df785ac0c088c78f42d84140c311ff0bdf785ac0914ce20742d84140702aad1adf785ac05c81d71d41d84140b2bd16f4de785ac0b584211741d841407013a408df785ac02127a7d13fd84140593332c8dd785ac0eb41f79b3fd84140be6e6cd1dd785ac015095c0d3fd84140a777f17edc785ac021e527d53ed841405a677c5fdc785ac0a3eb1dc940d84140d13bbab6dc785ac01a6437d840d84140',-105.88853927142858,35.68951722857143)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2; OU,OV=CU,CV
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing - Two-story sawmill block plus low wing
    s.walls(U0+W*0.05,U0+W*0.95,V0+D*0.08,V0+D*1.0,0,6.6); s.box(U0+W*0.05-0.12,U0+W*0.95+0.12,V0+D*0.08-0.12,V0+D*1.0+0.12,6.319999999999999,6.819999999999999,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.15,U0+W*0.85,V0+D*0.0,V0+D*0.35,0,3.6); s.box(U0+W*0.15-0.12,U0+W*0.85+0.12,V0+D*0.0-0.12,V0+D*0.35+0.12,3.3200000000000003,3.8200000000000003,mat='roof')  # flat roof/parapet cap
    # Stage 2: openings/features - Territorial windows both floors
    for t in (0.083, 0.25, 0.75, 0.917): s.win(F,t,1.05,1.1,2.9,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(F,t,1.05,4.1,5.9,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Bk,t,1.05,1.1,2.9,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Bk,t,1.05,4.1,5.9,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Lf,t,1.05,1.1,2.9,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Lf,t,1.05,4.1,5.9,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Rt,t,1.05,1.1,2.9,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Rt,t,1.05,4.1,5.9,'rect')
    s.win(F,0.5,1.4,0.15,3.25,'door')  # principal entry
    # Stage 3: materials/refinement - Stone band, parapet band, chimneys
    s.band(U0+W*0.05,U0+W*0.95,V0+D*0.08,V0+D*1.0,6.18,6.52,mat='accent',off=0.09)  # coping/cornice band
    s.chimney(U0+W*0.3,V0+D*0.6,6.4,7.5,0.72,mat='wall')
    s.chimney(U0+W*0.7,V0+D*0.6,6.4,7.5,0.72,mat='wall')
    s.band(U0+W*0.05,U0+W*0.95,V0+D*0.08,V1,0,3.3,mat='trim',off=0.09)  # stage6: uniform stone ground floor (trim=stone), not patchy accent

    # Stage 5: stone base fixed, vigas, walled courtyard, trim at scale.
    s.band(U0+W*0.05,U0+W*0.95,V0+D*0.08,V1,6.18,6.62,mat='wall',off=0.12)  # parapet mass, flat roof
    for i in range(9): s.box(U0+W*(0.1+i*0.1)-0.11,U0+W*(0.1+i*0.1)+0.11,V1-0.15,V1+0.75,5.95,6.22,mat='accent')  # viga ends, front
    for t in (0.083,0.25,0.417,0.583,0.75,0.917): s.box(U0+W*t-0.72,U0+W*t+0.72,V1-0.03,V1+0.15,5.9,6.16,mat='trim')  # Territorial lintels, upper row
    s.box(U0+W*0.02,U0+W*0.42,V1+2.6,V1+2.85,0,1.9,mat='wall')  # walled courtyard wall, front-left
    s.box(U0+W*0.58,U0+W*0.98,V1+2.6,V1+2.85,0,1.9,mat='wall')  # courtyard wall, front-right (gate gap centre)
    s.box(U0+W*0.02,U0+W*0.05,V1,V1+2.85,0,1.9,mat='wall'); s.box(U0+W*0.95,U0+W*0.98,V1,V1+2.85,0,1.9,mat='wall')  # courtyard returns
    s.win(((U0+W*0.42,V1+2.85),(U0+W*0.58,V1+2.85)),0.5,1.8,0.1,1.85,'arch',mat='accent')  # courtyard gate

    # Stage 6: uniform stone base; demoted guesthouse/stables cluster at courtyard.
    for h in (0.82,1.64,2.46): s.band(U0+W*0.05,U0+W*0.95,V0+D*0.08,V1,h,h+0.12,mat='accent',off=0.11)  # stone course lines
    s.walls(U0+W*0.0,U0+W*0.3,V1+3.1,V1+6.4,0,3.0); s.box(U0-0.1,U0+W*0.3+0.1,V1+3.0,V1+6.5,2.76,3.16,mat='roof')  # guesthouse, demoted low adobe (approx. cluster position)
    s.walls(U0+W*0.68,U1,V1+3.1,V1+6.2,0,2.6); s.box(U0+W*0.68-0.1,U1+0.1,V1+3.0,V1+6.3,2.38,2.76,mat='roof')  # former stables/studio, demoted (approx.)
    for t in (0.3,0.7): s.win(((U0,V1+6.4),(U0+W*0.3,V1+6.4)),t,0.95,1.0,2.45,'rect',mat='trim')
    s.win(((U0+W*0.68,V1+6.2),(U1,V1+6.2)),0.5,1.7,0.1,2.3,'door',mat='trim')  # stable doors
    for (u,v) in ((U0+W*0.08,V1-0.6),(U0+W*0.92,V1-0.6)): s.chimney(u,v,6.4,7.55,0.82,mat='wall')  # corner fireplaces
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two-story from nomination/Overture num_floors=2; no Overture height.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # stage 6: every material explicit baseColorFactor
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
