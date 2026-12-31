#!/usr/bin/env python3
"""Mediterranean Style House (85001863), 116 Walnut, Nogales.
Evidence: NPS nomination Text (Section 7/form) read + Photos PDF viewed, cache-az2-1. 1917-30 1-story Mediterranean brick house 40x30ft, stucco, flat/shed Spanish clay tile roof, round-arched single/grouped French windows, corner recessed entry, crenelated circular entrance portico, wrought-iron grilles; photo: round portico left, 4 tall arched windows.
MATCH: GERS 827b0616-5425-45f8-b2e9-163ce2a52c5c v1 score 37.3 dist 2.7m area 127.2m2 margin 7.6; ['dist 2.7m']. Anchor=footprint ring vertex-mean, never NRHP point [-110.94077626499995, 31.33847729300004].
Frame: u front width 12.5m at 160.2deg, v depth 10.0m, front +v, centre offset (0,0). No generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="85001863"; NAME='Mediterranean Style House'; GERS="827b0616-5425-45f8-b2e9-163ce2a52c5c"
ANG=160.2; EAVE=3.7; TOTAL=4.6; W=12.5; D=10.0; CU=0; CV=0
WALL=[0.9, 0.85, 0.76, 1]; ROOF=[0.6, 0.3, 0.2, 1]; ACCENT=[0.28, 0.24, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-110.94079480,31.33838026)
FOOTPRINTS=[{'gersId': '827b0616-5425-45f8-b2e9-163ce2a52c5c', 'version': 1, 'outline': [[-110.9407267, 31.338436], [-110.9408343, 31.3384693], [-110.9408723, 31.3383795], [-110.9408466, 31.3383716], [-110.9408481, 31.3383533], [-110.9408265, 31.3383521], [-110.9408216, 31.3383644], [-110.9407836, 31.3383533], [-110.9407823, 31.3383647], [-110.940733, 31.3383471], [-110.9407192, 31.338375], [-110.9407434, 31.3383968], [-110.9407267, 31.338436]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000056bec2dd34bc5bc000cadfbda3563f40205d11a136bc5bc034338eeca5563f40968d734037bc5bc00723f609a0563f406163a8d436bc5bc02be56b859f563f403d00f3da36bc5bc062fe65529e563f40732d5a8036bc5bc06e08443e9e563f40b5d7cc6b36bc5bc07321a00c9f563f403ea76acc35bc5bc062fe65529e563f40f6c9f6c635bc5bc0f09ea8119f563f4026512ff834bc5bc04a3261ea9d563f4009ae4dbe34bc5bc0b4c876be9f563f40623bce2335bc5bc03112352ca1563f4056bec2dd34bc5bc000cadfbda3563f40",-110.94079480,31.33838026)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    # stage-5: tile shed inset behind parapet, not a dominant full-width roof
    s.roof_shed_v(U0+0.9,U1-0.9,V0+0.9,V1-0.9,EAVE-0.2,EAVE+0.08,over=0.02)
    s.band(U0,U1,V0,V1,EAVE-0.1,EAVE+0.5,mat='wall',off=0.09)
    # openings on modelled walls (segments F/Bk/Lf/Rt are modelled rect, not footprint bbox)
    for t in (.45,.58,.71,.84): s.win(F,t,1.0,0.6,3.0,'arch')
    s.win(F,.17,1.1,0.15,2.8,'door')
    for t in (.35,.65): s.win(Rt,t,0.9,1.0,2.7,'arch'); s.win(Bk,t,0.9,1.0,2.7)
    s.win(Lf,.5,0.9,1.0,2.7,'arch')
    # features/materials refinement
    # stage-5: open circular portico - ring of piers with tall arched openings framing entry
    pcx,pcv,pr=U0+1.9,V1+0.15,1.55
    for k in range(10):
        a=math.radians(18+36*k); px,pv=pcx+pr*math.cos(a),pcv+pr*math.sin(a)
        if pv<V1-0.55: continue
        s.box(px-0.21,px+0.21,pv-0.21,pv+0.21,0,3.55,mat='wall')
    for a0,a1 in [(54,90),(90,126),(18,54),(126,162)]:
        p=(pcx+pr*math.cos(math.radians(a0)),pcv+pr*math.sin(math.radians(a0)))
        q=(pcx+pr*math.cos(math.radians(a1)),pcv+pr*math.sin(math.radians(a1)))
        s.win((p,q),.5,0.78,0.15,3.35,'arch')
        s.rail((p,q),0.15,1.0,n=5)
    s.cyl(pcx,pcv,1.72,3.55,3.82,mat='trim',seg=18)
    s.cyl(pcx,pcv,1.58,3.82,3.95,mat='wall',seg=18)
    for k in range(12):
        a=math.radians(15+30*k); px,pv=pcx+1.55*math.cos(a),pcv+1.55*math.sin(a)
        s.box(px-0.16,px+0.16,pv-0.16,pv+0.16,3.95,4.28,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 4.6m from nomination form/photo proportion"+(" and Overture height" if False else "")+"; inference flagged in README.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
