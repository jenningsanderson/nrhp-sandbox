#!/usr/bin/env python3
"""Elks Building and Theater (78003226), 117 E. Gurley, Prescott, Arizona.
Evidence read/viewed: NPS nomination inventory Text PDF (physical description) + Photos PDF viewed in cache-az5-1. 1904 Elks Building and Theater: three-story masonry, symmetrical massing, about 95ft wide x 125ft deep, front rental spaces / rear theater, paired windows and colossal-order pilasters, contrasting masonry bands above/below windows. Photos PDF viewed (front/side).
MATCH: Chosen 30215b7f (score 30.5, dist 9.5m, area 1104.9m2, bbox 30.9x37.9m = 101x124ft vs nomination 95x125ft, south side of E Gurley = odd 117). Higher-scored cbeda194 rejected: named 'Bank Building', 582m2, west across Marina. Dimension convergence strong; identity_held only for sub-34 score. Anchor = footprint ring vertex-mean (-112.46777893,34.54155555), never NRHP point [-112.46793547099998, 34.541814714000054].
Frame: u along front facade (W=30.89m), v depth (D=37.88m), front facade at +v, ANG=0deg. Openings placed on modelled walls (porch/main-block walls inset from footprint bbox where noted), porches attached to those walls.
No procedural generator; explicit dimensions/features from evidence above. Unseen elevations follow documented rhythm; inference flagged in README."""
import math, sys
from pathlib import Path
REF="78003226"; NAME="Elks Building and Theater"; GERS="30215b7f-b240-47aa-9569-e560129a0f92"
ANG=0; EAVE=11.0; TOTAL=11.6; W=30.892; D=37.882
U0=-19.693; U1=11.199; V0=-18.720; V1=19.162
WALL=[0.58, 0.36, 0.28, 1]; ROOF=[0.35, 0.34, 0.33, 1]; ACCENT=[0.25, 0.22, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-112.46777893,34.54155555)
FOOTPRINTS=[
 {'gersId': '30215b7f-b240-47aa-9569-e560129a0f92', 'version': 2, 'outline': [[-112.4676863, 34.5417273], [-112.467991, 34.5417289], [-112.4679937, 34.5413879], [-112.4676581, 34.5413862], [-112.4676568, 34.5415514], [-112.4676877, 34.5415516], [-112.4676863, 34.5417273]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000062d28492ee1d5cc0d96cf65157454140a1f48590f31d5cc02766625f57454140fa0ed99bf31d5cc09d79de324c454140684d3d1cee1d5cc0bbc09b244c4541402170c916ee1d5cc0300d688e51454140740f6498ee1d5cc0598c15905145414062d28492ee1d5cc0d96cf65157454140",-112.46777893,34.54155555)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: colossal pilasters + contrasting bands legible on front AND sides; no blank walls
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.3,U1+0.3,V0-0.3,V1+0.3,EAVE,EAVE+0.4,mat='roof')
    s.band(U0,U1,V0,V1,10.45,11.0,mat='trim',off=0.22)  # deep parapet cornice
    for i in range(6):
        t=0.09+i*0.164
        for dt in (-0.023,0.023):
            s.win(F,t+dt,1.05,4.65,7.05); s.win(F,t+dt,1.05,7.95,10.25)
        if i!=2: s.win(F,t,2.9,0.35,3.65)  # centre bay = entry door below
    s.win(F,0.418,1.7,0.3,3.4,'door')  # centre entry
    # long sides: paired windows in six bays, ground openings, on modelled side walls
    for seg in (((U0,V1),(U0,V0)),((U1,V0),(U1,V1))):
        for i in range(6):
            t=0.09+i*0.164
            for dt in (-0.02,0.02):
                s.win(seg,t+dt,1.0,4.65,7.05); s.win(seg,t+dt,1.0,7.95,10.25)
            s.win(seg,t,2.2,0.4,3.5)
    BkM=((U1,V0),(U0,V0))
    s.win(BkM,0.5,1.5,0.3,2.9,'door')
    for t in (0.15,0.32,0.68,0.85):
        s.win(BkM,t,1.05,4.65,7.05); s.win(BkM,t,1.05,7.95,10.25)
    # colossal-order pilasters: wide, deep, dark accent against brick, front + both sides
    for i in range(7):
        u=U0+0.45+i*(W-0.9)/6
        s.box(u-0.42,u+0.42,V1-0.05,V1+0.5,0.3,10.5,mat='accent')
        s.box(u-0.55,u+0.55,V1-0.05,V1+0.55,10.5,10.85,mat='trim')
        s.box(u-0.55,u+0.55,V1-0.05,V1+0.55,0.3,0.85,mat='trim')
    for i in range(7):
        v=V0+0.45+i*(D-0.9)/6
        s.box(U0-0.5,U0+0.05,v-0.42,v+0.42,0.3,10.5,mat='accent')
        s.box(U1-0.05,U1+0.5,v-0.42,v+0.42,0.3,10.5,mat='accent')
    for h0,h1 in ((3.8,4.35),(7.2,7.75)):
        s.band(U0,U1,V0,V1,h0,h1,mat='trim',off=0.2)
    s.box(U0+W*0.36,U0+W*0.64,V1,V1+0.22,9.95,10.5,mat='accent')
    s.steps(F,0.5,w=3.2,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 11.6m from nomination stories/form + photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
