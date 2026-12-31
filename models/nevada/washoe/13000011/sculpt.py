#!/usr/bin/env python3
"""Washoe County Library (13000011), 301 S. Center St., Reno.
Evidence read/viewed: 1965 Downtown Library Contemporary: square brick flat roof slight overhang, 2 stories street, dark brown brick, facade NE three vertical segments middle recessed, angled/zigzag glass entry tall panels copper geometric panels above, clerestory below roofline otherwise windowless exterior, interior atrium/bridge not modelled. Photos PDF not digitized: text-only.
MATCH: REASSIGNED: top 7c5630a4 Pioneer Center rejected (that is 04001528); chosen 87a49e4a exact name Washoe County Library score25 name-sim1.00 area1997m2, NRHP point apparently at Pioneer, flagged.
Frame: u at 111deg from east, u -28..28m, v -17..17m, front +v unless body notes otherwise.
Anchor = footprint ring vertex-mean (-119.810492, 39.522498025), never the NRHP point.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage-5 fix round applied against independent judge HELD verdict (stage-3 mean 2.70); pending independent re-judge. Fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927.
"""
import math, sys
from pathlib import Path
REF="13000011"; NAME='Washoe County Library'; GERS="87a49e4a-2c9a-44d6-9e04-bbbb695de8fc"
ANG=111; EAVE=9.6; TOTAL=10.6
U0,U1,V0,V1=-28,28,-17,17
WALL=[0.38, 0.26, 0.2, 1]; ROOF=[0.62, 0.4, 0.22, 1]; ACCENT=[0.25, 0.35, 0.42, 1]; TEXTURE="brick"  # brick / copper / glass
ANCHOR=(-119.810492,39.522498025)
FOOTPRINTS=[
 {'gersId': '87a49e4a-2c9a-44d6-9e04-bbbb695de8fc', 'version': 3, 'outline': [[-119.8105715, 39.5224501], [-119.8104609, 39.5222306], [-119.8100842, 39.5223435], [-119.8103257, 39.5228228], [-119.8107043, 39.5227093], [-119.8105953, 39.522493], [-119.810608, 39.5224892], [-119.8105861, 39.5224457], [-119.8105715, 39.5224501]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000075e44867e0f35dc05ea516a5dfc24340f30b6597def35dc038fcc973d8c243406880666bd8f35dc09be3dc26dcc24340ef265360dcf35dc034cd85dbebc2434080ce4994e2f35dc054686a23e8c24340a5f21bcbe0f35dc0c8b1f50ce1c2434010786000e1f35dc0b14115ede0c24340e68585a4e0f35dc0c9b72d80dfc2434075e44867e0f35dc05ea516a5dfc24340",*ANCHOR)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-.7,U1+.7,V0-.7,V1+.7,EAVE,EAVE+.65,mat='trim')
    s.walls(U0,-9,V1,V1+1.7,0,EAVE,sides='NESW'); s.walls(9,U1,V1,V1+1.7,0,EAVE,sides='NESW')
    for u in (-9,9): s.box(u-.16,u+.16,V1,V1+1.78,0,EAVE,mat='trim')  # segment joints
    zig=[(-9,V1),(-6,V1+1.25),(-3,V1+.25),(0,V1+1.45),(3,V1+.25),(6,V1+1.25),(9,V1)]
    s.prism(zig,.1,4.5,mat='accent'); s.prism(zig,4.5,6.85,mat='roof',cap='trim')  # zigzag glass + copper
    for u in (-6,-3,0,3,6): s.box(u-.09,u+.09,V1+.1,V1+1.55,4.5,6.85,mat='trim')
    s.win(F,.5,3.4,.1,4.3,'door')
    s.band(U0,U1,V0,V1,7.65,9.28,mat='accent',off=.09)  # clerestory band
    for u in range(-26,27,4):
        s.box(u-.08,u+.08,V1+.02,V1+.2,7.65,9.28,mat='trim'); s.box(u-.08,u+.08,V0-.2,V0-.02,7.65,9.28,mat='trim')
    for v in range(-15,16,4):
        s.box(U0-.2,U0-.02,v-.08,v+.08,7.65,9.28,mat='trim'); s.box(U1+.02,U1+.2,v-.08,v+.08,7.65,9.28,mat='trim')
    s.band(U0,U1,V0,V1,.0,.7,mat='trim',off=.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 9.6m/total 10.6m from nomination form, photo proportion and Overture height 5.472865104675293.",
 photo_credit="NRHP nomination Photos PDF / substitute source in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",
          extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge (stage-3 HELD mean 2.70)"}))
if __name__=="__main__":
    main()
