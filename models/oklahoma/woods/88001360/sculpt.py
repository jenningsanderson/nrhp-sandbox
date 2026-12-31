#!/usr/bin/env python3
"""Alva Armory (88001360), Choctaw and Third Sts., Alva.
Evidence: Section 7 read; Photos PDF viewed (front N and side NE). 1936 WPA Alva Armory, rectangular 133x121ft coursed red brick, drill-floor unit high ceiling with arched roof and gable parapets plus two-storey garage/office unit flat parapet elsewhere, crenelated concrete parapet caps, main entry south recessed in segmental arch with sequential brick insets, metal-encased windows, four garage doors south over segmental archways plus three garage entries elsewhere, stepped pilasters with molded concrete caps, patterned brickwork above second-storey windows, masonry insets.
MATCH: score 47.2 dist 10.6m area 1607m2 name Alva Armory (historic) margin 47.2; bbox 39x44m vs documented 40.5x36.9m, identity confident, footprint oversize flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, u -19.0..19.0m, v -10.0..30.0m (F=+v face, Bk=-v, Lf=-u, Rt=+u).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88001360"; NAME='Alva Armory'; GERS="94e05329-8bef-424f-9d39-e6b46ed55a4a"
ANG=0; EAVE=7.2; TOTAL=9.6
U0=-19.0; U1=19.0; V0=-10.0; V1=30.0
WALL=[0.46, 0.24, 0.17, 1]; ROOF=[0.36, 0.34, 0.33, 1]; ACCENT=[0.15, 0.19, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-98.66151873,36.80626976)
FOOTPRINTS=[{'gersId': '94e05329-8bef-424f-9d39-e6b46ed55a4a', 'version': 2, 'outline': [[-98.6613008, 36.8065424], [-98.6617353, 36.8065445], [-98.6617349, 36.8063065], [-98.6617221, 36.8063065], [-98.6617259, 36.8061784], [-98.6616233, 36.8061787], [-98.6616245, 36.8061476], [-98.6614153, 36.8061487], [-98.6614141, 36.8061763], [-98.6613169, 36.8061751], [-98.6613163, 36.8062646], [-98.6612953, 36.8062678], [-98.6613008, 36.8065424]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000653497c052aa58c02e6b07c83c674240f60604df59aa58c06422a5d93c674240cc8756dd59aa58c0af06280d3567424097a2a6a759aa58c0af06280d35674240a2da96b759aa58c0ed5e93da3067424062f1400958aa58c0ab9d17dd30674240df6e490e58aa58c0dcdf34d82f674240bda4d6a054aa58c0411b6fe12f6742404027ce9b54aa58c0b7a7f5c830674240b2721e0453aa58c0bdace4be30674240f3339a0153aa58c01576acad33674240e89f85a952aa58c0b06884c833674240653497c052aa58c02e6b07c83c674240",-98.66151873,36.80626976)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,EAVE+0.25,mat='roof')  # flat roof
    s.roof_gable(-19.0,2.0,-10.0,30.0,7.2,9.6,axis='v',over=0.2)  # arched drill roof (gable approx) west/centre
    s.walls(2.0,19.0,-10.0,30.0,0,7.8)  # two-storey garage/office east
    # Stage 2: openings/features
    # Stage 5 fix: segmental-arch entry, metal windows all faces, pilasters, patterned band, gable parapets
    s.win(Bk,0.5,2.5,0.15,4.7,'arch')  # recessed main entry S
    for k in range(3): s.win(Bk,0.5,3.1-k*0.45,4.75+k*0.32,5.05+k*0.32,mat='trim')  # sequential insets
    for seg in (F,Bk):
        for t in (0.18,0.36,0.64,0.82):
            s.win(seg,t,1.25,4.6,6.7); s.win(seg,t,1.25,1.1,3.3)
    for seg in (Lf,Rt):
        for i in range(7):
            t=(i+0.5)/7; s.win(seg,t,1.25,4.6,6.7); s.win(seg,t,1.25,1.1,3.3)
    for t in (0.3,0.7): s.win(F,t,3.2,0.2,3.6,'arch')  # garage entries N
    for v in range(-8,30,6):
        s.box(U0-0.25,U0,v-0.35,v+0.35,0,7.6,mat='wall')
        s.box(U1,U1+0.25,v-0.35,v+0.35,0,7.6,mat='wall')
    s.band(U0,U1,V0,V1,6.75,7.15,mat='trim',off=0.09)  # patterned brickwork band
    for v in (V0,V1): s.box(-11.5,-9.5,v-0.3,v+0.3,7.2,10.1,mat='wall')  # drill gable parapets
    for u in range(-18,19,3): s.box(u-0.5,u+0.5,V1,V1+0.22,7.75,8.25,mat='trim')  # crenel caps
    # Stage 3: materials/refinement
    for t in (0.10,0.28,0.80,0.93): s.win(Bk,t,3.2,0.2,3.6,'arch')  # garage archways S
    for u in range(-18,20,6): s.box(u-0.35,u+0.35,V0-0.25,V0,0,7.6,mat='wall')  # stepped pilasters
    s.band(U0,U1,V0,V1,7.2,7.75,mat='trim',off=0.10)  # crenelated concrete caps (band approx)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 9.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-3)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
