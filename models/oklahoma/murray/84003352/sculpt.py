#!/usr/bin/env python3
"""Murray County Courthouse (84003352), Wyandotte Ave., Sulphur.
Evidence: Section 7 + photo viewed (front, 1983): 1923 two-story red/tan polychrome brick Neoclassical Revival, flat roof, front (north/Wyandotte) four concrete Tuscan columns, slightly recessed central section, brick arches over central doorway + ground windows, patterned keystone/parquet brick in entry arch, concrete frieze inscribed MURRAY COUNTY COURT HOUSE, projecting cornice + balustraded parapet with four concrete torches above columns, two concrete urns in niches flanking door.
MATCH: nearest candidate score 27.1 dist 12.9m, margin 9.5; 12.4x14.7m fits small 2-story courthouse photo proportions; S/W neighbours rejected as separate square buildings; identity_held (below 34, road match not in match evidence). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, u -7.6..5.2m, v -9.0..6.0m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003352"; NAME='Murray County Courthouse'; GERS="346c55f9-6530-4fad-a4a6-1f5b1593617f"
ANG=0; EAVE=8.0; TOTAL=9.2
U0=-7.63; U1=5.23; V0=-9.00; V1=6.00
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.85, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-96.97510108,34.50471474)
FOOTPRINTS=[{'gersId': '346c55f9-6530-4fad-a4a6-1f5b1593617f', 'version': 4, 'outline': [[-96.9750487, 34.504769], [-96.9751842, 34.5047659], [-96.9751797, 34.5046333], [-96.9750441, 34.5046365], [-96.9750487, 34.504769]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000078a0a932673e58c06f8445459c404140dca4fd6a693e58c06951442b9c40414047ce1d58693e58c07dfcefd297404140196a5e1f673e58c017efc7ed9740414078a0a932673e58c06f8445459c404140",-96.97510108,34.50471474)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0+0.15,U1-0.15,V0+0.15,V1-0.15,EAVE-0.2,EAVE+0.05,mat='roof')
    s.win(F,0.5,1.9,0.15,3.4,'arch')
    for t in (0.14,0.86): s.win(F,t,1.5,1.1,3.5,'arch'); s.win(F,t,1.5,4.9,7.2)
    s.win(F,0.5,1.4,4.9,7.2)
    for seg in (Lf,Rt):
        for t in (0.25,0.55,0.85): s.win(seg,t,1.2,1.2,3.5); s.win(seg,t,1.2,4.9,7.2)
    for t in (0.25,0.5,0.75): s.win(Bk,t,1.2,4.9,7.2)
    for t in (0.3,0.43,0.57,0.7):
        u=U0+(U1-U0)*t; s.column(u,V1+0.55,0.5,7.3,0.34,mat='trim'); s.box(u-0.45,u+0.45,V1+0.1,V1+1.0,0,0.5,mat='trim'); s.cyl(u,V1+0.55,0.2,8.55,9.2,mat='trim')  # Tuscan columns + parapet torches
    s.band(U0,U1,V0,V1,7.35,7.85,mat='trim',off=0.16)  # frieze/cornice (lettering not modelled)
    s.rail(((U0,V1),(U1,V1)),8.05,8.55,n=12)
    for t in (0.36,0.64): s.cyl(U0+(U1-U0)*t,V1+0.35,0.32,0.4,1.5,mat='trim')  # urns flanking door
    s.steps(F,0.5,w=3.4,top=0.45,n=3)
    #STAGE5 fix: Tuscan columns/entablature, inscribed frieze, seated torches, urn niches
    for t in (0.3,0.43,0.57,0.7):
        u=U0+(U1-U0)*t; s.column(u,V1+0.55,0.5,7.3,0.43)
        s.box(u-0.58,u+0.58,V1+0.02,V1+1.08,6.8,7.3,mat='trim')  # capital
        s.box(u-0.42,u+0.42,V1+0.14,V1+0.96,7.85,8.6,mat='trim')  # torch pedestal on parapet
        s.cyl(u,V1+0.55,0.3,8.6,9.45,mat='trim'); s.cone(u,V1+0.55,0.36,9.45,9.95,mat='accent',seg=8)  # torch + flame
    s.box(U0-0.2,U1+0.2,V1-0.1,V1+1.15,7.3,7.9,mat='trim')  # entablature/frieze over columns
    s.box(U0+1.2,U1-1.2,V1+1.08,V1+1.28,7.42,7.8,mat='wall')  # inscription panel, lettering not modelled
    for t in (0.36,0.64):  # urn niches flanking door
        u=U0+(U1-U0)*t; s.win(((u-0.55,V1+0.42),(u+0.55,V1+0.42)),0.5,0.95,0.3,2.3,'arch'); s.cyl(u,V1+0.55,0.4,0.4,1.65,mat='trim')
    s.rail(((U0,V0),(U1,V0)),8.05,8.55,n=12)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 9.2m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok2-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
