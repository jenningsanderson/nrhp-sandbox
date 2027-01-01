#!/usr/bin/env python3
"""Renfrow Building (84003365), 127 W. Main St., Billings.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok4-1. 1900 Renfrow Building two-story native sandstone rock-faced ashlar, flat roof/2-ft parapet, north facade display window+door, three upper sash, west side 3 lower/6 upper sash, cutaway NW entry with Richardsonian arch/fanlight, Dr Renfrow/1900 inscription, crenellated parapet, urn merlon, belt course, rock-faced lintels. Photos front/west viewed. Nomination 15x50 ft conflicts footprint/photo scale.
MATCH: nearest 6.9m score33.1 area178m2 24x7.4; assumptive, model footprint length, identity_held; nomination dimension conflict flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 7.4m at 0deg, v depth 20m, front facade at +v, centre offset (0,0)m from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003365"; NAME="Renfrow Building"; GERS="610c50f0-67d3-4d5f-a494-a56252b6a45e"
ANG=0; EAVE=7.4; TOTAL=8.5; W=7.4; D=20; OU=0; OV=0
WALL=[0.58, 0.46, 0.36, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="ashlar"
ANCHOR=(-97.445106,36.52865488)
FOOTPRINTS=[{'gersId': '610c50f0-67d3-4d5f-a494-a56252b6a45e', 'version': 4, 'outline': [[-97.4450667, 36.5287638], [-97.4451498, 36.5287626], [-97.4451453, 36.528546], [-97.4450622, 36.5285471], [-97.4450667, 36.5287638]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000079420af97b5c58c083273e88ae4342408a3496557d5c58c0892c2d7eae434240f55db6427d5c58c03f373465a7434240e46b2ae67b5c58c0a4726e6ea743424079420af97b5c58c083273e88ae434240",-97.445106,36.52865488)
T,_th=uv_transform(ANG)
U0=OU-W/2; U1=OU+W/2; V0=OV-D/2; V1=OV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+0.3,mat='roof')
    s.band(U0,U1,V0,V1,EAVE-0.15,EAVE+0.55,mat='wall',off=0.12)
    # Stage 2: openings/features
    s.win(F,.36,3.9,0.6,3.7); s.win(F,.84,1.4,0.15,3.5,'door')
    for t in (.22,.5,.78): s.win(F,t,1.3,4.4,7.0)
    for t in (.12,.27,.42,.57,.72,.87): s.win(Lf,t,1.0,4.55,6.85)
    for t in (.25,.5,.75): s.win(Lf,t,1.0,1.05,3.3)
    s.win(Bk,.35,1.0,1.1,3.3); s.win(Bk,.7,1.2,0.2,3.25,'door')
    # Stage 3: materials/refinement
    s.win(((U0,V1-2.6),(U0+2.6,V1)),.5,2.5,0.12,4.15,'arch')
    s.band(U0,U1,V0,V1,3.85,4.15,mat='trim',off=0.1)
    for i in range(7):
     v=V0+1+i*(D-2)/6; s.box(U0-0.3,U0+0.48,v-0.48,v+0.48,EAVE+0.4,EAVE+1.15,mat='wall')
    s.cyl(U0+0.4,V1-0.4,0.42,EAVE+0.5,TOTAL+0.35)
    s.box(OU-1.85,OU+1.85,V1,V1+0.34,6.85,7.6,mat='trim')
    # Stage 5 fix: larger cutaway arch entry, display window and inscription
    # panel (above, lettering not modelled), deeper rock-faced ashlar,
    # larger crenellated merlons; west sash rhythm strengthened.
    for t in (.12,.27,.42,.57,.72,.87): s.win(Lf,t,1.22,4.4,7.0)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 8.5m from nomination dimensions + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
