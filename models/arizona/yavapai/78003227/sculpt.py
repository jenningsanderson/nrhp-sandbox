#!/usr/bin/env python3
"""First Congregational Church and Parsonage (78003227), 216--220 E. Gurley, Prescott, Arizona.
Evidence read/viewed: NPS nomination inventory Text PDF (physical description) + Photos PDF viewed in cache-az5-1. Church 1904 Romanesque Revival, large masonry ~3 stories, asymmetrical massing around square tower, gabled roofs except polygonal east end, semicircular arches in tower corbel table/over windows/above main entry, rebuilt 1916. Parsonage 1899 west of church, wood frame asymmetrical, ~35x50ft, varied shingled roofs, massive jigsaw detailing. Photos PDF viewed.
MATCH: Chosen 6efefa53 (score 57.4, dist 2.4m, area 861.4m2, named First Congregational Church, north side E Gurley = even 216-220). Footprint is merged church (east/main block) + parsonage (west wing); both modelled within footprint, complex flagged. Day House 212 E Gurley candidate f96ecf8a west not used. Anchor = footprint ring vertex-mean (-112.46634725,34.54212061), never NRHP point [-112.46626411499994, 34.54201047500004].
Frame: u along front facade (W=40.09m), v depth (D=25.71m), front facade at +v, ANG=180deg. Openings placed on modelled walls (porch/main-block walls inset from footprint bbox where noted), porches attached to those walls.
No procedural generator; explicit dimensions/features from evidence above. Unseen elevations follow documented rhythm; inference flagged in README."""
import math, sys
from pathlib import Path
REF="78003227"; NAME="First Congregational Church and Parsonage"; GERS="6efefa53-2b01-45c8-b5e2-50d801626593"
ANG=180; EAVE=8.0; TOTAL=18.7; W=40.089; D=25.712
U0=-24.322; U1=15.767; V0=-15.507; V1=10.204
WALL=[0.62, 0.55, 0.47, 1]; ROOF=[0.34, 0.32, 0.31, 1]; ACCENT=[0.3, 0.28, 0.25, 1]; TEXTURE="stone"
ANCHOR=(-112.46634725,34.54212061)
FOOTPRINTS=[
 {'gersId': '6efefa53-2b01-45c8-b5e2-50d801626593', 'version': 3, 'outline': [[-112.4663959, 34.5420298], [-112.4663957, 34.5420359], [-112.4660903, 34.5420283], [-112.466082, 34.5422533], [-112.4663884, 34.5422609], [-112.4663921, 34.5421604], [-112.4665144, 34.5421634], [-112.4665192, 34.5420329], [-112.4663959, 34.5420298]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000435f306ed91d5cc08d3a843b61454140af9f596dd91d5cc004e1af6e61454140e7de686cd41d5cc0d400ef2e6145414046d09849d41d5cc0f4d25e8e68454140f64ebb4ed91d5cc024b31fce684541403727405ed91d5cc0d8971183654541403cc7365fdb1d5cc0490b3c9c6545414030bd5873db1d5cc0936d855561454140435f306ed91d5cc08d3a843b61454140",-112.46634725,34.54212061)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: dominant ~3-storey square tower; parsonage legible as separate wood-frame house
    # church nave u-low/east, parsonage u-high/west (u increases westward, front south=+v)
    s.walls(U0+3.0,U0+28.0,V0,V1-1.2,0,EAVE)
    s.cyl(U0+3.2,(V0+V1-1.2)/2,4.8,0,EAVE,mat='wall',seg=8)  # polygonal east end
    s.roof_gable(U0+3.0,U0+28.0,V0,V1-1.2,EAVE,12.6,axis='u',over=0.5)
    # parsonage: pale wood-frame (trim mat) vs stone church, own gabled roof + porch
    s.walls(U0+29.5,U1,V1-11.0,V1,0,5.7,mat='trim')
    s.roof_gable(U0+29.5,U1,V1-11.0,V1,5.7,8.8,axis='v',over=0.45,gable='trim')
    # dominant square tower, projecting at front, taller than nave ridge base
    s.walls(U0+19.2,U0+25.8,V1-7.2,V1-0.6,0,16.6)
    s.pyramid(U0+22.5,V1-3.9,3.55,3.55,16.6,18.7,mat='roof')
    for u in (U0+19.45,U0+25.55):
        s.box(u-0.4,u+0.4,V1-1.0,V1-0.35,0,16.6,mat='accent')  # corner buttress piers
    Fch=((U0+3.0,V1-1.2),(U0+19.2,V1-1.2))
    for t in (0.18,0.5,0.82):
        s.win(Fch,t,1.6,2.1,6.6,'arch')
    Bch=((U0+28.0,V0),(U0+3.0,V0))
    for t in (0.2,0.45,0.7,0.9):
        s.win(Bch,t,1.5,2.2,6.4,'arch')
    # tower: arched entry + two arched levels front and both sides, on tower walls
    Tf=((U0+19.2,V1-0.6),(U0+25.8,V1-0.6))
    s.win(Tf,0.5,2.0,0.3,4.0,'arch'); s.win(Tf,0.5,1.6,5.2,8.8,'arch'); s.win(Tf,0.5,1.7,11.2,15.4,'arch')
    for seg in (((U0+19.2,V1-0.6),(U0+19.2,V1-7.2)),((U0+25.8,V1-7.2),(U0+25.8,V1-0.6))):
        s.win(seg,0.5,1.5,5.2,8.8,'arch'); s.win(seg,0.5,1.6,11.2,15.4,'arch')
    Fp=((U0+29.5,V1),(U1,V1))
    s.win(Fp,0.3,1.2,0.35,2.65,'door')
    for t in (0.62,0.86):
        s.win(Fp,t,1.05,1.0,2.75); s.win(Fp,t,1.0,3.8,5.35)
    s.win(Fp,0.3,1.0,3.8,5.35)
    for seg in (((U1,V1),(U1,V1-11.0)),((U0+29.5,V1-11.0),(U0+29.5,V1))):
        for t in (0.3,0.65):
            s.win(seg,t,0.95,1.0,2.7); s.win(seg,t,0.9,3.8,5.3)
    s.band(U0+19.2,U0+25.8,V1-7.2,V1-0.6,15.75,16.6,mat='trim',off=0.2)  # corbel table
    s.band(U0+19.2,U0+25.8,V1-7.2,V1-0.6,9.55,9.95,mat='trim',off=0.14)
    s.band(U0+3.0,U0+28.0,V0,V1-1.2,7.5,8.0,mat='trim',off=0.12)
    s.box(U0+29.9,U1-0.4,V1-1.9,V1+0.05,0,0.32,mat='trim')
    for u in (U0+30.4,U0+33.4,U1-1.0):
        s.column(u,V1-0.3,0.32,3.0,0.14)
    s.roof_shed_v(U0+29.7,U1-0.2,V1-2.0,V1+0.18,3.45,3.05,over=0.12)
    s.steps(Tf,0.5,w=2.8,top=0.45,n=3)
    s.steps(Fp,0.3,w=1.9,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 18.7m from nomination stories/form + photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
