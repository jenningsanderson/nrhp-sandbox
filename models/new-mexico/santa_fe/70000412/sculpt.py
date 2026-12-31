#!/usr/bin/env python3
"""El Santuario de Chimayo (70000412), 1 mi. NW of Santa Cruz Reservoir Dam, Chimayo.
Evidence read/viewed: Small adobe pueblo/Spanish Colonial church (built by 1816), low adobe walls over 3 ft thick, wall-enclosed garden/atrium entered through arched gate, two twin tapering front towers with belfries and pointed/pitched caps (added after 1917), pitched metal roof between towers (1930, John Gaw Meem; 1969 survey text calls it flat-roofed), carved main doors, small deep-set windows, viga ceiling and painted reredos inside (not modelled). Church about 60 ft long x 24 ft wide. Photos 1,3,5,7 viewed (front with twin towers and atrium wall, road approach, side wall/towers, gated atrium).
MATCH: No candidates in matches file. NRHP point (-105.927657,35.989716; 105deg55'38"W) lies ~400 m east of the church with no building within 225 m in the Overture dump; the nomination boundary longitudes (105deg55'49"-59"W) and the 15 Santuario Dr geocode (35.9888,-105.93218) place the church ~400 m west. In the dump at that location, chosen GERS e9032a5a-8443-4b3a-aac2-112c9cea5899 v2 (OpenStreetMap+Microsoft ML), area 131.1 m2, height 4.02 m, 14.3x9.2 m parallelogram on a NE axis: area matches the 60x24 ft church (~134 m2) though the ML outline is shorter/wider, likely including tower/atrium-wall edges. Rejected: bb22a081 (507 m2, 48.7 m merged complex west), 1f416816 (264 m2 hall east), 744dc145/15e178a1 north-east (Santo Nino Chapel area, geocode 35.98956,-105.9319), 9ada3d93 (383 m2 south-east). Identity assumptive/provisional: several shrine-complex buildings crowd the site and no footprint is named in Overture.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.5m at 60.4deg, v depth 8.6m, centre offset (0.0,0.0) from anchor; front/entry side per door spec in build().
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF='70000412'; NAME='El Santuario de Chimayo'; GERS='e9032a5a-8443-4b3a-aac2-112c9cea5899'
ANG=60.4; EAVE=4.6; TOTAL=8.6; W=13.5; D=8.6; CU=0.0; CV=0.0
WALL=[0.72, 0.58, 0.44, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.35, 0.24, 0.15, 1]; TEXTURE='stucco'; TRIM=[0.66, 0.58, 0.48, 1]
ANCHOR=(-105.9319955,35.9893665)
FOOTPRINTS=[
 {'gersId': 'e9032a5a-8443-4b3a-aac2-112c9cea5899', 'version': 2, 'outline': [[-105.932001, 35.989443], [-105.932079, 35.989331], [-105.93199, 35.98929], [-105.931912, 35.989402], [-105.932001, 35.989443]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000b7b585e7a57b5ac0c9207711a6fe41407592ad2ea77b5ac0a1f5f065a2fe4140bd8c62b9a57b5ac04221020ea1fe4140ffaf3a72a47b5ac06a4c88b9a4fe4140b7b585e7a57b5ac0c9207711a6fe4140',-105.9319955,35.9893665)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2; OU,OV=CU,CV
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing - adobe nave, front narthex block, twin tapering towers
    s.walls(U0,U0+10.2,V0+0.7,V1-0.7,0,4.6)  # nave
    s.roof_gable(U0,U0+10.6,V0+0.5,V1-0.5,4.6,5.8,axis='u',over=0.25)  # pitched metal roof (1930)
    s.walls(U0+10.2,U1,V0,V1,0,5.0); s.box(U0+10.08,U1+0.12,V0-0.12,V1+0.12,4.74,5.14,mat='roof')  # front facade/narthex block
    s.walls(U0+11.0,U1,V0,V0+2.1,0,7.2); s.walls(U0+11.0,U1,V1-2.1,V1,0,7.2)  # twin front towers
    # Stage 2: openings/features - carved main door, belfry arches, small deep-set side windows
    s.win(Rt,0.5,1.5,0.1,2.9,'door')  # main doors, front (+u)
    s.win(Rt,0.5,0.8,3.6,4.6,'arch')  # front window above door
    s.win(Rt,0.14,0.85,5.4,6.8,'arch'); s.win(Rt,0.86,0.85,5.4,6.8,'arch')  # belfry openings, front
    SN=((U0,V1-0.7),(U0+10.2,V1-0.7)); SS=((U0+10.2,V0+0.7),(U0,V0+0.7)); RW=((U0,V0+0.7),(U0,V1-0.7))
    for t in (0.25,0.5,0.75): s.win(SN,t,0.75,2.2,3.4); s.win(SS,t,0.75,2.2,3.4)  # small nave windows
    s.win(RW,0.5,0.8,2.6,3.8,'arch')  # rear/altar-end window
    # Stage 3: materials/refinement - tower caps, crosses, parapet band
    s.pyramid(U1-1.25,V0+1.05,1.35,1.25,7.2,8.6)  # pointed tower cap, south tower
    s.pyramid(U1-1.25,V1-1.05,1.35,1.25,7.2,8.6)  # pointed tower cap, north tower
    for v in (V0+1.05,V1-1.05):
        s.box(U1-1.32,U1-1.18,v-0.05,v+0.05,8.55,9.35,mat='accent')  # cross upright
        s.box(U1-1.32,U1-1.18,v-0.32,v+0.32,8.95,9.08,mat='accent')  # cross arm
    s.band(U0,U0+10.2,V0+0.7,V1-0.7,4.34,4.58,mat='accent',off=0.05)  # adobe parapet band
    s.steps(Rt,0.5,w=2.4,top=0.3,n=2)

    # Stage 5: atrium wall/gate, tower taper/buttresses, carved door at scale.
    # Atrium court in front of facade (+u beyond U1), low adobe walls + gate.
    s.box(U1+4.6,U1+5.0,V0-1.2,V0+2.6,0,2.3,mat='wall')  # atrium front wall, south of gate
    s.box(U1+4.6,U1+5.0,V1-2.6,V1+1.2,0,2.3,mat='wall')  # atrium front wall, north of gate
    s.box(U1,U1+5.0,V0-1.2,V0-0.8,0,2.3,mat='wall'); s.box(U1,U1+5.0,V1+0.8,V1+1.2,0,2.3,mat='wall')  # atrium side walls
    s.box(U1+4.6,U1+5.0,V0+2.6,V1-2.6,2.05,2.55,mat='wall')  # gate lintel band over opening
    s.win(((U1+5.0,V0+2.6),(U1+5.0,V1-2.6)),0.5,1.7,0.1,2.05,'arch',mat='accent')  # arched atrium gate
    s.box(U1,U1+4.6,V0-0.8,V1+0.8,0,0.16,mat='trim')  # atrium garden floor
    for v in (V0+1.05,V1-1.05):  # tapering tower bases / buttresses
        s.box(U1-2.1,U1+0.45,v-1.35,v+1.35,0,2.6,mat='wall')
        s.box(U1-1.95,U1+0.25,v-1.2,v+1.2,2.6,5.0,mat='wall')
    s.win(Rt,0.5,1.85,0.08,3.05,'door',mat='accent')  # carved main doors at scale
    s.box(U1-0.05,U1+0.22,OV-1.15,OV+1.15,3.05,3.38,mat='accent')  # door lintel

    # Stage 6: church dominates compressed footprint; atrium demoted.
    for v in (V0+1.05,V1-1.05):
        s.win(((U1,v-1.05),(U1,v+1.05)),0.5,1.05,5.25,6.95,'arch',mat='trim')  # belfry arches at scale
        s.box(U1-1.45,U1-1.05,v-0.07,v+0.07,8.5,9.55,mat='accent')  # cross upright, larger
        s.box(U1-1.45,U1-1.05,v-0.42,v+0.42,9.08,9.24,mat='accent')  # cross arm, larger
    for t in (0.18,0.42,0.66,0.9):
        s.box(U0+10.2*t-0.42,U0+10.2*t+0.42,V1-1.05,V1-0.55,0,3.4,mat='wall')  # nave buttresses, north
        s.box(U0+10.2*t-0.42,U0+10.2*t+0.42,V0+0.55,V0+1.05,0,3.4,mat='wall')  # nave buttresses, south
    s.box(U0-0.25,U0+10.85,OV-0.16,OV+0.16,5.72,5.94,mat='accent')  # pitched metal roof ridge cap, length reads
    s.band(U1+4.6,U1+5.0,V0-1.2,V1+1.2,2.3,2.52,mat='wall',off=0.06)  # atrium wall coping, demoted vs towers
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Nave parapet 4.6 m, pitched roof ridge 5.8 m, twin towers 7.2 m with caps to 8.6 m, from photos. Overture height 4.02 m is nave-wall scale.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # stage 6: every material explicit baseColorFactor
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
