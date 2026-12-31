#!/usr/bin/env python3
"""George Darrow Round Barn, County Rd. T76 Alta Vista vic. (86001421).
Nomination read: 1916 true-round Iowa/King clay-tile barn, diameter 64 ft, height 50 ft, central clay-tile silo 11x48 ft, gambrel roof original wood shingles, milk house attached, diamond pattern in dark tile above main double doors, cupola lost, stanchions/stalls around silo. Photos viewed: round tile wall, conical/gambrel roof to silo, attached milk house, double doors. Listing status Removed (barn likely demolished/altered after listing). Match: candidate 890654d2 1.6 m from NRHP point but only 118.7 m2 L-shaped fragment. footprintProblem: SEVERE - outline is not the round barn (19.5x6.7 m fragment, probably a successor/other farm building); model is the documented 64-ft round barn centred on the anchor, shipped held pending judge; footprint does not verify the form.
u east, v north (m); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '890654d2-7d33-4fb3-a515-501306fb835a', 'version': 4, 'outline': [[-92.4965031, 43.1643367], [-92.4965845, 43.1643356], [-92.4965831, 43.1642761], [-92.4963445, 43.1642792], [-92.4963457, 43.164332], [-92.4965029, 43.16433], [-92.4965031, 43.1643367]]},
]
import math, sys
from pathlib import Path
REF="86001421"; NAME="George Darrow Round Barn"; GERS="890654d2-7d33-4fb3-a515-501306fb835a"
ANG=0; EAVE=7.0; TOTAL=15.2
WALL=[0.55, 0.30, 0.20, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.3, 0.25, 0.2, 1]; TEXTURE="brick"  # dark/red brick or clay tile; wall factor written stage 5
ANCHOR=(-92.4964773, 43.16431493)
WKB="010300000001000000070000003537f0b4c61f57c02b0428fc08954540d5cc5a0ac81f57c0c6c8edf208954540c38f7b04c81f57c0d981ceff069545402bc3b81bc41f57c0dfb4cf1907954540a840c120c41f57c0d8d7bad408954540a07719b4c61f57c037e0f3c3089545403537f0b4c61f57c02b0428fc08954540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)

    s.cyl(0,-1.0,9.76,0,EAVE,mat="wall",seg=28)
    s.cone(0,-1.0,10.3,EAVE,14.8,seg=28)                    # gambrel/conical roof to near-total height
    s.cyl(0,-1.0,1.68,0,12.4,mat="wall",seg=16)             # interior silo, kept below roof (no protruding cap/cupola)
    s.cyl(0,-1.0,0.55,14.8,15.0,mat="trim",seg=12)          # flat roof cap only
    s.walls(6.5,11.5,-12.5,-8.0,0,3.2); s.roof_gable(6.5,11.5,-12.5,-8.0,3.2,4.4,axis="u",over=0.3)

    D=((-2.2,-10.76),(2.2,-10.76))
    s.win(D,0.5,4.0,0,4.6,kind="door")
    for a in [30,70,110,150,190,230,300,340]:
        import math as _m
        u=9.76*_m.cos(_m.radians(a)); v=-1.0+9.76*_m.sin(_m.radians(a))
        seg=((u-0.7*_m.sin(_m.radians(a)),v+0.7*_m.cos(_m.radians(a))),(u+0.7*_m.sin(_m.radians(a)),v-0.7*_m.cos(_m.radians(a))))
        s.win(seg,0.5,1.1,3.4,5.4)
    s.win(((6.5,-12.5),(11.5,-12.5)),0.5,1.2,0.1,2.6,kind="door")

    for w,h0,h1 in ((0.55,5.15,5.65),(1.15,5.65,6.2),(0.55,6.2,6.7)):  # diamond dark-tile pattern above doors
        s.box(-w/2,w/2,-11.02,-10.68,h0,h1,mat="accent")
    s.box(-2.35,-2.05,-11.0,-10.65,0,4.6,mat="trim"); s.box(2.05,2.35,-11.0,-10.65,0,4.6,mat="trim")  # door frame
    s.cyl(0,-1.0,9.9,6.7,7.0,mat="trim",seg=28)
    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos; see README",photo_credit="NRHP nomination Photos PDF")
    print(write_model(spec,build(),HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held": True, "stage": 5, "status": "held-pending-re-judge"}))
