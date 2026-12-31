#!/usr/bin/env python3
"""Warren and Ouachita Valley Railway Station (77000244), 325 W. Cedar St., Warren.
Evidence: NPS nomination Section 7 read; Photos PDF not digitized (placeholder), nomination photos in Text PDF viewed where noted. Warren & Ouachita Valley Railway Station, 325 W Cedar, rebuilt 1911 after fire. Two-storey frame section with hip roof, shed-roof dormers front and side, rectangular shingles, paired windows plain trim, one-storey porch roof across facade on brackets covering twin entries, projecting one-storey three-sided bay on north elevation, sign. Long one-storey warehouse/freight section with gable roof extending over loading docks alongside, bracketed eaves. Photo viewed: 2-storey hip-roof depot west, long low freight shed/dock east, arched windows on bay end.
MATCH: point-in-footprint score 90, no other candidate within 258 m; 39.6x11.6 m long rectangle rotated -5 deg = depot + freight warehouse. Identity high. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -5 deg, v perpendicular. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="77000244"; NAME="Warren and Ouachita Valley Railway Station"; GERS="dd692f48-f100-447b-b733-7bea3e9a7fad"
ANG=-5; EAVE=6.5; TOTAL=9.0
WALL=[0.82, 0.76, 0.64, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.22, 0.24, 0.26, 1]; TEXTURE="wood"
ANCHOR=(-92.06813855,33.61522588)
FOOTPRINTS=[
 {'gersId': 'dd692f48-f100-447b-b733-7bea3e9a7fad', 'version': 4, 'outline': [[-92.0679202, 33.6151889], [-92.0679309, 33.6152931], [-92.0683569, 33.6152629], [-92.0683462, 33.6151586], [-92.0679202, 33.6151889]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000386ff7cd580457c05d2e8782bece4040d278d8fa580457c02cfa9eecc1ce40402e7d9ef55f0457c097f848efc0ce40409373bdc85f0457c0346d5a84bdce4040386ff7cd580457c05d2e8782bece4040",-92.06813855,33.61522588)
T,_th=uv_transform(ANG)
def seg(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: two-storey depot (west) + long warehouse (east)
    s.walls(-20,-6,-5.8,5.8,0,6.5); s.roof_hip(-20,-6,-5.8,5.8,6.5,8.8,4.5,over=0.5)
    s.walls(-6,20,-5.8,5.8,0,4.0); s.roof_gable(-6,20,-5.8,5.8,4.0,6.2,axis='u',over=0.5)
    # Stage 2: openings
    S=seg(-20,-5.8,20,-5.8); N=seg(20,5.8,-20,5.8); W=seg(-20,5.8,-20,-5.8); E=seg(20,-5.8,20,5.8)
    s.win(S,0.08,1.4,0.3,2.8,'door'); s.win(S,0.2,1.4,0.3,2.8,'door')
    for t in (0.14,0.26): s.win(S,t,1.2,1.2,3.0); s.win(S,t,1.2,4.2,6.0)
    for t in (0.45,0.6,0.75,0.9): s.win(S,t,1.8,0.4,3.2,'door')
    for t in (0.1,0.22): s.win(N,1-t,1.2,4.2,6.0)
    for t in (0.45,0.65,0.85): s.win(N,1-t,1.4,1.2,3.0)
    for t in (0.3,0.7): s.win(W,t,1.2,1.2,3.2,'arch'); s.win(W,t,1.2,4.2,6.0)
    s.win(E,0.5,2.4,0.3,3.2,'door')
    # Stage 3: facade porch roof + brackets, dock, bay, dormers, sign band
    s.box(-20,-6,-7.6,-5.8,3.3,3.55,mat='roof')
    s.brackets(seg(-20,-7.4,-6,-7.4),3.3,n=8)
    s.box(-6,20,-7.8,-5.8,0,0.9,mat='trim')
    s.box(-6,20,-7.8,-5.8,3.6,3.85,mat='roof')
    for u in (-4,2,8,14,19): s.column(u,-7.5,0.9,3.6,0.11,mat='trim')
    s.prism([(-14,5.8),(-10,5.8),(-10.8,7.6),(-13.2,7.6)],0,3.4,mat='wall',cap='roof')
    s.dormer(-13,-3.2,'S',6.9,w=2.2,h=1.4,depth=1.6)
    s.dormer(-13,3.2,'N',6.9,w=2.2,h=1.4,depth=1.6)
    s.box(-17.5,-14.5,-5.95,-5.75,3.7,4.15,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.5m/total 9.0m inferred from nomination form, storeys and photo proportion; Overture height 4.1794514656066895 not used directly.",photo_credit="NRHP nomination Text PDF photos (Photos PDF not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
