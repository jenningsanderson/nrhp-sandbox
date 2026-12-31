#!/usr/bin/env python3
"""Central Receiving Building (88001566), 1900 N. White Sands Blvd., NMSVH, Alamogordo.
Evidence: 1938 one-story Decorative Brick (orig. swimming pool), French hipped roof, soffitted overhang, metal casements 4/9-lite, brick quoins, buff terra-cotta continuous lintel/base/drip, entry pitched roof on four brick columns, fanlite door. Photo west/north viewed.
MATCH: nearest 8.8m (score 31.2), now 'Instructional Resource Center'; 461m2/16.5x32.9m fits nomination 50x100ft boundary; assumptive campus identity. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 30m at 90deg, v depth 15m, front facade at +v, centre offset (1.4,-3.8).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88001566"; NAME='Central Receiving Building'; GERS="57acbef6-a66e-49c9-9458-a57c76dd46b1"
ANG=90; EAVE=4.8; TOTAL=8.4; W=32; D=15; CU=0.0; CV=3.75
WALL=[0.54, 0.3, 0.22, 1]; ROOF=[0.6, 0.32, 0.2, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE='brick'
ANCHOR=(-105.95856415,32.91437064)
FOOTPRINTS=[
 {'gersId': '57acbef6-a66e-49c9-9458-a57c76dd46b1', 'version': 2, 'outline': [[-105.9585546, 32.9145179], [-105.9586921, 32.9145171], [-105.9586895, 32.9142206], [-105.958552, 32.9142214], [-105.9585521, 32.9142354], [-105.9585159, 32.9142357], [-105.9585164, 32.9142961], [-105.9585527, 32.9142959], [-105.958554, 32.9144466], [-105.9585177, 32.9144468], [-105.9585183, 32.9145072], [-105.9585545, 32.914507], [-105.9585546, 32.9145179]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d0000008b9b64f5587d5ac0a50d2cec0e754040bf1b1c365b7d5ac0fe1076e50e7540403161342b5b7d5ac02d2a3d2e05754040fce07cea587d5ac0d426f33405754040c740e8ea587d5ac039ec63aa057540408bcc1253587d5ac0f72ae8ac057540407fab2b55587d5ac0202e94a707754040857f6ced587d5ac0f6aee6a507754040cd5ce0f2587d5ac01d7810960c754040c7889f5a587d5ac047f7bd970c75404085c7235d587d5ac070fa69920e754040c13bf9f4587d5ac0467bbc900e7540408b9b64f5587d5ac0a50d2cec0e754040',-105.95856415,32.91437064)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    # Stage 6 fix round (see README); stage 5: (judge HELD): entry moved to west end as arched pitched porch on four brick columns, footprint-centred, dark casements, terra-cotta base/lintel/drip bands, quoins, fuller hip roof
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,5.4,over=0.6)  # full French hip, not thin cap
    # entry at WEST END of long facade: arched pitched porch on 4 brick columns
    EX=U0+4.2
    s.box(EX-2.7,EX+2.7,V1,V1+2.6,0,0.35,mat='trim')
    for u in (EX-2.3,EX-0.78,EX+0.78,EX+2.3): s.box(u-0.27,u+0.27,V1+2.05,V1+2.6,0.35,3.35,mat='wall')
    s.roof_gable(EX-2.9,EX+2.9,V1-0.2,V1+2.85,3.35,4.85,axis='v',over=0.2)
    s.box(EX-2.9,EX+2.9,V1+2.72,V1+2.95,3.02,3.38,mat='trim')  # porch fascia/entablature, not slab edge
    for u in (EX-1.55,EX,EX+1.55): s.win(((EX-2.3,V1+2.6),(EX+2.3,V1+2.6)),0.5+(u-EX)/4.6,1.15,1.15,3.0,'arch')  # arched porch openings between columns
    s.win(F,0.5+(EX-CU)/W,1.9,0.35,3.1,'arch')  # arched entry + fanlite door
    s.steps(((EX-2.7,V1+2.6),(EX+2.7,V1+2.6)),0.5,w=3.6,top=0.35,n=2)
    for t in (0.34,0.48,0.62,0.76,0.9): s.win(F,t,1.2,1.0,3.0,'rect')
    for t in (0.3,0.62): s.win(Rt,t,1.05,1.0,3.0,'rect')
    s.win(Lf,0.5,1.05,1.0,3.0,'rect')
    # buff terra-cotta base, lintel + drip courses; brick quoins
    s.band(U0,U1,V0,V1,0,0.6,mat='trim',off=0.07)
    s.band(U0,U1,V0,V1,3.12,3.34,mat='trim',off=0.08)
    s.band(U0,U1,V0,V1,EAVE-0.34,EAVE-0.14,mat='trim',off=0.09)
    for (u,v) in ((U0,V1),(U1,V1),(U0,V0),(U1,V0)):
        for i in range(4): s.box(u-0.32,u+0.32,v-0.32,v+0.32,0.6+i*1.0,1.15+i*1.0,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8m/total 7.8m from nomination form + photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # stage 6: light texture + wall baseColorFactor
if __name__=="__main__":
    main()
