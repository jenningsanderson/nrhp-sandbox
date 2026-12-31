#!/usr/bin/env python3
"""First Baptist Church (91001576), 123 S. Beaver St., Flagstaff.
Evidence (text+photos): Section 7 + photo viewed: First Baptist Church 1939-40 Gothic Revival, uncoursed malpais boulders, Moenkopi red sandstone trim, steeply gabled shingle roof 40 ft crest, wooden slatted steeple +10 ft with bell, buttresses, pointed-arch entry pine door, amber steel casement/sash windows, long axis E-W entrance east, original 70x39 ft, 1949 north annex doubling area matching style/materials with later dormer/skylights, small west cinder-block addition.
MATCH: Score 38.4 dist 1.6 m, name 'Flagstaff Christian Fellowship' (reuse), area 776.6 m2 = nave+annex+west addition footprint. GERS 124d3e87-7407-4ab0-8f75-4981d3991e70 v3 score 38.4 dist 1.6m area 776.6m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -18.73deg (footprint longest edge),
u -24.1..11.0m, v -10.9..16.2m; openings on modelled walls, not bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="91001576"; NAME="First Baptist Church"; GERS="124d3e87-7407-4ab0-8f75-4981d3991e70"
ANG=-18.73; EAVE=4.6; TOTAL=12.2
WALL=[0.18, 0.16, 0.15, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.85, 0.55, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-111.65154363,35.19536397)
FOOTPRINTS=[
 {'gersId': '124d3e87-7407-4ab0-8f75-4981d3991e70', 'version': 3, 'outline': [[-111.6517359, 35.1955723], [-111.6518329, 35.1953402], [-111.6515035, 35.1952483], [-111.6514919, 35.1952759], [-111.6514563, 35.1952659], [-111.65144, 35.1953048], [-111.651475, 35.1953145], [-111.6514602, 35.1953499], [-111.6515999, 35.1953889], [-111.6515866, 35.1954205], [-111.6514913, 35.1953939], [-111.6514501, 35.1954925], [-111.6517359, 35.1955723]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000044087e0ab6e95bc073405c83089941403dfd56a1b7e95bc00b4c5de800994140b16ebc3bb2e95bc0c08c73e5fd984140f806150bb2e95bc03619faccfe9841407cd1c375b1e95bc013431779fe98414099d36531b1e95bc03c6068bfff98414058ca32c4b1e95bc0a1f7c6100099414052691f86b1e95bc070e3bb3901994140eb2411d0b3e95bc02ec0e38002994140c2604898b3e95bc0e63bf889039941403ac89008b2e95bc0402bd5aa02994140769ec25bb1e95bc0800ef3e50599414044087e0ab6e95bc073405c8308994140",-111.65154363,35.19536397)
T,_th=uv_transform(ANG)

def stage1():
    s=UVSculptor(PTS,T,_th)
    s.walls(-24.1,7.6,-10.9,1.0,0,4.6)          # nave + west addition strip
    s.roof_gable(-24.1,7.6,-10.9,1.0,4.6,12.2,axis='u',over=0.45)  # steep Gothic roof
    s.walls(-24.1,3.5,4.7,16.2,0,4.2)           # 1949 annex block
    s.roof_gable(-24.1,3.5,4.7,16.2,4.2,8.4,axis='u',over=0.4)
    s.walls(-24.1,-5.7,1.0,4.7,0,3.8)           # connector
    s.roof_shed_v(-24.1,-5.7,1.0,4.7,4.6,3.9,over=0.25)
    s.walls(7.6,11.0,-7.7,-3.2,0,3.6)           # entry tab in footprint
    s.roof_gable(7.6,11.0,-7.7,-3.2,3.6,6.2,axis='u',over=0.35)
    return s
def stage2(s):
    E=((11.0,-7.7),(11.0,-3.2)); s.win(E,0.5,1.7,0.2,3.5,'gothic')  # pointed-arch entry
    S=((-24.1,-10.9),(7.6,-10.9))
    for t in (0.14,0.30,0.46,0.62,0.78,0.92): s.win(S,t,1.25,1.5,4.0,'gothic')  # amber sash
    N=((-24.1,16.2),(3.5,16.2))
    for t in (0.15,0.35,0.55,0.75,0.92): s.win(N,t,1.15,1.4,3.6,'gothic')
    W=((-24.1,1.0),(-24.1,-10.9)); s.win(W,0.5,1.3,1.5,4.0,'gothic')
def stage3(s):
    for u in (-20,-14,-8,-2,4):                 # buttresses on nave south wall
        s.box(u-0.45,u+0.45,-11.75,-10.9,0,3.9,mat='wall')
        s.box(u-0.5,u+0.5,-11.8,-10.9,3.9,4.25,mat='trim')  # sandstone caps
    s.box(3.4,6.2,-6.4,-3.6,9.8,12.6,mat='trim')        # slatted steeple base on ridge
    s.pyramid(4.8,-5.0,1.7,1.7,12.6,15.2,mat='roof')    # steeple spire (+10ft)
    s.win(((3.4,-3.6),(6.2,-3.6)),0.5,1.1,10.5,12.2,'arch')  # bell opening
    s.dormer(-8,13.5,'N',5.6,w=1.2,h=1.4,depth=1.4)     # documented annex dormer
    s.steps(((11.0,-7.7),(11.0,-3.2)),0.5,w=2.4,top=0.5,n=3)

def build():
    s=stage1(); stage2(s); stage3(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Nave eave 4.6/ridge 12.2 m (40 ft crest in nomination), steeple to 15.2 m (50 ft).",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
