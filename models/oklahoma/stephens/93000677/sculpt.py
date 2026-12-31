#!/usr/bin/env python3
"""Chrislip, H. C., House (93000677), 709 N. 14th St., Duncan.
Evidence read/viewed: NPS nomination Text Section 7/description + Photos PDF (cache-ok3-2). 1928 one-story Mission Revival concrete/stucco adobe-sand house, 30-ft east facade, 19x8.5-ft arcaded porch with four bold 6x4-ft arched openings + 7.5-ft center arch entry, curvilinear front gable pierced by arched bell niche with bell, flat roof irregular parapet cone finials at corners, clay viga drainage pipes, 4/1 windows, flower boxes in arches. Photo viewed: arched arcade, bell gable, textured stucco.
MATCH: Score 90.0 point-in-footprint area 248 m2 bbox 25.6x13.2 m includes rear garage/carport merged west; house modelled at east portion, footprint merged flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -3.3deg, u -11.9..13.6 m, v -5.8..7.4 m; F=+v Bk=-v Lf=-u Rt=+u.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="93000677"; NAME="Chrislip, H. C., House"; GERS="60ea70d4-8e57-4547-af70-49e01d3b4aec"
ANG=-3.32; EAVE=3.5; TOTAL=5.6; W=25.6; D=13.2
U0=-11.91; U1=13.64; V0=-5.80; V1=7.38
WALL=[0.82, 0.72, 0.58, 1]; ROOF=[0.66, 0.42, 0.3, 1]; ACCENT=[0.35, 0.28, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-97.96505989,34.51113760)
FOOTPRINTS=[
 {'gersId': '60ea70d4-8e57-4547-af70-49e01d3b4aec', 'version': 4, 'outline': [[-97.965026, 34.5111056], [-97.9649137, 34.5111002], [-97.9649068, 34.5111971], [-97.9651848, 34.5112105], [-97.9651932, 34.5110915], [-97.9651184, 34.5110879], [-97.9651135, 34.5111562], [-97.9650227, 34.5111518], [-97.965026, 34.5111056]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000008a7269fcc27d58c0b76686e86b414140973d6425c17d58c052fd39bb6b414140086c7308c17d58c0af2715e86e4141402aa67796c57d58c0976f7d586f4141409514b3b9c57d58c0bde13e726b4141402431f77fc47d58c0cff00b546b41414066db696bc47d58c0e612fd906d414140731992eec27d58c05125146c6d4141408a7269fcc27d58c0b76686e86b414140",-97.96505989,34.51113760)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    # Stage 5 fix: every opening re-seated on its wall plane (arcade within the
    # 19-ft porch front, side windows on main walls, west door on house wall,
    # not the merged garage); curvilinear bell gable stepped up with arched
    # niche + bell, flower boxes under arches, viga pipes under parapet.
    s=UVSculptor(PTS,T,_th)
    A,B=0.5,U1-2.6; C,D=V0+1.2,V1-1.2; PC,PD=V0+2.2,V1-2.2
    F1=((A,D),(B,D)); B1=((B,C),(A,C)); W1=((A,D),(A,C)); E1=((U1,PC),(U1,PD))
    s.walls(A,B,C,D,0,3.5)
    s.box(A,B,C,D,3.5,3.85,mat='wall')                        # flat roof/parapet
    s.band(A,B,C,D,3.5,3.95,mat='wall',off=0.09)
    s.walls(B,U1,PC,PD,0,3.3)                                 # arcaded porch block
    s.box(B-0.1,U1+0.15,PC-0.15,PD+0.15,3.3,3.58,mat='wall')  # porch parapet slab
    for t in (0.13,0.32,0.68,0.87): s.win(E1,t,1.25,0.75,2.65,'arch')
    s.win(E1,0.5,1.4,0.1,2.9,'arch')                          # 7.5-ft centre arch entry
    for t in (0.2,0.45,0.7,0.9):
        s.win(F1,t,0.95,1.15,2.7); s.win(B1,t,0.95,1.15,2.7)
    # west door as panels: house west wall is east of footprint centroid, so
    # Builder.outward would offset a win() panel inside the house
    s.box(A-0.1,A+0.02,0.18,1.4,0.1,2.68,mat='trim')
    s.box(A-0.16,A-0.04,0.3,1.28,0.15,2.6,mat='accent')
    # curvilinear bell gable: stepped narrowing tiers on the porch front
    s.box(U1-0.55,U1+0.15,-1.65,1.65,3.58,4.35,mat='wall')
    s.box(U1-0.5,U1+0.12,-1.25,1.25,4.35,4.95,mat='wall')
    s.box(U1-0.45,U1+0.1,-0.8,0.8,4.95,5.45,mat='wall')
    s.cone(U1-0.15,0,0.3,5.45,5.85,mat='wall',seg=10)
    G1=((U1+0.16,-0.8),(U1+0.16,0.8))
    s.win(G1,0.5,0.8,4.15,5.15,'arch')                        # bell niche
    s.cone(U1+0.05,0,0.3,4.35,4.85,mat='accent',seg=10)       # bell
    for u,v in [(0.7,C+0.2),(0.7,D-0.2),(B-0.2,C+0.2),(B-0.2,D-0.2)]:
        s.cone(u,v,0.34,3.95,4.65,mat='wall',seg=10)          # corner cone finials
    for v in [PC+0.7+i*1.45 for i in range(6)]:                # clay viga pipes
        s.box(U1-0.15,U1+0.45,v-0.09,v+0.09,3.12,3.3,mat='roof')
    for t in (0.13,0.32,0.68,0.87):                           # flower boxes in arches
        vv=PC+(PD-PC)*t; s.box(U1-0.05,U1+0.35,vv-0.6,vv+0.6,0.35,0.75,mat='trim')
    s.steps(E1,0.5,w=2.0,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.5m/total 5.6m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
