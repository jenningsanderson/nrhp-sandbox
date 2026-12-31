#!/usr/bin/env python3
"""Gage/Murphy House (78003230), 105 S. Alarcon, Prescott, Arizona.
Evidence read/viewed: NPS nomination inventory Text PDF (physical description) + Photos PDF viewed in cache-az5-1. 1895 Classical Revival influence, 2.5-story wood frame asymmetrical, original plan about 60x40ft, hipped roof with many dormers (later except convex dormer over old main entry), second-story porch deck enclosed, classical detailing, semicircular solarium on east side. Photos PDF viewed.
MATCH: Chosen 566cc23a (score 18.8, dist 21.2m, area 304.9m2, 22.2m street frontage x 14.5m deep vs 60x40ft plus porch/solarium, east side S Alarcon = odd 105, south of corner). Nearest 09130667 assigned to Head House 309 E Gurley (corner, north frontage); duplicate GERS resolved by corner/address order, identity_held both. Anchor = footprint ring vertex-mean (-112.46560155,34.54148015), never NRHP point [-112.46578285799995, 34.54175034300005].
Frame: u along front facade (W=22.16m), v depth (D=14.52m), front facade at +v, ANG=90deg. Openings placed on modelled walls (porch/main-block walls inset from footprint bbox where noted), porches attached to those walls.
No procedural generator; explicit dimensions/features from evidence above. Unseen elevations follow documented rhythm; inference flagged in README."""
import math, sys
from pathlib import Path
REF="78003230"; NAME="Gage/Murphy House"; GERS="566cc23a-e110-4abe-be87-dc5cc22b69fc"
ANG=90; EAVE=6.8; TOTAL=9.8; W=22.163; D=14.515
U0=-11.082; U1=11.082; V0=-7.258; V1=7.258
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-112.46560155,34.54148015)
FOOTPRINTS=[
 {'gersId': '566cc23a-e110-4abe-be87-dc5cc22b69fc', 'version': 3, 'outline': [[-112.4655284, 34.5413799], [-112.4655224, 34.5415773], [-112.4656747, 34.5415804], [-112.4656807, 34.541383], [-112.4655284, 34.5413799]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fd56a137cb1d5cc01b9bc2ef4b4541408ce3761ecb1d5cc0c4e0ab6752454140c6c4419dcd1d5cc0ca13ad815245414037386cb6cd1d5cc021cec3094c454140fd56a137cb1d5cc01b9bc2ef4b454140",-112.46560155,34.54148015)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: shrink to documented ~60ft frontage (18.3m) x ~40ft plan + porch/solarium;
    # enclosed porch deck + classical bands legible. Front west=+v.
    A0=-9.15; A1=9.15; B1=6.6; B0=-6.6
    s.walls(A0,A1,B0+2.4,B1-2.1,0,EAVE)
    s.roof_hip(A0,A1,B0+2.4,B1-2.1,EAVE,TOTAL,3.2,over=0.5)
    s.walls(A0+2.6,A1-2.6,B1-2.1,B1,0,6.45)  # enclosed two-storey porch block
    s.box(A0+2.4,A1-2.4,B1-2.25,B1+0.18,6.45,6.78,mat='roof')
    s.rail(((A0+2.8,B1-0.15),(A1-2.8,B1-0.15)),6.78,7.55,n=13)  # porch deck rail above enclosure
    s.cyl(0,B0+2.4,2.55,0,5.9,mat='wall',seg=12)  # semicircular east solarium
    s.cone(0,B0+2.4,2.9,5.9,7.25,mat='roof',seg=12)
    for ang_u,ang_v in ((-2.2,B0+1.15),(0,B0-0.05),(2.2,B0+1.15)):
        s.win(((ang_u-0.55,ang_v),(ang_u+0.55,ang_v)),0.5,0.95,1.0,3.4)
        s.win(((ang_u-0.55,ang_v),(ang_u+0.55,ang_v)),0.5,0.95,3.9,5.55)
    Fp=((A0+2.6,B1),(A1-2.6,B1))
    s.win(Fp,0.5,1.35,0.35,2.75,'door')
    for t in (0.14,0.32,0.68,0.86):
        s.win(Fp,t,1.35,0.95,2.85); s.win(Fp,t,1.35,3.95,6.05)
    s.win(Fp,0.5,1.4,3.95,6.05)
    Fm=((A0,B1-2.1),(A1,B1-2.1))
    for t in (0.07,0.93):
        s.win(Fm,t,1.05,1.0,2.85); s.win(Fm,t,1.05,4.0,6.15)
    for seg in (((A0,B0+2.4),(A0,B1-2.1)),((A1,B1-2.1),(A1,B0+2.4))):
        for t in (0.22,0.5,0.78):
            s.win(seg,t,1.0,1.0,2.85); s.win(seg,t,1.0,4.0,6.15)
    # dormers as before (3, evidenced; none added), repositioned on shrunk hip
    s.dormer(0,B1-3.7,'N',7.25,w=1.65,h=1.5,depth=1.6)
    s.dormer(-4.4,B1-3.7,'N',7.25,w=1.25,h=1.35,depth=1.4)
    s.dormer(4.4,B1-3.7,'N',7.25,w=1.25,h=1.35,depth=1.4)
    for u in (A0+3.1,A0+6.2,A1-6.2,A1-3.1):
        s.column(u,B1+0.02,0.3,3.4,0.15)
        s.box(u-0.26,u+0.26,B1-0.2,B1+0.24,3.15,3.42,mat='trim')
    s.band(A0,A1,B0+2.4,B1-2.1,6.45,6.8,mat='trim',off=0.12)
    s.band(A0+2.6,A1-2.6,B1-2.1,B1,3.35,3.62,mat='trim',off=0.1)
    s.steps(Fp,0.5,w=2.5,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.8m from nomination stories/form + photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
