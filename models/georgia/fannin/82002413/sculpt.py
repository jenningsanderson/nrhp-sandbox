#!/usr/bin/env python3
"""Blue Ridge Depot (82002413), Depot St., Blue Ridge.
Evidence: 1906 one-story wood-frame weatherboard depot, wide overhanging eaves on diagonal brackets at beaded corner boards, central chimney, two small weatherboarded roof gables, three siding bands (vertical/horizontal/vertical), 1/1 large-pane windows, doors with large transoms, two station-name signs, loading platform at northeast freight end, four sliding freight doors. Photo 1 viewed (street side, hip roof, cross gable, brackets).
MATCH: score 104.6 point-in-footprint, name Blue Ridge Scenic Railway, margin 73.1; footprint main block plus narrower NE freight extension matches plan. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 59deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82002413"; NAME='Blue Ridge Depot'; GERS="09341951-2438-4212-8d54-af2eebecdfc9"
ANG=59; EAVE=3.8; TOTAL=6.6
WALL=[0.78, 0.74, 0.66, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.3, 0.38, 0.34, 1]; TEXTURE="wood"
ANCHOR=(-84.32473754,34.86555366)
FOOTPRINTS=[
 {'gersId': '09341951-2438-4212-8d54-af2eebecdfc9', 'version': 2, 'outline': [[-84.3245834, 34.8656665], [-84.3246709, 34.8657085], [-84.3247602, 34.8655835], [-84.3247822, 34.8655941], [-84.3248317, 34.8655249], [-84.324814, 34.8655165], [-84.324849, 34.8654675], [-84.3247419, 34.865416], [-84.3246634, 34.8655259], [-84.3246787, 34.8655332], [-84.3245834, 34.8656665]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000c4f473f9c51455c0145fed28ce6e4140a05d7468c71455c042af3f89cf6e4140b78201dfc81455c0863aac70cb6e4140abd4473bc91455c0278e97c9cb6e4140100de60aca1455c0d4af1985c96e41401cd2a8c0c91455c0fed2a23ec96e4140dac87553ca1455c01d2098a3c76e414005094092c81455c0b3b794f3c56e4140534dff48c71455c0a52b7d8dc96e41404d8d2b89c71455c016cdb9cac96e4140c4f473f9c51455c0145fed28ce6e4140",-84.32473754,34.86555366)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-13.4,1.8,-7.4,5.7,0,3.8); s.walls(1.8,17.9,-5.6,3.6,0,3.6)
    s.roof_hip(-13.4,17.9,-7.4,5.7,3.8,6.6,7.0,over=0.95)
    # Openings/features
    F=((-13.4,-7.4),(1.8,-7.4)); F2=((1.8,-5.6),(17.9,-5.6)); Bk=((17.9,3.6),(-13.4,5.7))
    for t in (0.14,0.38,0.78): s.win(F,t,1.35,0.9,3.15)
    s.win(F,0.58,1.15,0.15,3.15,'door')
    for t in (0.18,0.42,0.66,0.9): s.win(F2,t,2.6,0.15,3.2,'door')  # four sliding freight doors
    for t in (0.18,0.45,0.72): s.win(Bk,t,1.35,0.9,3.15)
    s.win(Bk,0.9,2.2,0.2,3.0,'door')
    Lf=((-13.4,5.7),(-13.4,-7.4)); Rt=((17.9,-5.6),(17.9,3.6))
    s.win(Lf,0.5,1.15,0.15,3.15,'door'); s.win(Rt,0.5,2.4,0.2,3.0,'door')
    # Materials/refinement
    # Stage 5 fix (j-ga10): documented cross-gables at silhouette scale, not small dormers
    s.dormer(-5.5,-5.2,'S',3.9,w=5.6,h=2.7,depth=4.2)
    s.dormer(-5.5,3.6,'N',3.9,w=5.6,h=2.7,depth=4.2)
    s.chimney(-2,0,5.4,7.3,0.8)
    for h in (0.95,2.95): s.band(-13.4,1.8,-7.4,5.7,h,h+0.22,mat='trim',off=0.07)
    s.brackets(F,3.75,n=16); s.brackets(F2,3.55,n=16); s.brackets(Bk,3.75,n=16)
    s.box(-8.5,-2.5,-7.7,-7.4,2.95,3.65,mat='accent'); s.box(-8.5,-2.5,5.7,6.0,2.95,3.65,mat='accent')  # two station signs (lettering not modelled)
    s.box(1.8,17.9,3.6,5.0,0,0.55,mat='trim')  # NE loading platform
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 6.6m from nomination form, photo proportion and footprint scale; Overture ML height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
