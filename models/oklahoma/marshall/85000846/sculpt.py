#!/usr/bin/env python3
"""Worth Hotel (85000846), 203 E. Main St., Madill.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok2-1). Worth Hotel: 2-story rectangular brick commercial, approx 60x75ft, running-bond brick, flat roof 1ft parapet, adjoined N/E by 1-story commercial rows, west facade 3 bays with three 2/2 second-story windows, ground storefront window/door combinations + central 3x9ft paneled door, vertical metal advertising sign at right of facade, south side seven 2/2 windows above, doors below with shake-roof projection. Photo: corner view, brick 2-story block with storefronts, sign, adjoining lower rows.
MATCH: score 39.0 dist 1.0m margin 39, but area 1369.7m2 vs nomination 418m2 = merged row (text says adjoined N/E); hotel sub-block at nomination dims on west end, identity_held merged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 20deg from east; model rect u[-24,-1.1] v[-9.15,9.15] m about anchor.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="85000846"; NAME='Worth Hotel'; GERS="d90d6367-c734-4ee9-8062-af254892c85e"
ANG=20; EAVE=7.4; TOTAL=8.0
U0,U1,V0,V1=-24,-1.1,-9.15,9.15
WALL=[0.6, 0.26, 0.19, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.25, 0.27, 0.3, 1]; TEXTURE="brick"  # stage5 wall: red brick
ANCHOR=(-96.76985943,34.09131410)
FOOTPRINTS=[
 {'gersId': 'd90d6367-c734-4ee9-8062-af254892c85e', 'version': 1, 'outline': [[-96.7698876, 34.091497], [-96.7701885, 34.0914042], [-96.7700375, 34.0910822], [-96.7695876, 34.0912236], [-96.7696513, 34.0913628], [-96.7698041, 34.0913148], [-96.7698876, 34.091497]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000024e6a3d6453158c04f57772cb60b414057d0b4c44a3158c0c8db0022b30b414064cc5d4b483158c0b61fdf94a80b41400e5a59ec403158c0cb4f0537ad0b4140bbb486f7413158c01609b7c6b10b4140e9746a78443158c005d20f34b00b414024e6a3d6453158c04f57772cb60b4140",-96.76985943,34.09131410)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,EAVE+0.3,mat='roof')  # flat roof, parapet below
    [s.win(Lf,t,1.9,4.5,6.7) for t in (0.2,0.5,0.8)]  # west facade 3 bays upper
    [s.win(Lf,t,2.6,0.7,3.5) for t in (0.18,0.82)]  # storefront windows
    s.win(Lf,0.5,1.15,0.15,3.1,'door'); s.win(Lf,0.34,1.0,0.15,3.0,'door'); s.win(Lf,0.66,1.0,0.15,3.0,'door')
    [s.win(Bk,t,1.45,4.5,6.7) for t in (0.10,0.23,0.36,0.49,0.62,0.75,0.88)]  # south seven upper windows
    [s.win(Bk,t,1.6,0.9,3.4) for t in (0.18,0.38)]
    s.win(Bk,0.62,1.15,0.15,3.1,'door')
    [s.win(F,t,1.45,4.5,6.7) for t in (0.2,0.45,0.7)]
    s.band(U0,U1,V0,V1,7.0,7.4,mat='trim',off=0.1)  # parapet cap
    s.box(U0-0.22,U0+0.05,6.2,7.4,2.2,6.9,mat='accent')  # vertical metal sign (lettering not modelled)
    s.box(-13.5,-9.5,V0-1.5,V0,3.25,3.5,mat='roof')  # shake projection over south door
    s.band(U0,U1,V0,V1,3.65,3.95,mat='trim',off=0.08)  # storefront lintel band
    s.box(U0,U1,V0,V1,7.4,7.7,mat='wall')  # stage5: documented 1ft parapet cap course
    s.steps(Lf,0.5,w=2.0,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 8.0m from nomination dimensions/storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
