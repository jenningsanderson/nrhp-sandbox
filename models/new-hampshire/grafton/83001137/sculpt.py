#!/usr/bin/env python3
"""Ashland Junior High School (83001137), 12 School St., Ashland.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
Brick school, granite foundation, basement+two classroom floors+hall under mansard, rectangle five bays wide four deep, three-bay central pavilion projecting from south facade, square wooden belfry concave roof, one-story open porches flanking pavilion, segmental-arch 6/6 windows in recessed panels, brick pilasters/frieze/corbel table, paired brackets, mansard twelve dormers. Photo 1 viewed.
MATCH: Chosen 8433169d v4 score131.7 point-in area3430.1 name Ashland Elementary School - MERGED complex footprint, far larger than historic block; model is historic block subset centred near NRHP point inside footprint, identity_held, modern additions omitted. Identity: assumptive identity_held: point-in merged Ashland Elementary footprint 3430m2; historic block modelled only at NRHP point, additions not modelled. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -30.0deg from east, explicit dimensions below. No procedural generator."""
import math, sys
from pathlib import Path
REF="83001137"; NAME='Ashland Junior High School'; GERS="8433169d-4d4d-4699-b008-00de82b15d76"
ANG=-30.0; EAVE=9.2; TOTAL=17.6
WALL=[0.48, 0.24, 0.2, 1]; ROOF=[0.3, 0.29, 0.31, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-71.63457215714286, 43.69732310952381)
FOOTPRINTS=[
 {'gersId': '8433169d-4d4d-4699-b008-00de82b15d76', 'version': 4, 'outline': [[-71.6349435, 43.6976218], [-71.635263, 43.6974277], [-71.6350971, 43.697285], [-71.6348727, 43.6974213], [-71.6348386, 43.697392], [-71.6348033, 43.6974135], [-71.6344173, 43.6970813], [-71.6343965, 43.6970939], [-71.6341863, 43.696913], [-71.6341347, 43.6969444], [-71.6341008, 43.6969152], [-71.6340191, 43.6969649], [-71.634053, 43.696994], [-71.6340009, 43.6970257], [-71.6343307, 43.6973095], [-71.6343621, 43.6972904], [-71.6346627, 43.697549], [-71.6345309, 43.697629], [-71.6349365, 43.6979779], [-71.635136, 43.6978567], [-71.6349296, 43.6976791], [-71.6349435, 43.6976218]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000016000000b3d30feaa2e851c003fdcfab4bd94540f7562426a8e851c08969954f45d9454034924e6ea5e851c0e57e87a240d94540e3e71ac1a1e851c05484e51945d94540424f1432a1e851c0fb3e1c2444d945402539059ea0e851c0fb2477d844d9454010e1044b9ae851c09b13c5f539d94540990cc7f399e851c0dc5e775f3ad945408f84228296e851c02194f77134d945409070b5a995e851c0af905e7935d945408497851b95e851c0eb0a6c8434d9454085e2d8c493e851c0defa552536d9454090bb085394e851c00dc1711937d945409dc8827893e851c05afc5c2338d9454053d6cadf98e851c056d80c7041d945409a547e6399e851c04ae8d3cf40d945406e1f4d509ee851c0c32d1f4949d945404bf37d279ce851c0dfde35e84bd9454059a2b3cca2e851c056eafe5657d94540c9207711a6e851c0b2e54b5e53d94540cbd0c2afa2e851c026cd7a8c4dd94540b3d30feaa2e851c003fdcfab4bd94540",-71.63457215714286,43.69732310952381)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-0.2,21.8,-8.7,7.3,0,9.2)
    s.roof_hip(-0.2,21.8,-8.7,7.3,9.2,11.7,1.7,over=.45)  # steep lower mansard tier (was plain hip)
    s.roof_hip(1.6,20.0,-7.0,5.6,11.55,13.4,3.6,over=.2)  # shallow upper mansard tier, inset
    s.walls(7.3,14.3,-10.5,-8.7,0,9.6); s.roof_hip(7.3,14.3,-10.5,-8.7,9.6,12.8,1.8,over=.3)
    s.walls(8.8,12.8,-10.2,-6.6,12.2,15.2,mat='trim')
    s.pyramid(10.8,-8.4,2.55,2.35,15.2,16.15); s.pyramid(10.8,-8.4,1.75,1.6,16.15,16.95); s.pyramid(10.8,-8.4,.95,.85,16.95,17.6)  # concave belfry cap, stepped tiers (was single pyramid)
    s.cyl(10.8,-8.4,.08,17.6,18.0,mat='accent',seg=8)
    for u in (2.2,16.2): s.box(u-.2,u+3.6,-10.55,-8.55,0,.32,mat='trim'); s.box(u-.2,u+3.6,-10.55,-8.55,3.4,3.75,mat='trim')  # stage6: open porches -- deck+roof only, solid porch walls removed

    F=((-0.2,-8.7),(21.8,-8.7))
    for u in (2.4,5.6,16.0,19.2):
     s.win(F,(u+.2)/22,1.2,1.6,4.3,'arch'); s.win(F,(u+.2)/22,1.2,5.3,8.0,'arch'); s.win(F,(u+.2)/22,1.0,.35,1.25,'arch')
    s.win(((7.3,-10.5),(14.3,-10.5)),.5,1.9,.7,3.9,'door'); s.win(((7.3,-10.5),(14.3,-10.5)),.5,1.5,4.2,5.4,'arch')
    for u in (9.3,12.3): s.win(((7.3,-10.5),(14.3,-10.5)),(u-7.3)/7,1.0,5.5,8.1,'arch')
    for sd in (-0.2,21.8):
     seg=((sd,-8.7),(sd,7.3))
     for t in (.2,.42,.64,.86): s.win(seg,t,1.15,1.6,4.3,'arch'); s.win(seg,t,1.15,5.3,8.0,'arch')
    for u in (2.5,5.5,10.8,16.0,19.5): s.dormer(u,-7.7,'S',9.55,w=1.35,h=1.8,depth=1.9); s.dormer(u,6.3,'N',9.55,w=1.35,h=1.8,depth=1.9)
    s.dormer(20.8,-0.7,'E',9.55,w=1.35,h=1.8,depth=1.9); s.dormer(0.8,-0.7,'W',9.55,w=1.35,h=1.8,depth=1.9)  # twelve documented mansard dormers total
    s.win(((8.8,-10.25),(12.8,-10.25)),.5,1.7,13.0,14.7,'arch'); s.win(((12.8,-6.55),(8.8,-6.55)),.5,1.7,13.0,14.7,'arch')
    s.win(((12.85,-10.2),(12.85,-6.6)),.5,1.5,13.0,14.7,'arch'); s.win(((8.75,-6.6),(8.75,-10.2)),.5,1.5,13.0,14.7,'arch')  # belfry arches all faces

    s.band(-0.2,21.8,-8.7,7.3,0,1.15,mat='accent',off=.08); s.band(-0.2,21.8,-8.7,7.3,4.65,5.05,mat='accent',off=.09); s.band(-0.2,21.8,-8.7,7.3,8.45,9.2,mat='accent',off=.11)
    s.brackets(((-0.2,-9.15),(21.8,-9.15)),9.15,n=18)
    # Stage 6: corbel table + paired brackets carried round back/ends (was front only)
    s.brackets(((21.8,7.75),(-0.2,7.75)),9.15,n=18); s.brackets(((-0.65,7.3),(-0.65,-8.7)),9.15,n=13); s.brackets(((22.25,-8.7),(22.25,7.3)),9.15,n=13)
    # Stage 6: brick pilasters between front bays (recessed-panel rhythm), clear of windows
    for u in (0.6,4.0,14.6,17.6,21.2): s.box(u-.28,u+.28,-8.84,-8.6,1.15,8.45,mat='wall')
    for v in (-5.2,-1.6,2.0,5.6): s.box(-.34,-.1,v-.28,v+.28,1.15,8.45,mat='wall'); s.box(21.7,21.94,v-.28,v+.28,1.15,8.45,mat='wall')
    for u in (2.6,5.2,16.6,19.2): s.column(u,-10.25,.35,3.4,.14)
    for u in (2.35,16.35): s.column(u,-10.25,.35,3.4,.14); s.column(u+3.1,-10.25,.35,3.4,.14)  # porch corner posts
    s.rail(((2.35,-10.3),(2.35,-8.8)),.4,1.2,n=3); s.rail(((19.45,-10.3),(19.45,-8.8)),.4,1.2,n=3)  # open-porch side rails
    s.box(8.9,12.7,-11.15,-10.45,4.15,4.55,mat='trim'); s.steps(((7.3,-10.5),(14.3,-10.5)),.5,w=3.4,top=.7,n=4)
    s.chimney(18,2,11.5,14.6,.85,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.2m/total 17.6m from nomination form + photo proportion; Overture height not used as identity.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
