#!/usr/bin/env python3
"""Schmidt, Albert, House and Studio (03000691), 1505 A and B Bishop's Lodge Rd., Tesuque.
Evidence read/viewed: 1922 adobe main house, c.1928 adobe addition west, one-story Pueblo Revival U-plan on creek-stone foundation, long enclosed portal across south facade, rounded parapet, irregular multi-light wood casements with large wood lintels, warm brown stucco; two-story adobe studio behind main house, three-bay creek-stone garage SE (not modelled). Photos 1-3 viewed (exteriors, parapet, casements).
MATCH: REASSIGNED: top candidate fff857d5 (32m2, 7.5x4.2m fragment, 4.3m, score 35.7) rejected as too small for house+studio; chosen second candidate e6d2e9c6, 340m2, 14.7m, score 25.3, long main-house mass plus SE studio block in one trace, south of Bishop's Lodge Rd as documented. Assumptive nearest plausible; anchor unverified.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 32.5m at 162deg, v depth 12.6m, centre offset (-0.2,-1.5) from anchor; front/entry side per door spec.
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF='03000691'; NAME='Schmidt, Albert, House and Studio'; GERS='e6d2e9c6-30bf-40f5-a426-2601ff093eb0'
ANG=162; EAVE=3.6; TOTAL=4.1; W=32.5; D=12.6; CU=-0.2; CV=-1.5
WALL=[0.72, 0.58, 0.44, 1]; ROOF=[0.68, 0.6, 0.5, 1]; ACCENT=[0.3, 0.2, 0.13, 1]; TEXTURE='stucco'; TRIM=[0.42, 0.30, 0.19, 1]
ANCHOR=(-105.924651775,35.75594279375)
FOOTPRINTS=[
 {'gersId': 'e6d2e9c6-30bf-40f5-a426-2601ff093eb0', 'version': 4, 'outline': [[-105.9244445, 35.755916], [-105.9244821, 35.7559285], [-105.9244675, 35.7559574], [-105.9247451, 35.75605], [-105.9247659, 35.756009], [-105.9248233, 35.7560281], [-105.9248567, 35.755962], [-105.9247925, 35.7559406], [-105.9247779, 35.7559695], [-105.9247113, 35.7559473], [-105.9247283, 35.7559138], [-105.9246595, 35.7558908], [-105.9246297, 35.7559495], [-105.9245196, 35.7559127], [-105.9245437, 35.7558652], [-105.9244808, 35.7558443], [-105.9244445, 35.755916]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000011000000e59d43192a7b5ac0f64201dbc1e04140324ff8b62a7b5ac0a3cedc43c2e04140c1adbb792a7b5ac0a8154b36c3e04140b86812062f7b5ac00612143fc6e041402f3d505d2f7b5ac0a73d25e7c4e041400b05114e307b5ac0b32d5e87c5e0414023ff27da307b5ac06682e15cc3e0414082c5e1cc2f7b5ac0fc5b5da9c2e041401124a58f2f7b5ac001a3cb9bc3e0414077ef4d782e7b5ac0f07f91e1c2e04140e28b9bbf2e7b5ac02ccc8cc8c1e04140e31b0a9f2d7b5ac074ac9c07c1e04140429a0c222d7b5ac0baf605f4c2e04140b4a041542b7b5ac0c79052bfc1e0414043ce56b92b7b5ac09e17dd30c0e04140ea7184b12a7b5ac01baf8a81bfe04140e59d43192a7b5ac0f64201dbc1e04140',-105.924651775,35.75594279375)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2; OU,OV=CU,CV
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing - One-story main house plus two-story studio block
    s.walls(U0+W*0.0,U0+W*0.72,V0+D*0.05,V0+D*1.0,0,3.6); s.box(U0+W*0.0-0.12,U0+W*0.72+0.12,V0+D*0.05-0.12,V0+D*1.0+0.12,3.3200000000000003,3.8200000000000003,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.72,U0+W*1.0,V0+D*0.0,V0+D*0.55,0,6.2); s.box(U0+W*0.72-0.12,U0+W*1.0+0.12,V0+D*0.0-0.12,V0+D*0.55+0.12,5.92,6.42,mat='roof')  # flat roof/parapet cap
    # Stage 2: openings/features - Irregular casements, south portal door
    for t in (0.071, 0.214, 0.643): s.win(F,t,1.05,1.1,2.7,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Bk,t,1.05,1.1,2.7,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Lf,t,1.05,1.1,2.7,'rect')
    for t in (0.5, 0.833): s.win(Rt,t,1.05,1.1,2.7,'rect')
    s.win(F,0.42,1.2,0.15,3.0500000000000003,'door')  # principal entry
    # Stage 3: materials/refinement - Portal posts/roof, chimneys, lintel-scale openings
    s.box(U0+W*0.11,U0+W*0.73,V1,V1+1.8,2.8200000000000003,3.1,mat='roof')  # portal/portale roof
    for i in range(7): s.column(U0+W*0.11+i*W*0.1033,V1+1.55,0,2.8200000000000003,0.12)  # portal posts
    s.box(U0+W*0.11,U0+W*0.73,V1,V1+1.8,0,0.16,mat='accent')  # portal floor/banco slab
    s.chimney(U0+W*0.25,V0+D*0.55,3.4999999999999996,4.6,0.72,mat='wall')
    s.chimney(U0+W*0.55,V0+D*0.55,3.4999999999999996,4.6,0.72,mat='wall')
    for t in (0.18,0.82): s.win(F,t,1.3,1.0,2.8)  # large multi-light casements flanking portal

    # Stage 5: U-plan/enclosed south portal, stone foundation, rounded parapet.
    s.box(U0,U0+W*0.72,V1-0.05,V1+0.22,0,0.62,mat='accent')  # creek-stone foundation, south
    s.band(U0,U0+W*0.72,V0+D*0.05,V0+D*1.0,0,0.55,mat='accent',off=0.08)  # stone foundation all round house
    s.band(U0,U0+W*0.72,V0+D*0.05,V0+D*1.0,3.18,3.62,mat='wall',off=0.14)  # rounded parapet mass
    s.box(U0+W*0.08,U0+W*0.76,V1+1.72,V1+1.95,0,2.95,mat='wall')  # enclosed portal outer wall (U-plan south arm)
    for t in (0.2,0.36,0.52,0.68): s.win(((U0+W*0.08,V1+1.95),(U0+W*0.76,V1+1.95)),t,1.25,1.0,2.65,'rect',mat='trim')  # portal casements
    s.box(U0+W*0.06,U0+W*0.78,V1-0.1,V1+2.1,2.95,3.28,mat='roof')  # portal roof tying house to outer wall
    for t in (0.18,0.42,0.66,0.82): s.box(U0+W*t-0.85,U0+W*t+0.85,V1-0.04,V1+0.16,2.72,2.98,mat='accent')  # big wood lintels
    for t in (0.25,0.55,0.85): s.win(((U0+W*0.72,V0+D*0.55),(U0+W*1.0,V0+D*0.55)),t,1.1,3.9,5.6,'rect',mat='trim')  # studio upper casements
    s.band(U0+W*0.72,U0+W*1.0,V0+D*0.0,V0+D*0.55,5.8,6.2,mat='wall',off=0.12)  # studio rounded parapet

    # Stage 6: house/studio decomposition inside merged trace; U-court reads.
    s.box(U0+W*0.70,U0+W*0.74,V0,V1,0,3.9,mat='accent')  # junction pier house|studio
    s.band(U0+W*0.72,U1,V0,V0+D*0.55,0,0.62,mat='accent',off=0.1)  # studio creek-stone base
    for t in (0.2,0.5,0.8): s.win(((U0+W*0.72,V0+D*0.55),(U1,V0+D*0.55)),t,1.25,1.05,2.75,'rect',mat='trim')  # studio lower casements
    s.box(U0+W*0.08,U0+W*0.76,V1+1.95,V1+2.2,0,0.18,mat='trim')  # U-court floor edge, enclosed portal
    for t in (0.14,0.28,0.42,0.56,0.70,0.84): s.box(U0+W*(0.08+0.68*t)-0.07,U0+W*(0.08+0.68*t)+0.07,V1+1.9,V1+2.02,0.95,2.7,mat='accent')  # portal glazing mullions, regular
    s.band(U0,U0+W*0.24,V0+D*0.05,V1,3.05,3.42,mat='wall',off=0.16)  # c.1928 west addition, stepped parapet
    s.chimney(U0+W*0.86,V0+D*0.28,6.1,7.15,0.78,mat='wall')  # studio chimney distinguishes two-story block
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One-story main house / two-story studio from Section 7; no Overture height.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # stage 6: every material explicit baseColorFactor
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
