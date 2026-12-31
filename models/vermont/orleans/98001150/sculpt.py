#!/usr/bin/env python3
"""Derby House Hotel (98001150), Derby, Orleans County, VT.
Evidence: Wood-frame clapboard French Second Empire main block 45x40ft, 2.5-story 3x3-bay, dormered mansard (wood-shingle face, asphalt hipped top), stone foundation, facing east Main St.
Evidence: Two-story porch wraps east and south sides, five posts, flat roof, balustrade/valance; peaked lintels, 1/1 sash, Queen Anne panes first floor front/south, brick chimney front slope.
Evidence: Rear 1.5-story 3x3-bay gable ell 35x28ft, central south wall dormer with imbricated shingles. Photos front/south porch, rear ell.
Match: Chosen 91b2f048 name-sim 1.00 dist36.4m; rejected 3c9bfdca (32.3, 7.7m, 190m2) and b8ccbc5d/a25ebdbf fragments as neighbours, noting 91b2f048 also appears as Jenne candidate and is claimed here only.
Footprint problem: reassigned: nearest unnamed 3c9bfdca is neighbour/fragment; chosen named footprint area257m2 matches 45x40ft main + 35x28ft ell
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 70 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round after independent judge held stage 3 (see JUDGE.md/README);
this script is the clean final model only."""
import sys
from pathlib import Path
REF="98001150"; NAME='Derby House Hotel'; GERS="91b2f048-f26e-4801-9ae2-7f6d4892aadf"
ANG=70; EAVE=6.8; TOTAL=10.2
WALL=[0.9, 0.88, 0.82]; ROOF=[0.36, 0.34, 0.33]; ACCENT=[0.42, 0.38, 0.34]; TEXTURE="clapboard"  # accent = wood-shingle mansard face
ANCHOR=(-72.13408461666667, 44.947528049999995)
FOOTPRINTS=[
 {'gersId': '91b2f048-f26e-4801-9ae2-7f6d4892aadf', 'version': 2, 'outline': [[-72.1339221, 44.9475693], [-72.1341527, 44.9476285], [-72.1342042, 44.9475277], [-72.1341181, 44.9475056], [-72.1341275, 44.9474871], [-72.1339831, 44.9474501], [-72.1339221, 44.9475693]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000008cedff2d920852c0c81869f349794640e3ca34f5950852c0f72004e44b794640187f36cd960852c0edc67196487946404e531564950852c070630edd47794640a27f828b950852c0e1f0dd4147794640de2dda2d930852c0c40b7d0b467946408cedff2d920852c0c81869f349794640",-72.13408461666667,44.947528049999995)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing / footprint lock
    s.walls(-3,8.5,-10,2,0,6.8)
    # true mansard: steep wood-shingle face, cornice break, hipped asphalt top
    s.roof_hip(-3,8.5,-10,2,6.8,9.0,inset=1.1,mat="accent")
    s.band(-1.9,7.4,-8.9,0.9,8.88,9.14,mat="trim",off=0.1)
    s.roof_hip(-1.9,7.4,-8.9,0.9,9.0,10.2,inset=2.8)
    # rear ell at documented 35x28 ft (10.7x8.5 m)
    s.walls(-6.2,2.3,2,12.7,0,5.0); s.roof_gable(-6.2,2.3,2,12.7,5.0,8.2,axis="v")
    s.box(-3,8.5,-12.0,-10,0,0.45,mat="trim"); s.box(-3,8.5,-12.0,-10,3.45,3.75,mat="trim")
    s.box(-3.1,8.6,-12.1,-9.9,6.7,7.0,mat="roof")
    s.box(-5.2,-3,-10,2,0,0.45,mat="trim"); s.box(-5.2,-3,-10,2,3.45,3.75,mat="trim")
    s.box(-5.3,-2.9,-10.1,2.1,6.7,7.0,mat="roof")
    # openings / identity
    for u in (-2.4,0.6,3.6,6.6,8.2): s.column(u,-11.8,0.45,6.7,r=0.12)
    for v in (-9,-5,-1,1.6): s.column(-5.0,v,0.45,6.7,r=0.12)
    s.rail(((-3,-12),(8.5,-12)),0.45,1.5,n=12); s.rail(((-3,-12),(8.5,-12)),3.75,4.8,n=12)
    s.rail(((-5.2,-10),(-5.2,2)),0.45,1.5,n=9); s.rail(((-5.2,-10),(-5.2,2)),3.75,4.8,n=9)
    for u in (-0.5,5.5):
        W(((-3,-10),(8.5,-10)),((u+3)/11.5,),1.35,1.0,3.2); W(((-3,-10),(8.5,-10)),((u+3)/11.5,),1.1,4.3,6.3)
        for h in (3.25,6.35):  # peaked lintels
            s.box(u-0.8,u+0.8,-10.14,-9.98,h,h+0.18,mat="trim")
            s.box(u-0.28,u+0.28,-10.16,-9.98,h+0.18,h+0.4,mat="trim")
    s.win(((-3,-10),(8.5,-10)),0.5,1.4,0.45,3.2,"door")
    # south porch wall (u=-3): full 3-bay fenestration, was blank
    for v in (-7.5,-4.0,-0.5):
        W(((-3,-10),(-3,2)),((v+10)/12,),1.2,1.0,3.2)
        W(((-3,-10),(-3,2)),((v+10)/12,),1.1,4.3,6.3)
        for h in (3.25,6.35):
            s.box(-3.14,-2.98,v-0.72,v+0.72,h,h+0.18,mat="trim")
            s.box(-3.16,-2.98,v-0.26,v+0.26,h+0.18,h+0.4,mat="trim")
    for v in (-7,-4,0):
        W(((8.5,-10),(8.5,2)),((v+10)/12,),1.1,1.0,3.2); W(((8.5,-10),(8.5,2)),((v+10)/12,),1.1,4.3,6.3)
    for u in (-1,2.7,6.4): s.dormer(u,-9.55,"S",7.15,w=1.05,h=1.55,depth=1.5)
    for v in (-7.5,-0.5):
        s.dormer(8.05,v,"E",7.15,w=1.05,h=1.55,depth=1.5)
        s.dormer(-2.55,v,"W",7.15,w=1.05,h=1.55,depth=1.5)
    W(((-6.2,12.7),(2.3,12.7)),(0.25,0.55,0.85),1.05,1.1,3.1)
    for v in (5.5,9.5):
        W(((-6.2,2),(-6.2,12.7)),((v-2)/10.7,),1.05,1.1,3.1)
        W(((2.3,2),(2.3,12.7)),((v-2)/10.7,),1.05,1.1,3.1)
    s.dormer(-6.2,7.4,"W",4.6,w=1.6,h=1.7)
    # materials / refinement
    s.chimney(2.7,-6.5,8.6,11.0,w=0.8,mat="accent")
    s.band(-3,8.5,-10,2,6.45,6.8,mat="trim",off=0.1)
    s.steps(((-3,-12),(8.5,-12)),0.5,w=2.6,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/mansard top 10.2m from 2.5-story hotel photos; Overture height 4.4m rejected as under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
