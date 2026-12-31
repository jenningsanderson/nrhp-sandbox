#!/usr/bin/env python3
"""Tumacacori Museum (87001437), Tumacacori National Monument, Tumacacori.
Evidence: NPS nomination Text (Section 7/form) read + Photos PDF viewed, cache-az2-1. Tumacacori Museum 1937 Mission Revival adobe on concrete, ~5500sqft, flat parapet built-up roof stepped coping, western corner finials, west main entrance carved wood doors under enormous shell motif, portals with adobe piers, view room; photo1 adobe walls/garden only, text primary. Modelled main block + portal wings; stage-5 shell fan sculpted as layered arches/radial ribs/scalloped rim over entry.
MATCH: GERS 6105dde5-404c-416b-930e-dd553c7e0bfe v3 score 113.5 dist 0.0m area 531.9m2 margin 93.3; ['point-in-footprint', 'dist 0.0m', "name-sim 0.94 'Tumacácori Museum'"]. Anchor=footprint ring vertex-mean, never NRHP point [-111.05104744499994, 31.567834402000074].
Frame: u front width 30m at -0.8deg, v depth 17m, front +v, centre offset (0,0). No generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="87001437"; NAME='Tumacacori Museum'; GERS="6105dde5-404c-416b-930e-dd553c7e0bfe"
ANG=-0.8; EAVE=4.6; TOTAL=5.4; W=30; D=17; CU=0; CV=0
WALL=[0.86, 0.76, 0.62, 1]; ROOF=[0.55, 0.5, 0.44, 1]; ACCENT=[0.34, 0.28, 0.22, 1]; TEXTURE="adobe"
ANCHOR=(-111.05100846,31.56783374)
FOOTPRINTS=[{'gersId': '6105dde5-404c-416b-930e-dd553c7e0bfe', 'version': 3, 'outline': [[-111.0509554, 31.5678922], [-111.0510588, 31.5678934], [-111.0510627, 31.567919], [-111.0510692, 31.5679614], [-111.0511673, 31.5679505], [-111.0511368, 31.5677557], [-111.0511283, 31.567696], [-111.0510728, 31.5677021], [-111.0510796, 31.5677465], [-111.051037, 31.5677512], [-111.0510409, 31.5677763], [-111.0507958, 31.5677734], [-111.0507944, 31.5678568], [-111.050891, 31.567858], [-111.0508902, 31.5679033], [-111.0509552, 31.567904], [-111.0509554, 31.5678922]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000110000007f2370da42c35bc04ba71a6261913f40130b218c44c35bc03f9d3c7661913f40e9a27c9c44c35bc0ebc6bb2363913f404ef5bfb744c35bc0f06316eb65913f40fa07365346c35bc0313f373465913f40d0e748d345c35bc01a9e037058913f409b19a2af45c35bc0ed116a8654913f40c56dd9c644c35bc0db5ec1ec54913f4089df5ee344c35bc020eba9d557913f40b378b13044c35bc0c743842458913f408a100d4144c35bc0a2f19fc959913f408cf1063d40c35bc0ea89f89859913f407ab4273740c35bc0accf30105f913f40492a53cc41c35bc0a0c552245f913f40f62bf8c841c35bc05dca541c62913f40ea6399d942c35bc08044132862913f407f2370da42c35bc04ba71a6261913f40",-111.05100846,31.56783374)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE-0.18,EAVE,mat='roof'); s.band(U0,U1,V0,V1,EAVE-0.55,EAVE+0.25,mat='wall',off=0.08)
    # openings on modelled walls (segments F/Bk/Lf/Rt are modelled rect, not footprint bbox)
    s.win(F,.5,2.2,0.2,3.4,'arch')
    for t in (.16,.3,.7,.84): s.win(F,t,1.1,1.1,3.2)
    for t in (.25,.5,.75): s.win(Rt,t,1.1,1.1,3.2); s.win(Lf,t,1.1,1.1,3.2); s.win(Bk,t,1.1,1.1,3.2)
    # features/materials refinement
    for u in (U0+0.4,U1-0.4): s.box(u-0.35,u+0.35,V1-0.35,V1+0.35,EAVE,EAVE+0.9,mat='wall')
    # stage-5: enormous scallop-shell motif over west entrance: layered fan arches,
    # radial ribs and scalloped rim spanning most of the entry bay
    for wid,hh,mat in [(6.4,4.72,'trim'),(5.5,4.55,'wall'),(4.6,4.38,'trim'),(3.7,4.2,'accent')]:
        s.win(F,.5,wid,3.3,hh,'arch',mat=mat)
    for k in range(9):
        a=math.radians(12+19.5*k)
        for r in (0.7,1.35,2.0,2.65):
            px,pz=r*math.cos(a)*1.18,3.32+r*math.sin(a)*0.52
            s.box(px-0.09,px+0.09,V1+0.1,V1+0.3,pz-0.09,pz+0.09,mat='trim')
    for k in range(13):
        a=math.radians(6+14*k); px,pz=3.15*math.cos(a),3.32+1.42*math.sin(a)
        s.box(px-0.17,px+0.17,V1+0.08,V1+0.3,pz-0.17,pz+0.17,mat='trim')
    for u in (-0.55,0,0.55): s.box(u-0.06,u+0.06,V1+0.05,V1+0.2,0.3,3.25,mat='trim')
    # portal wings pulled back toward footprint (was extending 5m beyond front)
    s.box(U0,U0+6.5,V1,V1+3.2,0,4.0,mat='wall'); s.box(U1-6.5,U1,V1,V1+3.2,0,4.0,mat='wall')
    for t in (.3,.7):
     s.win(((U0,V1+3.2),(U0+6.5,V1+3.2)),t,1.6,0.3,3.2,'arch'); s.win(((U1-6.5,V1+3.2),(U1,V1+3.2)),t,1.6,0.3,3.2,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 5.4m from nomination form/photo proportion"+(" and Overture height" if False else "")+"; inference flagged in README.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
