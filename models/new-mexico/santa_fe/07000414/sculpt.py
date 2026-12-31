#!/usr/bin/env python3
"""Dodge--Bailey House (07000414), 3775 Old Santa Fe Trail, Santa Fe.
Evidence read/viewed: 1940 John Gaw Meem Pueblo/Territorial Revival house (1957 north addition), one-story multi-massed earth-colored stucco, flat roofs/parapets, front elevation over 95 ft, set back ~150 ft east of Old Santa Fe Trail on lower Sun Mountain. West-to-east progression garage -> inset portal/service -> living/dining -> bedrooms; nearly square 38x42 ft east block; hierarchy of heights (living/dining highest, bedrooms lower, garage lowest); battered garage corners with wood multi-panel doors and white-painted grille windows; portal over 25 ft with post/corbel structure, viga ends through parapet, carved balusters; oversized 8-ft wood double-hung front window with pediment/dentils; other wood double-hung 8/8, 12/8, 6/8 with pedimented territorial trim, white-painted; north elevation large 12-light dining window flanked by 4-light doors; canales; corner fireplaces. Original 2,229 sq ft excl. garage plus 375 sq ft addition. Photos 1,3,5,7,9 viewed (site/Sun Mountain, portal, oversized window, north French doors, entry).
MATCH: REASSIGNED. Matches file gives this ref the identical NRHP point and sole candidate as Jones (03001411) because both nominations print UTM 13 418580 3953490; that point is the Jones house NE of Santa Fe, not 3775 Old Santa Fe Trail. Address geocode (35.65934,-105.91954) and published coordinates (35.6593609,-105.9202517) place Dodge-Bailey on lower Sun Mountain; in the Overture dump the isolated footprint 5e4b1a6c-68ce-44c0-9cc8-55498c5a0f3a v1 (OpenStreetMap, 325.7 m2, 32.3x17.7 m envelope) sits 19 m from the published coordinates with the next building 118 m away. Area fits 2,229+375 sq ft (242 m2) plus two-car garage; long front (~29 m envelope vs 'over 95 ft') and square east block fit Section 7. The Jones candidate e03bafab was rejected for this ref. Identity assumptive in form (no score from matcher) but convergent by address, isolation, size and plan.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 30.0m at -61.4deg, v depth 16.0m, centre offset (3.15,0.0) from anchor; front/entry side per door spec in build().
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF='07000414'; NAME='Dodge--Bailey House'; GERS='5e4b1a6c-68ce-44c0-9cc8-55498c5a0f3a'
ANG=-61.4; EAVE=3.9; TOTAL=4.3; W=30.0; D=16.0; CU=3.15; CV=0.0
WALL=[0.72, 0.58, 0.45, 1]; ROOF=[0.64, 0.58, 0.5, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE='stucco'; TRIM=[0.40, 0.28, 0.18, 1]
ANCHOR=(-105.92004918,35.65940689)
FOOTPRINTS=[
 {'gersId': '5e4b1a6c-68ce-44c0-9cc8-55498c5a0f3a', 'version': 1, 'outline': [[-105.9201922, 35.6594523], [-105.9200532, 35.6593499], [-105.9200881, 35.6593186], [-105.91998, 35.659239], [-105.9198903, 35.6593194], [-105.9200403, 35.6594299], [-105.9199862, 35.6594784], [-105.9200349, 35.6595143], [-105.9200891, 35.6594657], [-105.9201375, 35.6595014], [-105.9201922, 35.6594523]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b0000003242d36de47a5ac0d0e2d6ee68d441402125d126e27a5ac0798fd89365d4414015bc32b9e27a5ac07f52488d64d44140573ecbf3e07a5ac0b69f8cf161d44140179a907bdf7a5ac0264ffe9364d4414021e0b5f0e17a5ac09540ef3268d441405d71cc0de17a5ac08e35c8c969d441406fab0fdae17a5ac046dfeef66ad44140fd7964bde27a5ac0b82a3f5f69d44140af946588e37a5ac04755b88a6ad441403242d36de47a5ac0d0e2d6ee68d44140',-105.92004918,35.65940689)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2; OU,OV=CU,CV
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing - garage (NW) -> portal/service -> square east block, height hierarchy
    s.walls(U0,U0+8,V0+1,V1-5,0,2.9); s.box(U0-0.12,U0+8.12,V0+0.88,V1-4.88,2.66,3.04,mat='roof')  # two-car garage, lowest
    s.walls(U0+8,U0+17,V0+4,V1,0,3.3); s.box(U0+7.88,U0+17.12,V0+3.88,V1+0.12,3.04,3.44,mat='roof')  # portal/service zone behind inset portal
    s.walls(U0+17,U0+23.5,V0,V1-3,0,3.9); s.box(U0+16.88,U0+23.62,V0-0.12,V1-2.88,3.64,4.04,mat='roof')  # living/dining, highest
    s.walls(U0+23.5,U1,V0,V1-3,0,3.4); s.box(U0+23.38,U1+0.12,V0-0.12,V1-2.88,3.14,3.54,mat='roof')  # bedrooms, lower
    s.walls(U0+20,U1,V1-3,V1,0,2.88); s.box(U0+19.88,U1+0.12,V1-3.12,V1+0.12,2.64,3.02,mat='roof')  # stage6: 1957 north addition demoted
    # Stage 2: openings/features - white double-hung windows, portal doors, garage doors
    FG=((U0+8,V0+1),(U0,V0+1)); FP=((U0+17,V0+4),(U0+8,V0+4)); FE=((U1,V0),(U0+17,V0))
    BN=((U0+8,V1),(U1,V1)); RE=((U1,V1-3),(U1,V0)); LW=((U0,V0+1),(U0,V1-5))
    for t in (0.3,0.72): s.win(FG,t,2.4,0.1,2.3,'door')  # wood multi-panel garage doors
    for t in (0.25,0.5,0.75): s.win(FP,t,0.9,1.2,2.5)  # portal casements/grilles
    s.win(FP,0.08,1.1,0.1,2.6,'door')  # 15-panel front door at portal east end
    s.win(FE,0.72,1.5,0.15,2.6)  # oversized 8-ft double-hung window, sill near grade
    for t in (0.25,0.45): s.win(FE,t,1.0,1.0,2.5)
    s.win(BN,0.62,2.2,0.9,2.8)  # north 12-light dining window
    for t in (0.5,0.74): s.win(BN,t,1.0,0.2,2.6,'door')  # flanking 4-light doors
    for t in (0.12,0.3,0.9): s.win(BN,t,1.0,1.0,2.5)
    s.win(RE,0.3,1.1,1.0,2.6); s.win(RE,0.75,1.1,1.0,2.6)  # east end 12/8 windows
    s.win(LW,0.5,0.9,1.7,2.5)  # high garage grille window
    # Stage 3: materials/refinement - inset portal posts/corbels, viga ends, pediment band, chimneys
    s.box(U0+8,U0+17,V0+0.6,V0+4.0,2.8,3.0,mat='roof')  # portal roof, over 25 ft
    for i in range(4): s.column(U0+8.6+i*2.6,V0+1.0,0,2.8,0.13)
    s.box(U0+8,U0+17,V0+0.6,V0+4.0,0,0.14,mat='trim')  # flagstone portal floor
    s.brackets(FE,3.55,n=8); s.brackets(FP,3.15,n=6)  # viga ends through front parapets
    s.box(U0+18.6,U0+21.4,V0-0.16,V0-0.02,2.62,2.86,mat='accent')  # pediment/dentil band over oversized window
    s.band(U0+17,U1,V0,V1-3,3.62,3.86,mat='accent',off=0.05)  # white territorial trim line, east block
    for u,v in ((U0+20,V1-4.5),(U1-2,V0+2.5)): s.chimney(u,v,3.2,4.5,0.7)
    s.steps(FP,0.08,w=2.0,top=0.35,n=2)

    # Stage 5: battered garage corners, dentils, canales, balusters, vigas.
    for (u,v) in ((U0,V0+1),(U0+8,V0+1)):
        s.box(u-0.55,u+0.55,v-0.55,v+0.3,0,2.9,mat='wall')  # battered garage corner pier
        s.box(u-0.38,u+0.38,v-0.42,v+0.22,2.9,3.18,mat='accent')  # corner cap
    for i in range(14): s.box(U0+17.4+i*0.92,U0+17.75+i*0.92,V0-0.18,V0+0.02,3.28,3.56,mat='accent')  # dentil row, east block
    for u in (U0+10,U0+14,U0+19,U0+24,U0+28): s.box(u-0.14,u+0.14,V0-0.85,V0+0.15,3.3,3.58,mat='trim')  # canales through parapet
    s.rail(((U0+8.4,V0+0.85),(U0+16.6,V0+0.85)),0.14,0.95,n=17)  # carved baluster rail, portal edge
    for i in range(4): s.column(U0+8.6+i*2.6,V0+1.0,0,2.85,0.19,mat='trim')  # portal posts at scale
    s.box(U0+8,U0+17,V0+0.75,V0+1.25,2.8,3.08,mat='trim')  # portal beam with corbel line
    for seg,h,n in ((FE,3.9,9),(FP,3.3,7)):
        a,b=seg
        for i in range(n):
            t=(i+0.5)/n; u=a[0]+(b[0]-a[0])*t; v=a[1]+(b[1]-a[1])*t
            s.box(u-0.11,u+0.11,v-0.6,v+0.15,h-0.36,h-0.1,mat='trim')  # viga end at scale

    # Stage 6: 1957 addition demoted; Meem portal/garage identity at scale.
    s.box(U0+19.8,U0+20.25,V1-3.1,V1+0.1,0,3.45,mat='wall')  # addition junction pier
    for i in range(4): s.box(U0+8.35+i*2.6,U0+8.85+i*2.6,V0+0.72,V0+1.28,2.35,2.82,mat='trim')  # portal corbels, enlarged
    for t in (0.3,0.72):
        for i in range(3): s.box(U0+8-8*t-0.75+i*0.62,U0+8-8*t-0.55+i*0.62,V0+0.82,V0+1.02,0.25,2.15,mat='trim')  # garage door panel stiles
    s.box(U0+16.7,U0+17.15,V0-0.1,V1-2.9,0,4.0,mat='wall')  # living-block junction pier, height hierarchy
    for t in (0.18,0.38,0.58,0.82): s.win(FE,t,1.15,0.95,2.65)  # denser white double-hung rhythm
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One story with documented height hierarchy: east living block 3.9 m, bedrooms 3.4 m, portal/service 3.3 m, garage 2.9 m. No Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # stage 6: every material explicit baseColorFactor
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
