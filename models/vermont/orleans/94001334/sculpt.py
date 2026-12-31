#!/usr/bin/env python3
"""Irasburg Town Hall (94001334), Irasburg, Orleans County, VT.
Evidence: Two-story wooden town hall 40x80ft, clapboard, flat hip roof with dormers, granite slab foundation, wooden water table, box cornice/partial entablature, asphalt shingles.
Evidence: Front west 3-bay facade, central pedimented one-story porch on Tuscan columns (late 1940s, replacing 3-bay hip porch), double door with transoms, central hipped dormer with two windows.
Evidence: Side facades 7 bays, large 2/2 sash, three hipped dormers each side with two windows; rear east door/stair. Photos front/north, south/rear, context.
Match: Chosen c20ba5fe score115 point-in-footprint name-sim 1.00; Leach Library and other neighbours rejected by name.
Footprint problem: oversize: 28.4m footprint length exceeds documented 40x80ft (12.2x24.4m); modelled at documented scale inside footprint
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 65 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round after independent judge held stage 3 (see JUDGE.md/README);
this script is the clean final model only."""
import sys
from pathlib import Path
REF="94001334"; NAME='Irasburg Town Hall'; GERS="c20ba5fe-f28c-44b4-a92b-15aeb2f84409"
ANG=65; EAVE=7.4; TOTAL=11.0
WALL=[0.92, 0.9, 0.85]; ROOF=[0.34, 0.33, 0.33]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.2781245, 44.80254635)
FOOTPRINTS=[
 {'gersId': 'c20ba5fe-f28c-44b4-a92b-15aeb2f84409', 'version': 2, 'outline': [[-72.2779282, 44.8025436], [-72.2782517, 44.8026525], [-72.2783208, 44.8025491], [-72.2779973, 44.8024402], [-72.2779282, 44.8025436]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b7685c93c91152c09bcea9bfb96646409ce337e0ce1152c0bdc62e51bd664640fb720b02d01152c095f7ccedb966464015f82fb5ca1152c073ff475cb6664640b7685c93c91152c09bcea9bfb9664640",-72.2781245,44.80254635)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing / footprint lock
    s.walls(-6,6,-12,12,0,7.4); s.roof_hip(-6,6,-12,12,7.4,10.8,inset=5.2)
    s.box(-3.2,3.2,-3.4,3.4,10.8,11.15,mat="roof")
    s.box(-2.2,2.2,12,14.1,0,0.5,mat="trim")
    s.roof_gable(-2.2,2.2,12,14.2,3.6,4.9,axis="v",over=0.25)
    # openings / identity
    for u in (-1.8,-0.6,0.6,1.8): s.column(u,13.8,0.5,3.6,r=0.14)
    s.win(((-6,12),(6,12)),0.5,1.9,0.5,3.3,"door")
    W(((-6,12),(6,12)),(0.18,0.82),1.15,1.2,3.6); W(((-6,12),(6,12)),(0.18,0.5,0.82),1.15,4.6,6.9)
    # documented irregular side fenestration (not a regular 7x2 grid;
    # exact omitted bays are inference from the judge's Section 7 reading)
    for v in (-10,-6.7,-3.4,3.2,9.8):
        W(((-6,-12),(-6,12)),((v+12)/24,),1.1,1.2,3.6)
    for v in (-10,-3.4,0,6.6,9.8):
        W(((-6,-12),(-6,12)),((v+12)/24,),1.1,4.6,6.9)
    for v in (-9.9,-3.3,0,6.6,9.9):
        W(((6,-12),(6,12)),((v+12)/24,),1.1,1.2,3.6)
    for v in (-6.6,0,3.3,9.9):
        W(((6,-12),(6,12)),((v+12)/24,),1.1,4.6,6.9)
    W(((-6,-12),(6,-12)),(0.25,0.75),1.1,4.6,6.9)
    s.win(((-6,-12),(6,-12)),0.42,1.2,0.4,2.9,"door")
    # hipped dormers, two windows each (front + three per side)
    def dormer2(u0,u1,v0,v1,seg):
        s.walls(u0,u1,v0,v1,7.9,9.5)
        s.roof_hip(u0,u1,v0,v1,9.5,10.3,inset=0.75,over=0.14)
        W(seg,(0.3,0.7),0.75,8.15,9.35)
    dormer2(-1.5,1.5,8.6,10.4,((-1.5,10.4),(1.5,10.4)))
    for v in (-7,0,7):
        dormer2(-4.6,-2.9,v-1.4,v+1.4,((-4.6,v-1.4),(-4.6,v+1.4)))
        dormer2(2.9,4.6,v-1.4,v+1.4,((4.6,v+1.4),(4.6,v-1.4)))
    # materials / refinement
    s.band(-6,6,-12,12,6.95,7.4,mat="trim",off=0.12)
    s.band(-6,6,-12,12,0,0.65,mat="trim",off=0.07)   # granite slab foundation
    s.band(-6,6,-12,12,0.65,0.85,mat="trim",off=0.1) # wooden water table
    # late-1980s 12x15 ft rear shed ell + brick outside-end chimney
    s.walls(-1.85,1.85,-16.6,-12,0,3.2); s.roof_shed_v(-1.85,1.85,-16.6,-12,3.0,3.9)
    W(((-1.85,-16.6),(1.85,-16.6)),(0.3,0.7),0.9,1.1,2.6)
    s.box(4.0,5.0,-12.75,-11.9,0,9.2,mat="accent")
    s.box(3.9,5.1,-12.85,-11.8,9.2,9.45,mat="trim")
    s.steps(((-6,14.1),(6,14.1)),0.5,w=2.8,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4m/flat-hip top 11.0m from 2-story town hall photos; Overture height 12.0m corroborates.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
